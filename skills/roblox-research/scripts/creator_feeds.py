"""Read recent public YouTube Atom metadata. A linked place is a lead for review."""
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from http.client import HTTPException
import re
from time import monotonic
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from xml.etree import ElementTree as ET

# Fixed convenience sample of English-language channels, selected independently
# of the Roblox charts. Pass different channel IDs to study another audience.
PANEL = {
    "UCm-X6o81nRsXQTmqpyArkBQ": "Flamingo",
    "UCUk7VggtJdo9XYTy3Z5QVAw": "ItsFunneh",
    "UCxsk7hqE_CwZWGEJEkGanbA": "KreekCraft",
    "UChd1FPXykD4pust3ljzq6hQ": "Thinknoodles",
    "UCRkuUgtDAL4XSU5jB40J_wA": "Foltyn",
    "UCCmU8bUAkCkLEmeTaicIpmw": "Cookie Cutter",
    "UCkzcS2nsFWPet2Mh_OXvXDg": "SunnyxMisty",
    "UCquKkmifC6eDU-bbKxqjJgw": "TanqR",
    "UCEMOZ_fY37Eeu7vIAynxKUg": "RussoPlays",
    "UCOZsMcbEwVbEIKW4nMNTIVA": "Kitt Gaming",
    "UCrkfdiZ4pF3f5waQaJtjXew": "GWK",
}
FEED = "https://www.youtube.com/feeds/videos.xml?channel_id="
ATOM = "{http://www.w3.org/2005/Atom}"
YT = "{http://www.youtube.com/xml/schemas/2015}"
MEDIA = "{http://search.yahoo.com/mrss/}"
PLACE = re.compile(
    r"https?://(?:(?:www|web|m)\.)?roblox\.com/(?:[a-z-]+/)?games/"
    r"([1-9][0-9]{0,18})(?=$|[/#?\s.,!:)>\]])", re.I | re.ASCII)


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


_CLIENT = build_opener(_NoRedirect())


def _iso(dt):
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _parse(raw, result, start, end):
    if len(raw) > 1_000_000:
        raise ValueError("Oversized response")
    body = raw.decode("utf-8-sig")
    if "<!DOCTYPE" in body or "<!ENTITY" in body:
        raise ValueError("Unexpected XML declarations")
    feed = ET.fromstring(body)
    cid = result["channelId"]
    # The feed-level channel ID sometimes omits UC. Video entries use the full ID.
    aliases = (cid, cid[2:])
    if feed.tag != ATOM + "feed" or feed.findtext(YT + "channelId") not in aliases:
        raise ValueError("Unverified channel identity")
    name = (feed.findtext(ATOM + "title") or "").strip()
    if not name:
        raise ValueError("Missing channel name")
    issues = result["issues"]
    if cid in PANEL and PANEL[cid] != name:
        issues.append(f"Channel name mismatch. Expected {PANEL[cid]}. Verify the channel.")
    result["name"] = name
    entries = feed.findall(ATOM + "entry")
    if not entries:
        raise ValueError("No feed entries. Coverage unknown.")
    dates, seen = [], set()
    for entry in entries:
        vid = entry.findtext(YT + "videoId") or ""
        title = (entry.findtext(ATOM + "title") or "").strip()
        if (not title or not re.fullmatch(r"[\w-]{11}", vid, re.ASCII)
                or entry.findtext(YT + "channelId") not in aliases):
            issues.append("Skipped invalid or mismatched video metadata.")
            continue
        try:
            published = datetime.fromisoformat(
                (entry.findtext(ATOM + "published") or "").replace("Z", "+00:00"))
            if published.utcoffset() is None:
                raise ValueError
            published = published.astimezone(timezone.utc)
        except (ValueError, OverflowError):
            issues.append("Skipped video with invalid publication date.")
            continue
        if published > end:
            issues.append("Skipped upload published after the sampling window.")
            continue
        if vid in seen:
            issues.append("Skipped duplicate video.")
            continue
        seen.add(vid)
        dates.append(published)
        if published >= start:
            description = entry.findtext(MEDIA + "group/" + MEDIA + "description") or ""
            places = dict.fromkeys(int(n) for n in PLACE.findall(description) if int(n) < 2**63)
            result["videos"].append({
                "videoId": vid, "url": "https://www.youtube.com/watch?v=" + vid,
                "title": title, "publishedUtc": _iso(published), "places": list(places),
            })
    if not dates:
        raise ValueError("No verified upload metadata.")
    oldest = min(dates)
    result["oldestUtc"] = _iso(oldest)
    if oldest > start:
        issues.append("Window may be truncated. Oldest available entry is newer than the start.")
    result["status"] = "ok"


def collect_feeds(channel_ids, start, end):
    """Return one record per distinct channel. Both aware datetime bounds are inclusive."""
    if (any(not isinstance(d, datetime) or d.utcoffset() is None for d in (start, end))
            or start > end):
        raise ValueError("Expected an ordered pair of timezone-aware datetimes.")
    if isinstance(channel_ids, (str, bytes)):
        raise ValueError("Pass a list of channel IDs.")
    results, seen = [], set()
    stopped = None
    deadline = monotonic() + 30
    for cid in channel_ids:
        valid = isinstance(cid, str) and re.fullmatch(r"UC[A-Za-z0-9_-]{22}", cid)
        if valid and cid in seen:
            continue
        item = {"channelId": cid if valid else None, "name": PANEL.get(cid) if valid else None,
                "url": FEED + cid if valid else None, "retrievedUtc": None,
                "oldestUtc": None, "status": "error", "issues": [], "videos": []}
        results.append(item)
        issues = item["issues"]
        if not valid:
            issues.append("Invalid YouTube channel ID. No request made.")
            continue
        seen.add(cid)
        if stopped or monotonic() >= deadline:
            issues.append(stopped or "Feed time budget exhausted. No request made.")
            continue
        request = Request(item["url"], headers={"Accept": "application/atom+xml",
                                              "User-Agent": "RobloxResearch/2.0 (public metadata)"})
        try:
            with _CLIENT.open(request, timeout=5) as reply:
                raw = reply.read(1_000_001)
                now = datetime.now(timezone.utc)
                item["retrievedUtc"] = _iso(now)
                try:
                    age = now - parsedate_to_datetime(reply.headers.get("Date", ""))
                    if abs(age.total_seconds()) > 900:
                        issues.append("HTTP date differs by over 15 minutes. Check cache or clock.")
                except (ValueError, TypeError, OverflowError):
                    issues.append("Unverified HTTP date.")
                _parse(raw, item, start, end)
        except HTTPError as err:
            err.close()
            issues.append(f"Feed unavailable (HTTP {err.code}).")
            if err.code == 429:
                stopped = "Stopped after HTTP 429. No request made."
        except (OSError, HTTPException, ValueError, ET.ParseError, LookupError) as err:
            issues.append(f"Feed unavailable ({type(err).__name__}).")
    return results
