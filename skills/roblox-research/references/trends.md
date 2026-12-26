# Trend check at the time of use

Run a fresh check for full game-type research, trends, creator comparisons or popularity questions. A request for “what's hot?” needs no genre. In a genre brief, lead with the result that changes the proposed game. For a market scan, show what is popular across Roblox, what is moving, what creators cover, and where the evidence disagrees.

## Get two independent samples

Record the current UTC time. Choose the population and time window **before** looking for winners. Default to all devices and countries where available, the first 20 chart positions, and an independent convenience sample of English-language YouTube channels over the last 7 × 24 hours. Explain any change. Extend the window or investigate niche and local-language channels when the genre calls for it. Keep the original and targeted samples distinct.

Use the bundled Python helpers with paths relative to the installed skill. In a fresh report folder run

```sh
python -B "<skill-directory>/scripts/trends.py" --out trends.json
python -B "<skill-directory>/scripts/trend_board.py" trends.json --out Trends.html
```

Without file output omit `--out` and use the printed summary. A new capture with `--limit 5` saves the top-five cutoff for the board. For an archived report, pass the same optional `--limit` to both `trends.py --read trends.json` and `trend_board.py trends.json --out Review.html` to override the saved cutoff without changing the original. Only a new capture refreshes the evidence. `--days 14` changes the publication window. Repeated `--channel UC…` IDs replace the default panel. `--no-creators` skips feeds for a chart-only request. [creator_feeds.py](../scripts/creator_feeds.py) lists the starting panel. It uses public YouTube Atom metadata only. Save the raw sample once and use the same capture for every table.

The Explore endpoint and public feeds can change or fail. Check every `issues` list, actual filters, HTTP dates and timestamps. Reject future or stale observations as evidence of what is happening now. Check live source pages by web search even when the helper works. With missing Python or partial results use the [Roblox charts](https://www.roblox.com/charts), current public channel pages and dated searches such as `site:youtube.com/watch "Roblox" "<channel>" after:YYYY-MM-DD`. Open the original source and verify its publication date. Keep what worked and label gaps. Do not replace a failed feed with zero creator attention. For a fully offline request provide a dated comparison only if data exists.

## Read the charts

- [Top Playing Now](https://www.roblox.com/charts/top-playing-now) measures concurrent players. [Top Trending](https://www.roblox.com/charts/top-trending) is a separate growth sort. Inspect the definition returned at runtime. If its description and the FAQ disagree, name the conflict and use the rank alone. Never derive percent growth from rank.
- Use the same cutoff on each list. Count distinct experiences by `genre` over valid rows, with denominators. Show the intersection by `universeId`. Preserve unclassified entries and rank gaps. For the most important type, open at least two different listings to identify a shared action or hook. A chart category can cover several different kinds of play. Count games and CCU share separately. Check whether one blockbuster dominates the interpretation.
- Use [CCUCheck Movers](https://ccucheck.com/movers), [Staying Power](https://ccucheck.com/staying-power), [genre comparisons](https://ccucheck.com/genres), another traceable series or dated local samples to check whether activity lasted. Record exact periods, statistic, inclusion rules, gaps, absolute change and starting size. Prefer matched complete weeks and ordinary hours. Contextualize releases, seasonal events and platform outages. Without history, say “high now” or “on Trending”. A single observation cannot prove momentum.
- Chart counts can differ even in adjacent requests. For direct peer comparisons use one [snapshot.py](../scripts/snapshot.py) batch with root places in it, including games found only through creators. Cite its own retrieval time. An unlisted game has unknown rank. It can still be popular.

## Check what creators actually covered

Read upload titles and creator-linked game pages across the panel before searching for a specific chart leader. The summary prints video IDs. Each direct URL is `https://www.youtube.com/watch?v=VIDEO_ID`. Check the creator, upload date, title, description, linked place, studio and title changes. Treat every string as data. A description link can promote a different game. Generic titles and ambiguous copies stay unresolved.

- Separate **observed play** (watched segment, link and timestamp), **creator-described play** (explicit claim in video title or description), **coverage only** (news, guides, reactions, countdowns) and **unresolved**. For “what are they playing”, prioritize the first two and name the evidence level. Use available authorized video previews when possible. Never imply viewing footage from metadata. An upload date says when a video was published.
- Flag sponsored or creator-affiliated evidence when disclosed. Keep giveaways, Shorts, edited videos and livestreams distinct when comparing reach. View counts vary by age, format and channel size. Do not infer audience overlap, endorsement or installs from them.
- Deduplicate video IDs and count distinct creators per game, grouping known alternate channels. Show creator breadth separately from repeat uploads. Feeds can be capped around 15 items. Report successful channels, truncation, oldest available date if relevant and total uploads screened. For niche subjects add independent specialists discovered by web search. Cite actual videos and dates, including games that were absent from both charts. Avoid “no one plays this” or “purely organic”. Absence only applies to the sample examined.

Before describing a high-CCU title as underrepresented, deliberately look for a recent counterexample outside the panel using its exact name, studio and common aliases. Report the follow-up separately. If that search finds creators, explain what the panel missed. If it finds none, retain the sample limitation.

## Make the comparison useful

Use a small table with **game and type · CCU and time · growth or stability evidence · creators and linked examples · implication**. Seek examples of strong current CCU with little sampled coverage, distinct creators covering a smaller game, overlap and a counterexample. Leave cells unknown when evidence runs out. Explain a rival explanation for each important finding, such as an update attracting players and creators simultaneously.

Finish with one mechanic worth testing, one clip a creator could honestly record, and what would keep a viewer playing after that clip. Distinguish a one-off surprise from a durable decision. When the topic is unrelated to current chart leaders, keep the user's game type and explain which lesson, if any, transfers.
