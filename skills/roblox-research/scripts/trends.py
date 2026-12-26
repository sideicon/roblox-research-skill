#!/usr/bin/env python3
"""Capture two Roblox charts and an independent public YouTube sample."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
from http.client import HTTPException
import json
from pathlib import Path
import re
import sys
from urllib.error import HTTPError
from uuid import uuid4

from snapshot import fetch, now, valid_id

SORTS = ("top-playing-now", "top-trending")
BASE = "https://apis.roblox.com/explore-api/v1/get-sort-content?"
CHART = "https://www.roblox.com/charts/"


def short(value, size=200):
    return " ".join(value.split())[:size] if isinstance(value, str) else ""


def chart_rows(doc, key, issues):
    if doc.get("sortId") != key or not isinstance(doc.get("games"), list):
        raise ValueError("unexpected chart or missing game list")
    games = doc["games"]
    ids = Counter(r["universeId"] for r in games if isinstance(r, dict)
                  and not r.get("isSponsored") and valid_id(r.get("universeId")))
    rows = []
    for rank, game in enumerate(games, 1):
        if not isinstance(game, dict):
            issues.append(f"Skipped malformed record at position {rank}.")
            continue
        if game.get("isSponsored"):
            continue
        uid, place = game.get("universeId"), game.get("rootPlaceId")
        name, count = short(game.get("name")), game.get("playerCount")
        if not valid_id(uid) or ids[uid] != 1 or not valid_id(place) or not name:
            issues.append(f"Skipped invalid or duplicate at position {rank}.")
            continue
        if type(count) is not int or count < 0:
            count = None
            issues.append(f"No valid CCU at position {rank}.")
        rows.append({"rank": rank, "universeId": uid, "rootPlaceId": place,
                     "name": name, "playing": count,
                     "genre": short(game.get("genreL1"), 100) or "Unclassified"})
    if not rows:
        issues.append("No usable chart rows.")
    return rows


def charts(reader=fetch):
    session = uuid4()
    result = {}
    for key in SORTS:
        url = f"{BASE}sessionId={session}&sortId={key}&country=all&device=all"
        rec = {"url": url, "page": CHART + key, "issues": [], "games": []}
        result[key] = rec
        try:
            doc, stamp = reader(url)
            rec["httpDate"] = stamp
            try:
                diff = datetime.now(timezone.utc) - parsedate_to_datetime(stamp or "")
                if abs(diff.total_seconds()) > 900:
                    rec["issues"].append("HTTP date differs by over 15 minutes. Check freshness.")
            except (TypeError, ValueError, OverflowError):
                rec["issues"].append("No usable HTTP date.")
            layout = doc.get("topicLayoutData")
            rec["definition"] = short(layout.get("infoText"), 450) if isinstance(layout, dict) else ""
            rec["scope"] = short(doc.get("appliedFilters")) or short(doc.get("subtitle")) or "Unknown"
            rec["games"] = chart_rows(doc, key, rec["issues"])
        except (OSError, ValueError, HTTPException) as err:
            rec["issues"].append(f"Chart unavailable ({err})")
            if isinstance(err, HTTPError):
                err.close()
                if err.code == 429:
                    rec["issues"].append("Rate limit. Skipped remaining Roblox requests.")
                    break
        finally:
            rec["retrievedUtc"] = now()
    return result


def capture(days, channels, no_creators, limit=20):
    end = datetime.now(timezone.utc).replace(microsecond=0)
    start = end - timedelta(days=days)
    doc = {"schema": "roblox-trends-1", "limit": limit, "startUtc": start.isoformat(),
           "endUtc": end.isoformat(), "channels": [], "issues": [], "charts": charts()}
    if not no_creators:
        from creator_feeds import PANEL, collect_feeds
        doc["channels"] = collect_feeds(channels or list(PANEL), start, end)
        if not any(c["status"] == "ok" for c in doc["channels"]):
            doc["issues"].append("No creator feeds available. Use dated public web research.")
    else:
        doc["issues"].append("Creator collection disabled.")
    doc["finishedUtc"] = now()
    return doc


def summarize(doc, limit):
    if not isinstance(doc, dict) or doc.get("schema") != "roblox-trends-1":
        raise ValueError("Use a JSON capture from trends.py")
    print("Creator publication window UTC", doc["startUtc"], "to", doc["endUtc"])
    for issue in doc["issues"]:
        print("!", issue)
    top, all_games = [], {}
    for key in SORTS:
        chart = doc["charts"].get(key)
        if not chart:
            print(key, "unavailable")
            top.append(set())
            continue
        for warning in chart["issues"]:
            print("!", key, warning)
        games = chart["games"]
        for game in games:
            all_games[game["rootPlaceId"]] = game["name"]
        selected = [g for g in games if g["rank"] <= limit]
        top.append({g["universeId"] for g in selected})
        print("\n", key, chart.get("retrievedUtc"), chart.get("scope"), chart.get("definition"))
        print(f"First {limit} positions, {len(selected)} valid of {len(games)} available")
        print("Genre counts", dict(Counter(g["genre"] for g in selected).most_common()))
        if selected and all(g["playing"] is not None for g in selected):
            counts = Counter()
            for g in selected:
                counts[g["genre"]] += g["playing"]
            total = sum(counts.values())
            if total:
                print(f"CCU shares within these {len(selected)} rows ({total:,} playing)",
                      {k: f"{v/total:.1%}" for k, v in counts.most_common()})
        for game in selected:
            print(game["rank"], game["playing"], game["genre"], game["name"], game["rootPlaceId"])
    if all(top):
        print("Universes on both shortlists", len(top[0] & top[1]))
    channels = doc["channels"]
    print("\nUnverified creator leads. Open linked sources before classifying gameplay.")
    linked = defaultdict(set)
    seen, ok = set(), 0
    for ch in channels:
        ok += ch["status"] == "ok"
        print(short(ch.get("name")) or ch["channelId"], ch["status"], *ch["issues"])
        for video in ch["videos"]:
            vid = video["videoId"]
            if vid in seen:
                continue
            seen.add(vid)
            print(video["publishedUtc"][:10], vid, short(video["title"]), video["places"] or "")
            for place in video["places"]:
                if place in all_games:
                    linked[place].add(ch["channelId"])
    print(f"Read {ok}/{len(channels)} feeds, {len(seen)} distinct uploads in window.")
    if linked:
        print("Description link leads anywhere on either chart (may be promotions)")
        for place, ids in linked.items():
            print(place, all_games[place], len(ids), "distinct channel(s)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days", default=7, type=int, choices=range(1, 29), metavar="1..28")
    parser.add_argument("--limit", type=int, help="First N positions per chart (default 20 or the saved cutoff).")
    parser.add_argument("--channel", action="append", help="Override panel with a YouTube UC ID. Repeatable.")
    parser.add_argument("--no-creators", action="store_true", help="Read only the Roblox charts.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--out", type=Path, help="Create a fresh evidence file, no overwrites.")
    group.add_argument("--read", type=Path, help="Print an existing capture offline, without refreshing.")
    args = parser.parse_args()
    if args.limit is not None and not 1 <= args.limit <= 100:
        parser.error("Choose a rank limit from 1 to 100.")
    if args.channel and (args.no_creators or len(args.channel) > 15 or
                         any(not re.fullmatch(r"UC[\w-]{22}", c, flags=re.ASCII) for c in args.channel)):
        parser.error("Choose 1–15 valid channel IDs, or use --no-creators alone.")
    if args.read and (args.channel or args.no_creators or args.days != 7):
        parser.error("Use only --limit alongside --read. An archived sample cannot be refreshed.")
    if args.out and (args.out.exists() or not args.out.parent.is_dir()):
        parser.error("Choose an unused file in an existing report directory.")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        if args.read:
            doc = json.loads(args.read.read_text(encoding="utf-8-sig"))
            print("ARCHIVED observation. Check capture dates.")
        else:
            doc = capture(args.days, list(dict.fromkeys(args.channel or [])), args.no_creators,
                          args.limit or 20)
        if args.out:
            with args.out.open("x", encoding="utf-8") as handle:
                json.dump(doc, handle, indent=2, ensure_ascii=False)
                handle.write("\n")
        limit = args.limit or doc.get("limit", 20)
        if type(limit) is not int or not 1 <= limit <= 100:
            parser.error("Invalid saved chart cutoff. Supply --limit 1 to 100.")
        summarize(doc, limit)
        return 0 if (any(c["games"] for c in doc["charts"].values()) or
                     any(c["status"] == "ok" for c in doc["channels"])) else 1
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as err:
        parser.error(f"Cannot process trend sample ({err})")


if __name__ == "__main__":
    sys.exit(main())
