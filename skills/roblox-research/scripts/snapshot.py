#!/usr/bin/env python3
"""Read a small set of public Roblox listings. No keys, cookies or dependencies."""
import argparse
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from http.client import HTTPException
import json
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

PLACES = "https://apis.roblox.com/universes/v1/places/{}/universe"
GAMES = "https://games.roblox.com/v1/games?universeIds="
ICONS = ("https://thumbnails.roblox.com/v1/places/gameicons?placeIds={}"
         "&size=150x150&format=Png&isCircular=false")
WIDE = ("https://thumbnails.roblox.com/v1/games/multiget/thumbnails?universeIds={}"
        "&countPerUniverse=1&defaults=false&size=768x432&format=Png&isCircular=false")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


CLIENT = build_opener(NoRedirect())


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def valid_id(value):
    return type(value) is int and 0 < value < 2**63


def parse_target(text):
    """Accept a place, a public listing or an explicitly typed universe."""
    text = text.strip()
    kind = "universe" if text.startswith("u:") else "place"
    if text.startswith("https://"):
        parts = urlsplit(text)
        match = re.fullmatch(r"/(?:[a-zA-Z-]+/)?games/([0-9]+)(?:/.*)?", parts.path)
        if parts.netloc.lower() not in ("www.roblox.com", "roblox.com") or not match:
            raise ValueError("Use a public roblox.com/games/<placeId> link.")
        digits = match[1]
    else:
        digits = text[2:] if kind == "universe" else text
    if not re.fullmatch(r"[1-9][0-9]{0,18}", digits) or not valid_id(int(digits)):
        raise ValueError("Use a positive place ID, a game URL or u:<universeId>.")
    return kind, int(digits)


def fetch(url):
    """Retry a transient server error once. Do not retry rate limits."""
    req = Request(url, headers={"Accept": "application/json",
                                "User-Agent": "RobloxResearch/1.0 (public metadata)"})
    for attempt in range(2):
        try:
            with CLIENT.open(req, timeout=8) as reply:
                payload = reply.read(2_000_001)
                if len(payload) > 2_000_000:
                    raise ValueError("oversized response")
                doc = json.loads(payload)
                if not isinstance(doc, dict):
                    raise ValueError("unexpected JSON")
                return doc, reply.headers.get("Date")
        except HTTPError as err:
            err.close()
            if attempt or err.code not in (502, 503, 504):
                raise
        except (TimeoutError, URLError):
            if attempt:
                raise
        time.sleep(1)


def by_key(doc, key, wanted, issues, label):
    """Match by returned IDs. Suppress ambiguous duplicates instead of guessing."""
    rows = doc.get("data")
    if not isinstance(rows, list):
        if doc:
            issues.append(label + " response lacks a data list")
        return {}
    found = {}
    for row in rows:
        k = row.get(key) if isinstance(row, dict) else None
        if not valid_id(k) or k not in wanted:
            issues.append(label + " ignored an unexpected ID")
        elif k in found:
            issues.append(f"{label} duplicate {k} omitted")
            found[k] = None
        else:
            found[k] = row
    return {k: row for k, row in found.items() if row is not None}


def artwork(item):
    if not isinstance(item, dict):
        return {"state": "Unavailable"}
    state = item.get("state")
    result = {"state": state if isinstance(state, str) else "Unavailable"}
    if valid_id(item.get("targetId")):
        result["targetId"] = item["targetId"]
    if state == "Completed":
        url = item.get("imageUrl")
        if isinstance(url, str) and re.fullmatch(r"https://(?:[A-Za-z0-9-]+\.)+rbxcdn\.com/[a-zA-Z0-9_./%-]+", url):
            result["url"] = url
        else:
            result["state"] = "Unverified URL"
    return result


def collect(targets, include_art=True, reader=fetch):
    issues, requests, selected, games = [], [], {}, []
    result = {"schema": 1, "startedUtc": now(), "requests": requests,
              "games": games, "issues": issues}
    throttled = False

    def get(label, url):
        nonlocal throttled
        if throttled:
            return {}
        rec = {"kind": label, "url": url}
        requests.append(rec)
        try:
            doc, server_date = reader(url)
            rec["httpDate"] = server_date
            if not server_date:
                issues.append(label + " has no HTTP date. Verify freshness.")
            else:
                try:
                    age = datetime.now(timezone.utc) - parsedate_to_datetime(server_date)
                    if abs(age.total_seconds()) > 900:
                        issues.append(label + " HTTP date differs by over 15 min. Check cache/clock.")
                except (TypeError, ValueError, OverflowError):
                    issues.append(label + " could not parse HTTP date")
            return doc
        except (OSError, HTTPException, ValueError) as err:
            if isinstance(err, HTTPError):
                err.close()
                if err.code == 429:
                    throttled = True
            rec["error"] = str(err)
            issues.append(f"{label} request failed ({err})")
            return {}
        finally:
            rec["retrievedUtc"] = now()

    for kind, number in dict.fromkeys(targets):
        uid = number
        if kind == "place":
            uid = get(f"place {number}", PLACES.format(number)).get("universeId")
            if not valid_id(uid):
                issues.append(f"place {number} unresolved")
                continue
        places = selected.setdefault(uid, [])
        if kind == "place":
            places.append(number)

    if selected:
        doc = get("games", GAMES + ",".join(map(str, selected)))
        result["countsRetrievedUtc"] = requests[-1]["retrievedUtc"] if doc else None
        records = by_key(doc, "id", selected, issues, "games")
        for uid, places in selected.items():
            record = records.get(uid, {})
            root = record.get("rootPlaceId")
            if not valid_id(root) or not isinstance(record.get("name"), str):
                issues.append(f"universe {uid} missing or invalid game record")
                continue
            if any(p != root for p in places):
                issues.append(f"universe {uid} has a non-root input place. Verify the match.")
            owner = record.get("creator")
            row = {"universeId": uid, "inputPlaces": places, "rootPlaceId": root,
                   "listing": f"https://www.roblox.com/games/{root}",
                   "name": record["name"],
                   "creator": owner.get("name") if isinstance(owner, dict) else None}
            for key in ("playing", "visits"):
                value = record.get(key)
                if type(value) is not int or value < 0:
                    value = None
                    issues.append(f"universe {uid} missing valid {key}")
                row[key] = value
            games.append(row)

    if include_art and games:
        roots = [g["rootPlaceId"] for g in games]
        ids = [g["universeId"] for g in games]
        small = get("icons", ICONS.format(",".join(map(str, roots))))
        large = get("gallery", WIDE.format(",".join(map(str, ids))))
        icons = by_key(small, "targetId", roots, issues, "icons")
        gallery = by_key(large, "universeId", ids, issues, "gallery")
        for game in games:
            game["icon"] = artwork(icons.get(game["rootPlaceId"]))
            group = gallery.get(game["universeId"], {})
            items = group.get("thumbnails")
            ok = isinstance(items, list) and items and not group.get("error")
            game["gallery"] = artwork(items[0] if ok else None)
    if throttled:
        issues.append("Stopped on HTTP 429. Use listings for remaining evidence.")
    result["finishedUtc"] = now()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="+", type=parse_target,
                        help="place ID, Roblox game URL, or u:<universeId>")
    parser.add_argument("--no-art", action="store_true", help="Skip public artwork links.")
    parser.add_argument("--out", type=Path, help="Create a new UTF-8 JSON file instead of stdout.")
    args = parser.parse_args()
    if len(args.targets) > 12:
        parser.error("Choose a focused sample of up to 12 targets.")
    if args.out and (args.out.exists() or not args.out.parent.is_dir()):
        parser.error("Choose an unused filename in an existing directory.")
    data = collect(args.targets, not args.no_art)
    encoded = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        try:
            with args.out.open("x", encoding="utf-8") as handle:
                handle.write(encoded)
        except OSError as err:
            parser.error(str(err))
    else:
        sys.stdout.buffer.write(encoded.encode("utf-8"))
    return 0 if data["games"] else 1


if __name__ == "__main__":
    sys.exit(main())
