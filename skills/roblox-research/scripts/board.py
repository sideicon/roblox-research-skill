#!/usr/bin/env python3
"""Turn a snapshot into a portable, script-free public artwork comparison."""
import argparse
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path

from snapshot import GAMES, artwork, valid_id


STYLE = """
*{box-sizing:border-box}
:root{--ink:#102d35;--dim:#4b6269;--teal:#006d62;--line:#d1deda}
body{margin:0;color:var(--ink);background:#f1f5f3;font:16px/1.5 system-ui,sans-serif}
main,footer,.mast{width:min(1150px,93%);margin:auto}
header{background:#0b3138;color:#fff}
.mast{padding:28px 0 33px}
.brand,.bar,.who,.meta,.facts,nav,.switch{display:flex;align-items:center}
.brand{gap:12px;font-weight:700;font-size:15px;letter-spacing:.01em}
.mark{display:block;height:22px;width:22px;transform:rotate(12deg);border:5px solid #85ebc2;border-radius:5px}
.brand small{color:#bad2d4;border-left:1px solid #628186;padding-left:12px;font-weight:450}
h1{font-size:clamp(32px,4.5vw,56px);letter-spacing:-.035em;margin:24px 0 4px;line-height:1.13;overflow-wrap:anywhere}
p{margin:0}
.meta{justify-content:space-between;gap:10px;flex-wrap:wrap;color:#d3e6e5;font-size:14px;margin-top:14px}
.meta a{color:#9af8d5}
a{color:var(--teal);text-underline-offset:3px}
a:hover{text-decoration-thickness:2px}
a:focus-visible{outline:3px solid #db9100;outline-offset:3px}
main{padding:25px 0}
.bar{justify-content:space-between;gap:14px;flex-wrap:wrap;margin:0 0 20px}
.bar strong{font-size:19px;letter-spacing:-.03em}
input{position:absolute;opacity:0;width:1px;height:1px}
.switch{background:#e0e9e6;border-radius:12px;padding:4px;gap:2px}
label{color:#345159;font-size:14px;padding:8px 15px;font-weight:600;cursor:pointer;border-radius:9px}
label:hover{background:#f8faf9}
#pairs:checked~.bar [for=pairs],#icons:checked~.bar [for=icons],
#wide:checked~.bar [for=wide],#data:checked~.bar [for=data]{background:#fff;color:#005f58;box-shadow:0 1px 4px #00292322}
input:focus-visible~.bar .switch{outline:3px solid #007769;outline-offset:3px}
section{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
article,aside{background:#fff;border:1px solid var(--line);border-radius:18px;min-width:0;padding:20px}
.who{gap:12px;min-height:56px;margin-bottom:17px}
.num{font:650 13px/1.3 ui-monospace,monospace;background:#e3f6ef;color:#006254;padding:8px;border-radius:9px}
h2{font-size:19px;letter-spacing:-.023em;line-height:1.25;margin:0 0 4px;overflow-wrap:anywhere}
h2 a{color:inherit;text-decoration:none}
h2 a:hover{text-decoration:underline}
.by{color:var(--dim);font-size:13px;overflow-wrap:anywhere}
.visuals{display:grid;grid-template-columns:minmax(0,9fr) minmax(0,16fr);gap:10px}
figure{margin:0;min-width:0}
.media{display:block;background:#eaf0ee;border-radius:10px;overflow:hidden;font-size:13px;aspect-ratio:1/1}
.wide .media{aspect-ratio:16/9}
img{display:block;width:100%;height:100%;object-fit:contain}
figcaption{font-size:12px;color:var(--dim);margin-top:6px}
.none{display:grid;place-items:center;text-align:center;color:var(--dim)}
.facts{border-top:1px solid #e0eae7;margin-top:16px;padding-top:14px;gap:8px;flex-wrap:wrap}
.fact{flex:1;display:grid;font-variant-numeric:tabular-nums;min-width:max-content}
.fact span{font-size:13px;color:var(--dim)}
.fact b{font-size:21px;letter-spacing:-.025em}
aside{background:#dff2eb;display:flex;flex-direction:column;justify-content:center;padding:26px;gap:14px}
aside p{font-size:15px}
aside h2{font-size:23px}
footer{border-top:1px solid var(--line);padding:18px 0 30px;color:var(--dim);font-size:13px}
.warn{margin:0 0 16px;padding:12px;background:#fff2cc;border-radius:10px}
#icons:checked~section{grid-template-columns:repeat(auto-fit,minmax(min(245px,100%),1fr))}
#icons:checked~section .visuals,#wide:checked~section .visuals{display:block}
#icons:checked~section .wide,#wide:checked~section .icon,#data:checked~section .visuals{display:none}
#icons:checked~section .icon{max-width:150px;margin:auto;text-align:center}
#icons:checked~section .fact b{font-size:17px}
#data:checked~section{grid-template-columns:1fr;gap:9px}
#data:checked~section article{display:grid;grid-template-columns:55% 45%;align-items:center;gap:4px}
#data:checked~section :is(.who,.facts){margin:0;border:0;padding:0}
#data:checked~section .fact b{font-size:18px}
#data:checked~section aside{gap:6px}
@media(max-width:780px){
section{grid-template-columns:1fr}
#data:checked~section article{display:block}
#data:checked~section .facts{margin-top:12px}
label{font-size:13px;padding:9px 10px}
article,aside{padding:15px}
h2{font-size:17px}.brand{gap:8px}.brand small{font-size:12px}
}
@media(max-width:375px){label{font-size:12px;padding:9px 7px}.fact b{font-size:18px}}
@media print{.switch{display:none}body{background:white}header,.meta,.brand small,.meta a{color:black;background:white}
article,aside{break-inside:avoid}.mast{padding:10px 0}h1{font-size:30px}}
"""


def visual(item, surface, title, name):
    art = artwork({"state": item.get("state"), "imageUrl": item.get("url")}
                  if isinstance(item, dict) else None)
    if "url" in art:
        url = escape(art["url"], quote=True)
        preview = (f'<a class="media" href="{url}" target="_blank" rel="noreferrer">'
                   f'<img src="{url}" alt="{name} {title}"></a>')
    else:
        preview = '<div class="media none">Unavailable</div>'
    return f'<figure class="{surface}">{preview}<figcaption>{title}</figcaption></figure>'


def number(value):
    return f"{value:,}" if type(value) is int and value >= 0 else "Unknown"


def card(i, game):
    name = escape(str(game["name"]).strip())
    by = escape(str(game.get("creator") or "Unknown creator"))
    href = "https://www.roblox.com/games/" + str(game["rootPlaceId"])
    return f"""<article>
<div class="who"><span class="num">{i:02}</span><div>
<h2><a href="{href}" target="_blank" rel="noreferrer">{name} ↗</a></h2><p class="by">{by}</p></div></div>
<div class="visuals">{visual(game.get('icon'), 'icon', 'Icon', name)}
{visual(game.get('gallery'), 'wide', 'Gallery', name)}</div>
<div class="facts"><div class="fact"><span>Playing at capture</span><b>{number(game.get('playing'))}</b></div>
<div class="fact"><span>Total visits</span><b>{number(game.get('visits'))}</b></div></div></article>"""


def render(doc, title):
    if not isinstance(doc, dict) or doc.get("schema") != 1:
        raise ValueError("Expected a version 1 snapshot.")
    games = doc.get("games")
    if not isinstance(games, list) or not 1 <= len(games) <= 12:
        raise ValueError("A board needs 1 to 12 games.")
    ids = []
    for game in games:
        if (not isinstance(game, dict) or not valid_id(game.get("universeId"))
                or not valid_id(game.get("rootPlaceId")) or not isinstance(game.get("name"), str)
                or game["universeId"] in ids):
            raise ValueError("Expected distinct game records from snapshot.py.")
        ids.append(game["universeId"])
    stamp = datetime.fromisoformat(str(doc.get("countsRetrievedUtc")).replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("Snapshot time is missing its time zone.")
    date = stamp.astimezone(timezone.utc).strftime("%d %b %Y · %H:%M:%S UTC")
    title = escape(title)
    source = GAMES + ",".join(map(str, ids))
    cards = "".join(card(i, g) for i, g in enumerate(games, 1))
    warnings = ""
    if doc.get("issues"):
        warnings = '<p class="warn">Partial or flagged sample. Review the issues in the source JSON before comparing.</p>'
    noun = "experience" if len(games) == 1 else "experiences"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src https://*.rbxcdn.com; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>{title} | Roblox Research</title><style>{STYLE}</style></head>
<body><header><div class="mast">
<div class="brand"><span aria-hidden="true" class="mark"></span>Roblox Research<small>Visual comparison</small></div>
<h1>{title}</h1>
<p class="meta">Captured {date}<a href="{source}" target="_blank" rel="noreferrer">Check latest counts ↗</a></p>
</div></header>
<main>
{warnings}
<input id="pairs" type="radio" name="view" checked><input id="icons" type="radio" name="view">
<input id="wide" type="radio" name="view"><input id="data" type="radio" name="view">
<div class="bar"><strong>{len(games)} public {noun}</strong>
<div class="switch"><label for="pairs">Side by side</label><label for="icons">Icons</label>
<label for="wide">Gallery</label><label for="data">Counts</label></div></div>
<section aria-label="Comparison">{cards}
<aside><h2>What would you do first?</h2>
<p>Look at just the icons. Predict the first action, then switch to gallery art. Which images make the action clearer? Which sell the eventual reward?</p>
<p>Open each title to check the creator’s description. Compare those promises with the opening you can deliver in a prototype.</p></aside>
</section></main>
<footer>Selected experiences in research order. Roblox reports concurrent players at one point in time and cumulative visits, which can include repeats. Neither reveals retention or sales. Each preview links to public creator artwork hosted by Roblox. Images need a connection, may expire and can differ from personalized Home tiles. All artwork belongs to its respective owners.</footer>
</body></html>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--title", default="Experience comparison")
    parser.add_argument("--out", type=Path, required=True, help="An unused .html filename")
    args = parser.parse_args()
    if args.out.suffix.lower() != ".html":
        parser.error("Choose an .html destination.")
    try:
        with args.snapshot.open(encoding="utf-8-sig") as handle:
            page = render(json.load(handle), args.title)
        with args.out.open("x", encoding="utf-8") as handle:
            handle.write(page)
    except (OSError, ValueError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
