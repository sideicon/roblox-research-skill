"""Check the frozen Hide a T-Rex example offline. Python 3.9+, standard library."""
import csv
from collections import Counter
from datetime import datetime, timedelta
import json
from pathlib import Path
import re
from statistics import mean
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent


def check(condition, label):
    if not condition:
        raise ValueError(label)


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def instant(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def charts(data):
    check(not data["issues"] and data["limit"] == 20, "Unexpected chart capture")
    sets = []
    for key, count, total in (("top-playing-now", 98, 6609381), ("top-trending", 100, 2082989)):
        chart = data["charts"][key]
        check(not chart["issues"] and len(chart["games"]) == count, key)
        games = [g for g in chart["games"] if g["rank"] <= 20]
        ids = {g["universeId"] for g in games}
        check(len(ids) == len(games) == 20, "Repeated or missing experience")
        check({g["rank"] for g in games} == set(range(1, 21)), "Missing rank")
        sets.append(ids)
        check(sum(g["playing"] for g in games) == total, key + " playing")
        print(key, f"{total:,} playing across 20 games")
        for genre, n in Counter(g["genre"] for g in games).most_common():
            share = sum(g["playing"] for g in games if g["genre"] == genre) / total
            print(f"  {genre}: {n}/20, {share:.1%}")
    check(sets[0] & sets[1] == {994732206, 5750914919, 10774649708}, "Intersection")


def creators(data):
    start, end = map(instant, (data["startUtc"], data["endUtc"]))
    check(end - start == timedelta(days=7), "Publication window")
    channels = data["channels"]
    check(len({c["channelId"] for c in channels if c["status"] == "ok"}) == 11, "Feeds")
    check({c["name"] for c in channels if c["issues"]} == {"KreekCraft", "Cookie Cutter"}, "Warnings")
    items = [(c["name"], v) for c in channels for v in c["videos"]]
    check(len(items) == len({v["videoId"] for _, v in items}) == 87, "Upload count")
    check(all(start <= instant(v["publishedUtc"]) <= end for _, v in items), "Upload time")
    check(sum(bool(v["places"]) for _, v in items) == 24, "Place links")
    for place, expected in (
        (71589465531690, {"GWK": 1, "ItsFunneh": 1}),
        (122110802796804, {"GWK": 1, "Flamingo": 1}),
        (135338626509366, {"RussoPlays": 7}),
        (107778070777162, {}),
    ):
        check(Counter(c for c, v in items if place in v["places"]) == expected, str(place))
    check(Counter(c for c, v in items if "adopt me" in v["title"].lower()) ==
          {"Cookie Cutter": 13, "SunnyxMisty": 1}, "Adopt Me title count")
    check(all("steal an egg" not in v["title"].lower() for _, v in items), "Egg title")
    panel = {v["videoId"] for _, v in items}
    extra = {"MfY5f_uwPEo", "PDjhnfYJ7Q4", "EN3JUxLOu9Y", "RG57TRUAGU0"}
    cited = set(re.findall(r"youtube\.com/watch\?v=([\w-]+)", read("Market.md")))
    check(cited - panel == extra and not panel & extra, "Targeted follow-up")
    print("11 feeds, 87 distinct uploads, four outside examples")


def history(snapshot):
    check(not snapshot["issues"], "Peer snapshot warnings")
    peers = {str(g["universeId"]): g for g in snapshot["games"]}
    check(len(peers) == 12 and len({g["rootPlaceId"] for g in peers.values()}) == 12, "Peer IDs")
    week = rows("weekly.csv")
    day = rows("daily.csv")
    check(len(week) == len({r["universe_id"] for r in week}) == 7, "Weekly sample")
    check(len(day) == len({(r["date_utc"], r["universe_id"]) for r in day}) == 56, "Daily sample")
    check(all(r["universe_id"] in peers for r in day), "Daily ID")
    check([(r["date_utc"], r["universe_id"], r["hourly_rows"]) for r in day
           if r["hourly_rows"] != "24"] == [("2026-12-19", "10789991794", "12")], "Coverage")
    for entry in week:
        uid = entry["universe_id"]
        game = peers[uid]
        first = int(entry["mean_ccu_2026_12_12_to_18_utc"])
        second = int(entry["mean_ccu_2026_12_19_to_25_utc"])
        cells = f"| {first:,} | {second:,} | {game['playing']:,} |"
        check(any(game["listing"] in line and cells in line for line in read("Market.md").splitlines()),
              "Peer table " + uid)
        series = {r["date_utc"]: int(r["mean_ccu"]) for r in day if r["universe_id"] == uid}
        check(set(series) == {f"2026-12-{d}" for d in range(19, 26)}, "Dates " + uid)
        if uid == "10780276483":
            check(round(mean(series.values())) == 26727, "Mouse mean")
            check(round(100 * (1 - series["2026-12-25"] / series["2026-12-23"]), 1) == 25.8,
                  "Dec 23 to 25")
    print("12 peer records, 7 weekly comparisons, 56 daily rows including 1 partial day")


def links():
    for name in ("README.md", "Brief.md", "Market.md", "Playtest.md"):
        for href in re.findall(r"\]\(([^)]+)\)", read(name)):
            url = urlsplit(href)
            if url.scheme == "https":
                continue
            path = unquote(url.path)
            check(not url.scheme and not url.netloc and
                  (path == "../../README.md" or Path(path).name == path) and
                  (ROOT / path).is_file(),
                  f"{name} missing local file {path}")
    ET.parse(ROOT / "week.svg")
    print("Relative Markdown links and SVG syntax OK")


if __name__ == "__main__":
    capture = json.loads(read("trends.json"))
    charts(capture)
    creators(capture)
    history(json.loads(read("snapshot.json")))
    links()
