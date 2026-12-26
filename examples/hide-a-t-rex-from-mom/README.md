# Hide a T-Rex From Mom!

**[Roblox Research](../../README.md) · Worked example · December 26, 2026**

> Your friend is the T-Rex. You hide their tail. Their nose pops out. Mom’s at the door.

![Concept art of a player pushing a green dinosaur’s tail behind the bed while Mom opens the door](cover.png)

*Original AI-generated concept art. This is a design proposal. No game has been built or playtested.*

[The game and the why](Brief.md) · [Trend report and sources](Market.md) · [Playtest plan](Playtest.md) · [Visual walkthrough](Sightlines.html)

## The decision

**Prototype one bedroom.** You can play alone or with a friend. Feed Rex so he can reach the pull cord to his secret attic. The snack also makes him longer than the bed. The only thing big enough to hide the extra bit is the laundry basket. Guess what Mom came to collect.

You can get Rex upstairs safely. Or you can open the squeaky lid, let him steal his favorite stuffed rabbit back from the wash and try to hide him before Mom turns around. Back in the attic, the rabbit becomes a tug toy you can play with together.

**The most useful test costs no Robux.** After a pair saves both Rex and the rabbit, give them a genuine exit. Will they swap jobs or try the harder inspection with no new prize? A second attempt after getting caught answers a different question.

## Why this game, this week?

| Evidence | Design bet |
| --- | --- |
| [Chop a Tree and Grow an Egg](https://www.roblox.com/games/86473586185495) was #5 Trending and #12 Playing. Its [weekly average](weekly.csv) rose from 67,790 to 233,598 concurrent players. | A growth payoff should change the very next move. Here it creates the hiding problem. |
| [Mouse Hide & Seek](https://www.roblox.com/games/94916318916766) climbed from 980 to 26,729 on the same basis. [Hide & Block](https://www.roblox.com/games/79899177267858) fell from 9,146 to 5,064. | Test the part only this room offers. Your friend can accidentally expose the other end of your dinosaur. |
| [GWK on Dec 20](https://www.youtube.com/watch?v=IXDW2D7er_0) and [ItsFunneh on Dec 23](https://www.youtube.com/watch?v=s1GUrtI4-U4) both linked a babysitting story interrupted by trouble. | A familiar responsibility going wrong makes a short, tellable story. Whether it works as comedy is open. |

**Where concurrent players could come from.** The shove makes a short clip someone can reproduce immediately. A solo arrival can start without a queue. A second player can be the animal, and both jobs affect the outcome. A saved nest gives the pair a place to return. If they master both checks, the next experiment lets a friend play Mom and call their bluff. The weakest link is the second voluntary round. If the joke runs out after one rescue, treat it as a short party game.

The [research notes](Market.md) distinguish live counts from weekly averages, list the counterexamples and link the original videos. No estimate of future concurrency, retention, sales or player enjoyment is implied.

## Try the example

GitHub renders the Markdown pages and data files. Download the folder and open the HTML files locally in a browser. No account, server or installation is required.

| Open | What to do |
| --- | --- |
| [First pick](First%20pick.html) | Give a fresh person this file alone. Compare three plain pitches before showing the cover or recommendation. No votes are filled in. |
| [Sightlines](Sightlines.html) | Step through the easy escape, the rabbit rescue and the harder inspection. Reveal a mistake at each step. This is a diagram. |
| [Why play?](Why%20play.html) and [Fun check](Fun%20check.html) | Record a prediction and later observations separately. Export notes before closing. |
| [Trends](Trends.html) | Filter the two charts and 87 upload records. Search for Eleons to see how one channel can account for seven links. |
| [Compare](Compare.html) | Compare 12 real listings. The counts are frozen. Only this board fetches external image previews on open. They may expire. |

## Reproduce the research

With the Roblox Research skill installed, a prompt like this starts a fresh study.

```text
$roblox-research Research what's trending on Roblox now and pitch one fresh game
with high concurrent-player potential. Explain why I'd click, why I'd play,
what would bring me back after a win and what would prove you wrong.
```

This example assumes a small team, phone controls and one or two players. A new run will have different chart positions and uploads. The cover, daily comparison chart, walkthrough and data checker were added for this case study. The [installation guide](../../README.md#install-in-codex) explains how to try another idea.

- [trends.json](trends.json) preserves two chart responses and the sampled public upload metadata. [snapshot.json](snapshot.json) contains the later peer batch and artwork links.
- [weekly.csv](weekly.csv) contains selected displayed values from [CCUCheck](https://ccucheck.com/movers?sort=absolute). [daily.csv](daily.csv) contains selected [RoCensus](https://rocensus.com/about) means and hourly row counts. Both include source URLs. The two services sample independently.
- Run `python verify.py` in this folder with Python 3.9+ to check the saved evidence and relative links offline. No packages are required. The check cannot validate a design hypothesis or refresh data.

This independent example uses public metadata, brief observations and source links. Third-party artwork and videos remain with their creators. The illustration is a concept reference for testing expectations. Use accurate footage of a working build before promoting a release.
