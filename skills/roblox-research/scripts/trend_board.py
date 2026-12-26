#!/usr/bin/env python3
"""Build a searchable offline comparison from a trends.py capture."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
import re
import secrets


CHARTS = (("top-playing-now", "Top Playing Now"), ("top-trending", "Top Trending"))
STYLE = """
*{box-sizing:border-box}
:root{--sea:#007561;--blue:#37569e;--ink:#102d35;--muted:#4a6268;--line:#d4e1de}
body{margin:0;background:#f1f5f3;color:var(--ink);font:15px/1.5 system-ui,sans-serif;font-variant-numeric:tabular-nums}
header{background:#0b3138;color:white;padding:28px 0}
main,.mast,footer{width:min(1160px,92%);margin:auto}
.brand,.row,nav,.tools{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.brand{font-weight:700}.brand:before{content:"";width:13px;height:13px;border:5px solid #85ebc2;transform:rotate(12deg);border-radius:5px}
.brand span{font-weight:450;color:#c1d9d6;padding-left:12px;border-left:1px solid #628186}
h1,h2,h3,p{margin:0}h1{font-size:clamp(32px,5vw,52px);line-height:1.12;letter-spacing:-.04em;margin:20px 0 10px}
h2{font-size:23px;letter-spacing:-.03em;line-height:1.3}h3{font-size:16px}
header p{color:#d3e6e5}.row{justify-content:space-between}
a{color:#006b5e;text-underline-offset:3px;text-decoration-thickness:1px}
a:hover{color:#003832;text-decoration-thickness:2px}
nav a{color:#a6ffde;font-size:14px}nav a:hover{color:white}
:focus-visible{outline:3px solid #dd9300;outline-offset:2px}
section,.tile{background:white;border:1px solid var(--line);padding:22px;border-radius:18px;min-width:0}
section,.tiles{margin-top:18px;scroll-margin-top:16px}
.tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.tile{display:flex;flex-direction:column;gap:5px}
.tile small{font-size:13px;font-weight:650;color:var(--muted)}
.tile strong{font-size:28px;letter-spacing:-.035em;line-height:1.25}
.tile:first-child{background:#dff4ec}.tile:nth-child(2){background:#e6eefc}
section>p,.note,footer,summary{color:var(--muted);font-size:14px}
section>p{margin-top:7px}.note{font-size:13px;display:block}
td,.tile,section,footer{overflow-wrap:anywhere}a b{font-weight:650}
.split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:18px}
.mix h3{display:flex;align-items:center;gap:8px;justify-content:space-between;margin-bottom:10px}
.mix h3 span,.tag{background:#e4f4ee;color:#006151;border-radius:8px;font-size:12px;font-weight:650;padding:4px 9px}
.mix:nth-child(2) h3 span{background:#e7eefc;color:#344f91}
.genre{display:grid;grid-template-columns:40% 1fr 22px 56px;align-items:center;gap:8px;min-height:29px;font-size:14px}
.share{text-align:right;color:var(--muted);font-weight:600;font-size:13px}
.genre b{text-align:right}.track{background:#eef3f1;border-radius:8px;overflow:hidden}
.track i{display:block;height:10px;background:var(--sea);border-radius:8px}
.mix:nth-child(2) .track i{background:var(--blue)}
.lead{margin:14px 0 0;padding:12px 14px;border-radius:10px;background:#eff7f5;font-size:14px}
.warn{background:#fff1ce;color:#6a4600;padding:11px 14px;border-radius:10px;margin-top:12px;font-size:14px}
.tools{margin:16px 0 12px;gap:10px}
input,select{font:inherit;font-size:14px;border:1px solid #b3c8c5;border-radius:10px;padding:10px 12px;background:#fff;color:var(--ink);max-width:100%}
input{flex:1 1 240px;min-width:0}
output{font-size:13px;color:var(--muted);font-weight:600}
.scroll{max-height:540px;overflow:auto;scrollbar-color:#a1bcb6 #f5f8f7;border-radius:10px;border:1px solid var(--line)}
table{border-collapse:separate;border-spacing:0;width:100%;table-layout:fixed;font-size:14px}
th,td{text-align:left;vertical-align:top;padding:11px 12px}
.rank,.count,td:first-child:not(.date){white-space:nowrap}
.print-filter{display:none}
th{position:sticky;top:0;background:#e9f0ee;color:#3c555a;font-size:13px;z-index:1}
td{border-top:1px solid #e4ece9}tr:hover>td{background:#f6faf9}
.rank{width:12%}.count{width:20%;text-align:right}.other{width:18%;text-align:right}.date{width:22%}.links{width:29%}
td.links a{display:block}td a{text-decoration:none}td a:hover{text-decoration:underline}
.date .note{margin-top:2px}.empty{padding:14px;color:var(--muted)}
details{margin-top:14px}summary{font-weight:650;cursor:pointer;color:#00604f}
details p{margin:10px 0;font-size:14px}
footer{padding:22px 0 36px}
@media(max-width:760px){
.split,.tiles{grid-template-columns:1fr;gap:12px}
.tile,section{padding:15px}.tiles{gap:8px}.tile{display:grid;grid-template-columns:1fr auto;align-items:center}
.tile strong{font-size:22px}.tile>div{grid-column:1/-1}.tile small{font-size:14px}
.genre{font-size:13px}.split{gap:20px}.mix h3{font-size:15px}
main,.mast,footer{width:94%}
td,th{padding:9px 5px;font-size:12px}.note{font-size:12px}
.rank{width:44px}.other{width:60px}.count{width:82px}
.date{width:24%}.links{width:27%}
.tools{gap:7px}.tools input{flex-basis:100%}
}
@media(max-width:425px){table{min-width:320px}.scroll{max-height:440px}}
@media print{.scroll{max-height:none;overflow:visible}.tools,nav{display:none}.print-filter{display:block;font-weight:650;margin:9px 0;overflow-wrap:anywhere}header,header p{color:black;background:white}tr{break-inside:avoid}.rank,.count,td:first-child:not(.date){font-size:12px}th{position:static}}
"""

# Fixed script only. Snapshot strings enter the document as escaped text.
SCRIPT = r"""
for (const box of document.querySelectorAll('[data-filter]')) {
  const input = box.querySelector('input'), select = box.querySelector('select');
  const rows = [...box.querySelectorAll('tbody tr')];
  function filter() {
    const terms = input.value.toLowerCase().trim().split(/\s+/);
    let n = 0;
    for (const row of rows) {
      const text = row.textContent.toLowerCase();
      const match = !select.value || row.dataset.flags.split(' ').includes(select.value);
      row.hidden = !match || !terms.every(word => text.includes(word));
      if (!row.hidden) n++;
    }
    box.querySelector('output').textContent = n + ' of ' + rows.length;
    box.querySelector('.print-filter').textContent =
      select.selectedOptions[0].textContent + (input.value.trim() ? ' · Search “' + input.value.trim() + '”' : '') +
      ' · Showing ' + n + ' of ' + rows.length + ' rows';
    box.querySelector('.empty').hidden = n !== 0;
    box.querySelector('.scroll').scrollTop = 0;
  }
  input.addEventListener('input', filter);
  select.addEventListener('change', filter);
  filter();
}
"""


def text(value, default="Unknown"):
    return escape(value.strip()) if isinstance(value, str) and value.strip() else default


def valid(value):
    return type(value) is int and 0 < value < 2**63


def stamp(raw, fmt="%d %b %Y %H:%M:%S UTC"):
    try:
        date = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
        if date.utcoffset() is not None:
            return date.astimezone(timezone.utc).strftime(fmt)
    except (ValueError, OverflowError):
        pass
    return "Unknown"


def link(url, label):
    return f'<a href="{url}" target="_blank" rel="noreferrer noopener">{label} ↗</a>'


def game_link(place, label):
    if not valid(place):
        raise ValueError("Invalid place ID")
    return link(f"https://www.roblox.com/games/{place}", label)


def warning(issues):
    return '<div class="warn">' + " ".join(text(i) for i in issues) + "</div>" if issues else ""


def games_for(chart):
    rows = {}
    ranks = set()
    for g in chart.get("games") or []:
        uid, rank = g.get("universeId"), g.get("rank")
        if not valid(uid) or not valid(g.get("rootPlaceId")) or not valid(rank):
            raise ValueError("Invalid chart IDs or position")
        if rank in ranks or uid in rows:
            raise ValueError("Duplicate chart positions or universes")
        ranks.add(rank)
        rows[uid] = g
    return dict(sorted(rows.items(), key=lambda item: item[1]["rank"]))


def mix(title, shortlist, limit):
    size = len(shortlist)
    tag = f"{size} / {limit} valid" if size else "Unknown"
    counts = Counter(text(g.get("genre"), "Unclassified") for g in shortlist.values())
    ccu = Counter()
    for game in shortlist.values():
        value = game.get("playing")
        if type(value) is not int or value < 0:
            ccu.clear()
            break
        ccu[text(game.get("genre"), "Unclassified")] += value
    total = sum(ccu.values())
    def share(name):
        return f"{ccu[name]/total:.1%}" if total else "—"
    bars = "".join(
        f'<div class="genre"><span>{name}</span><div class="track" aria-hidden="true">'
        f'<i style="width:{100*n/size:.3f}%"></i></div><b>{n}</b>'
        f'<span class="share">{share(name)}</span></div>'
        for name, n in counts.most_common())
    return (f'<div class="mix"><h3>{title}<span>{tag}</span></h3>'
            + (bars or "No usable positions in this sample.") + "</div>")


def searchable(label, prompt, options, header, rows):
    choices = "".join(f'<option value="{key}">{name}</option>' for key, name in options)
    return f"""<div data-filter>
<div class="tools"><input type="search" placeholder="{prompt}" aria-label="{prompt}">
<select aria-label="Filter {label}">{choices}</select><output aria-live="polite">{len(rows)} rows</output></div>
<p class="print-filter"></p>
<div class="scroll" tabindex="0" role="region" aria-label="{label}">
<table aria-label="{label}"><thead><tr>{header}</tr></thead><tbody>{''.join(rows)}</tbody></table>
<div class="empty" hidden>No matches. Try another term or clear the filter.</div></div></div>"""


def ranking(index, chart, games, other, overlap, limit):
    key, title = CHARTS[index]
    source = link("https://www.roblox.com/charts/" + key, "Open chart")
    lead = f"""<section id="{key}"><div class="row"><h2>{title}</h2>{source}</div>
<p>{text(chart.get('definition'), 'Chart definition unavailable.')}</p>
<p class="note">{stamp(chart.get('retrievedUtc'))} · {text(chart.get('scope'), 'Scope unknown')}</p>
{warning(chart.get('issues'))}"""
    if not games:
        return lead + '<p>Chart unavailable. Rankings and player counts unknown.</p></section>'
    rows = []
    for uid, game in games.items():
        rank, place, players = game["rank"], game["rootPlaceId"], game.get("playing")
        value = f"{players:,}" if type(players) is int and players >= 0 else "Unknown"
        name = game_link(place, "<b>" + text(game.get("name")) + "</b>")
        genre = text(game.get("genre"), "Unclassified")
        cross = f'#{other[uid]["rank"]}' if uid in other else ("—" if other else "Unknown")
        flags = ("first " if rank <= limit else "") + ("both" if uid in overlap else "")
        rows.append(f"""<tr data-flags="{flags}"><td>#{rank}</td>
<td>{name}<span class="note">{genre} · {place}</span></td>
<td class="count"><b>{value}</b></td><td class="other">{cross}</td></tr>""")
    options = [("", "All ranks"), ("first", f"First {limit} positions")]
    if other:
        options.append(("both", f"Both top {limit}s"))
    other_name = "Trending rank" if index == 0 else "CCU rank"
    heads = ('<th class="rank">Rank</th><th>Game · Genre · Place</th>'
             f'<th class="count">CCU</th><th class="other">{other_name}</th>')
    return lead + searchable(title, "Find a game, genre or place ID", options, heads, rows) + "</section>"


def uploads(channels, titles, start, end):
    records, audit, ok, flagged = {}, [], 0, []
    for channel in channels:
        cid = channel.get("channelId")
        name = text(channel.get("name") or cid)
        good = isinstance(cid, str) and re.fullmatch(r"UC[A-Za-z0-9_-]{22}", cid)
        if good:
            name = link("https://www.youtube.com/channel/" + cid, name)
        status = "Unavailable"
        if good and channel.get("status") == "ok":
            ok += 1
            status = "Read"
            for video in channel.get("videos") or []:
                vid = video.get("videoId")
                if not isinstance(vid, str) or not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
                    raise ValueError("Invalid video ID")
                records.setdefault(vid, (video, name))
        if status != "Read" or channel.get("issues"):
            flagged.append(text(channel.get("name") or cid))
        audit.append(f"""<p><b>{name}</b> · {status} · {stamp(channel.get('retrievedUtc'))}
<span class="note">Oldest feed entry · {stamp(channel.get('oldestUtc'))}</span></p>
{warning(channel.get('issues'))}""")
    n = len(records)
    count = f"{n:,} uploads" if ok else "Unknown"
    read = f"{ok} of {len(channels)} feeds read" if channels else "No feeds requested"
    tile = f'<div class="tile"><small>Creator sample</small><strong>{count}</strong><div>{read}</div></div>'
    alert = ""
    if flagged:
        alert = '<div class="warn">Possibly truncated, flagged or failed feeds · ' + ", ".join(flagged) + ". See coverage below.</div>"
    coverage = (f'<details><summary>Feed coverage · {read}</summary>{"".join(audit)}</details>'
                if channels else "")
    body = f"""<section id="creators"><h2>Creator uploads</h2><p>{start} to {end}</p>
<p>Public YouTube metadata from a selected panel. Description links are <b>unverified leads</b>.
Open the video to check what was played. Links alone establish neither gameplay nor sponsorship.
Missing links and missing results leave coverage unknown.</p>{alert}{coverage}"""
    rows = []
    for vid, (video, name) in sorted(records.items(), key=lambda pair: str(pair[1][0].get("publishedUtc")), reverse=True):
        places = [p for p in dict.fromkeys(video.get("places") or []) if valid(p)]
        flags = "linked" if places else ""
        if any(p in titles for p in places):
            flags += " chart"
        links = "".join(game_link(p, f"{titles.get(p, 'Place')} · {p}") for p in places)
        heading = link("https://www.youtube.com/watch?v=" + vid, "<b>" + text(video.get("title")) + "</b>")
        date = stamp(video.get("publishedUtc"), "%d %b %Y %H:%M")
        rows.append(f"""<tr data-flags="{flags}"><td class="date">{name}<span class="note">{date}</span></td>
<td>{heading}</td><td class="links">{links or '—'}</td></tr>""")
    if rows:
        opts = [("", "All uploads"), ("linked", "With place links")]
        if titles:
            opts.append(("chart", "Place on either chart"))
        heads = '<th class="date">Creator · UTC</th><th>Video</th><th class="links">Unverified leads</th>'
        body += searchable("creator uploads", "Find a creator, title or linked place", opts, heads, rows)
    else:
        body += "<p>No uploads captured in the available data.</p>" if ok else "<p>Upload coverage unknown.</p>"
    return tile, body + "</section>"


def render(doc, limit=None):
    if not isinstance(doc, dict) or doc.get("schema") != "roblox-trends-1":
        raise ValueError("Use a capture from trends.py")
    if limit is None:
        limit = doc.get("limit", 20)
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("Choose a chart cutoff from 1 to 100.")
    charts = [(doc.get("charts") or {}).get(key) or {} for key, _ in CHARTS]
    games = [games_for(chart) for chart in charts]
    top = [{uid: g for uid, g in group.items() if g["rank"] <= limit} for group in games]
    common = top[0].keys() & top[1].keys()
    count = str(len(common)) if all(top) else "Unknown"
    names = {g["rootPlaceId"]: text(g.get("name")) for group in games for g in group.values()}
    linked = ", ".join(game_link(g["rootPlaceId"], text(g.get("name")))
                       for uid, g in top[0].items() if uid in common)
    overlap = f'<div class="lead"><b>On both shortlists</b> · {linked}</div>' if linked else ""
    bars = "".join(mix(title, top[i], limit) for i, (_, title) in enumerate(CHARTS))
    tile, videos = uploads(doc.get("channels") or [], names, stamp(doc.get("startUtc")), stamp(doc.get("endUtc")))
    tables = "".join(ranking(i, charts[i], games[i], games[1-i], common, limit) for i in range(2))
    leader = next((g for g in top[0].values() if g["rank"] == 1), {})
    players = leader.get("playing")
    value = f"{players:,}" if type(players) is int and players >= 0 else "Unknown"
    nonce = secrets.token_hex(16)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'nonce-{nonce}'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Trend checker | Roblox Research</title><style>{STYLE}</style></head>
<body><header><div class="mast"><div class="brand">Roblox Research<span>Trend checker</span></div>
<h1>Popularity and momentum</h1><div class="row"><p>Captured {stamp(doc.get('finishedUtc'))}</p>
<nav><a href="#top-playing-now">Playing now</a><a href="#top-trending">Trending</a><a href="#creators">Creators</a></nav></div>
</div></header><main>{warning(doc.get('issues'))}
<div class="tiles"><div class="tile"><small>Most concurrent players</small><strong>{value}</strong><div>{text(leader.get('name'), 'First rank unavailable')}</div></div>
<div class="tile"><small>In both top {limit}s</small><strong>{count}</strong><div>Matched by universe ID</div></div>{tile}</div>
<section><h2>Genre mix in the first {limit} positions</h2>
<p>Bars and counts show the number of games. Percentages show each genre’s share of the concurrent players in that shortlist. Missing counts leave shares unknown.</p>
<div class="split">{bars}</div>{overlap}</section>{tables}{videos}
</main><footer>Original ranks are preserved. Gaps can reflect sponsored or excluded entries.
A dash means no match in the captured rows. Charts show popularity and movement at capture. They cannot establish retention, enjoyment or where traffic came from.</footer>
<script nonce="{nonce}">{SCRIPT}</script></body></html>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--limit", type=int, help="Override the saved cutoff with the first N positions.")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.suffix.lower() != ".html":
        parser.error("Choose an unused .html filename.")
    try:
        page = render(json.loads(args.capture.read_text(encoding="utf-8-sig")), args.limit)
        with args.out.open("x", encoding="utf-8") as handle:
            handle.write(page)
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
