# Concurrent players and creator coverage

[Case study](README.md) · [Game design](Brief.md) · [Player tests](Playtest.md)

**26 December 2026 · UTC.** My strongest lead is a pet whose growth creates a hiding problem. Two games about growing or hatching eggs had large audiences. Two games about hiding moved in opposite directions. A few creators described routine household tasks interrupted by danger. The leap is whether anyone wants to play out that tension as comedy with a pet they care about.

## What was big and what was moving

[Top Playing Now](https://www.roblox.com/charts/top-playing-now) at 19:22:38 and [Top Trending](https://www.roblox.com/charts/top-trending) at 19:22:39, all locations and devices. I used the first 20 positions of each before comparing games. Both returned 20 distinct, usable rows. CCU means concurrent users, the players present at that instant.

| Question | Observation from the [saved charts](trends.json) | Effect on the pitch |
| --- | --- | --- |
| What was big? | [Anime Pixel Legends](https://www.roblox.com/games/127888232241302) led with 1,163,006. [Blox Fruits](https://www.roblox.com/games/2753915549) followed at 848,777. Those two RPGs supplied 30.4% of the 6,609,381 players in these 20 rows. | Two blockbusters could make an expensive genre look like an obvious bet. A small team needs a smaller experiment. |
| How broad was simulation? | 8 of 20 on Playing, 30.9% of its sampled CCU. 6 of 20 on Trending, 32.9% of 2,082,989. These include fishing, egg growth and sneaking into homes. | Inspect the action. A genre label alone would have put all three in the same bucket. |
| Where did surprise matter? | Survival occupied 5 of 20 Trending positions but only 11.4% of that list's CCU. Puzzle occupied 3. [GOOF](https://www.roblox.com/games/115294138309655) was #3, [Mouse Hide & Seek](https://www.roblox.com/games/94916318916766) Trending #6 (Party & Casual) and [Sneaky Thief](https://www.roblox.com/games/109520242064017) Trending #16 (Simulation). | Try a threat players understand in a second. They can see the doorknob turn while still choosing where to hide Rex. |
| Which titles crossed both lists? | Only Blox Fruits (#2 Playing, #1 Trending), [Fisch](https://www.roblox.com/games/16732694052) (#8, #2) and [Chop a Tree and Grow an Egg](https://www.roblox.com/games/86473586185495) (#12, #5), matched by universe ID. | Test what a visible transformation does in play. Don't assume the games all share a growth mechanism. |

Roblox's [Trending FAQ](https://www.roblox.com/charts/top-trending) refers to time spent over two weeks. The response saved in [trends.json](trends.json) describes relative growth in daily active users over one week. I use ranks only. The percentages above are shares of the players counted in each shortlist. The lists overlap and cover a fraction of Roblox.

## Check a second week before following a spike

![Daily average CCU. Mouse Hide and Seek climbs to 37,727 then drops to 27,995. Hide and Block falls from 6,214 to 3,596.](week.svg)

[Daily values and source links](daily.csv) · [Weekly values](weekly.csv) · [RoCensus methods](https://rocensus.com/about) · [CCUCheck Movers](https://ccucheck.com/movers?sort=absolute)

The first two numeric columns below are **means of daily mean CCU** in complete UTC weeks, transcribed from CCUCheck's 19:21 UK update on December 26. The last column is one later observation from a separate [Roblox Games API request](https://games.roblox.com/v1/games?universeIds=10780276483,9322514199,10769014381,10772740216,10563114921,10774649708,10774788635,10779440287,10789991794,383310974,10774954920,10066492989) at 19:25:03 UTC. Never subtract a live count from a weekly mean to calculate growth.

| Experience and advertised action | Dec 12–18 | Dec 19–25 | Live Dec 26 |
| --- | ---: | ---: | ---: |
| [Mouse Hide & Seek](https://www.roblox.com/games/94916318916766) · evade a cat or hunt mice | 980 | 26,729 | 44,806 |
| [Hide & Block](https://www.roblox.com/games/79899177267858) · break blocks to change the hiding place | 9,146 | 5,064 | 4,165 |
| [Sneaky Thief](https://www.roblox.com/games/109520242064017) · watch residents and get valuables home | 6,101 | 25,068 | 46,740 |
| [GOOF](https://www.roblox.com/games/115294138309655) · investigate a hotel with up to four players | 6,501 | 28,120 | 55,039 |
| [Chop a Tree and Grow an Egg](https://www.roblox.com/games/86473586185495) · risk carrying fruit home to feed an egg | 67,790 | 233,598 | 227,572 |
| [Steal An Egg](https://www.roblox.com/games/107778070777162) · grab eggs and hatch income-producing pets | 694,820 | 719,410 | 508,550 |
| [Adopt Me!](https://www.roblox.com/games/920587237) · raise pets, trade and build a home | 416,100 | 257,199 | 391,445 |

**What changes the decision.** Mouse Hide & Seek gained 25,749 from a tiny starting base. Hide & Block lost 4,082. [Mouse's daily series](https://rocensus.com/games/10780276483/daily.csv) then fell 25.8% from December 23 to 25. [Its update log](https://rocensus.com/games/10780276483/mouse-hide-seek) shows several releases that week. Launch timing, Christmas, updates and promotion could all change these counts. Bet one room on the idea. A second map can wait.

**Coverage matters.** CCUCheck compared 2,911 games with a prior average of at least 500 and readings every day in both weeks. Gainers also need a last reading at least one quarter of the prior mean. Decliners need at least 20 on average afterward and 10 on the last reading. Daily coverage can still miss hours. The table uses displayed endpoints, which are rounded.

For a cross-check I counted dated hourly rows in each [RoCensus export](daily.csv). Its 24-hour days for Mouse average 26,727 across Dec 19–25, close to CCUCheck's 26,729. RoCensus started tracking Mouse on Dec 15, so it cannot confirm the entire earlier week. [Santa Doesn't Knock](https://rocensus.com/games/10789991794/hourly.csv) has just 12 hourly rows on Dec 19. That partial observation stays flagged in the data and out of comparisons. Dec 26 was still in progress.

## What creators actually said they played

I screened 87 distinct public uploads from 11 English-language YouTube feeds in the seven days ending Dec 26 at 19:22:38 UTC. The [searchable panel](Trends.html) includes unrelated uploads. All feeds returned data. KreekCraft and Cookie Cutter each returned 15 entries, reaching back only to Dec 21 at 02:46 and 19:00 UTC respectively. Other coverage may be missing too.

These are **creator descriptions, title claims and links**. No footage was watched. Dates in the panel are publication dates in UTC. Channel counts describe this sample. The CCU column uses the [same 19:25:03 peer batch](snapshot.json) throughout.

| Game | Live CCU | Evidence from this panel | What it changes |
| --- | ---: | --- | --- |
| [Santa Doesn't Knock](https://www.roblox.com/games/71589465531690) | 18,849 | [GWK, Dec 20](https://www.youtube.com/watch?v=IXDW2D7er_0) and [ItsFunneh, Dec 23](https://www.youtube.com/watch?v=s1GUrtI4-U4) both link the same babysitting story. The listing promises a knock during a routine evening. Trending #20. | A mundane job interrupted by trouble can be explained in a title. The viewer still needs something to decide once they know the surprise. |
| [GOOF](https://www.roblox.com/games/115294138309655) | 55,039 | [Thinknoodles, Dec 26](https://www.youtube.com/watch?v=oO4HPJx4WkY) describes collecting parts under threat and trying hard mode. His description links the exact place. | Give the player a task to finish while hiding, such as rescuing a toy. The holiday horror audience may have little interest in comedy. |
| [Horror Stories](https://www.roblox.com/games/122110802796804) | 76,798 | [Flamingo, Dec 20](https://www.youtube.com/watch?v=CfJszMtKQQQ) and [GWK, Dec 24](https://www.youtube.com/watch?v=imCaQkQ_QpI) link the same place. Absent from both complete chart responses. | The feeds surfaced an extra candidate. A missing row leaves its rank unknown, even with a sizeable later count. |
| [Eleons](https://www.roblox.com/games/135338626509366) | 13,499 | Seven links, all RussoPlays, including [hatching, Dec 23](https://www.youtube.com/watch?v=fmc63Da6ljg) and [a gym win, Dec 24](https://www.youtube.com/watch?v=HxuaEKeVo4U). Absent from both responses. | Repeated episodes from one channel can make a game appear more widespread than it is. |
| [Adopt Me!](https://www.roblox.com/games/920587237) | 391,445 | Fourteen title matches across two channels. Cookie Cutter accounts for 13, including eight Shorts. Compare [a trade, Dec 26](https://www.youtube.com/watch?v=6wRWpNRgSNU) with [SunnyxMisty's trust test, Dec 26](https://www.youtube.com/watch?v=QlPd8I91Ov0). These are title matches. | The same game can support trading and trust stories. A falling weekly mean can coexist with heavy coverage. |
| [Steal An Egg](https://www.roblox.com/games/107778070777162) | 508,550 | #4 Playing at 520,634 in the earlier chart capture. No exact title or linked-place hits here. | Search outside the panel before inferring how players arrived. |

**Countercheck outside the panel.** Searching by title and studio found [GamerBlox on Dec 22](https://www.youtube.com/watch?v=MfY5f_uwPEo) describing Christmas egg opening by title, with exact place unresolved. [Axionrealm on Dec 20](https://www.youtube.com/watch?v=PDjhnfYJ7Q4) names the correct group, *and Collect Rare Pets*, in a guide. [MBT on Dec 20](https://www.youtube.com/watch?v=EN3JUxLOu9Y) identifies the Mouse studio in an overview. [FusionZGamer on Dec 23](https://www.youtube.com/watch?v=RG57TRUAGU0) also describes the babysitting setup. These stay outside the 87. Traffic origin, sponsorship status and incremental installs remain unknown.

I kept news and countdowns separate from claims of play, for example [Kitt Gaming's Dec 24 countdown](https://www.youtube.com/watch?v=gVLtRfd6Vcg) versus [the Dec 26 account of rolling for skins](https://www.youtube.com/watch?v=a31iDdrkwTk). A link in a description is a lead. Only 24 of 87 uploads included a place ID recognized by the helper. Shorts, streams and edited videos are mixed, so I didn't compare views.

## The closest games I could find

I searched variations of hiding a dinosaur, hiding a pet from parents, sneaking snacks, outgrowing a hiding spot and escaping household checks. I checked studio and root place against the [batch](snapshot.json). Descriptions are advertised actions. I didn't play these games.

- [Hide From Mom!](https://www.roblox.com/games/105099067392972) by Silly Pixel Studios had **86** playing. It advertises collecting snacks while avoiding Mom. In this pitch, the snack makes your companion physically harder to hide.
- [Hide A Pet](https://www.roblox.com/games/91608568201297) by kids don’t sleep club had **0** in the batch. Its [description](https://games.roblox.com/v1/games?universeIds=10769014381) advertised an age limitation, hiding pets and searching for opponents' pets. Access could affect the count. Our pet is an active partner whose nose can steal the laundry back.
- [Mouse Hide & Seek](https://www.roblox.com/games/94916318916766) offers a human opponent who can surprise you. A scripted parent may become predictable. That is the strongest reason to test a second round before investing in a collection.

I found adjacent promises. This search cannot establish uniqueness or name availability.

## What the art teaches

I inspected the icon and a public wide gallery image on Dec 26 at about 150 and 270 pixels wide. [Compare all 12 games](Compare.html) loads the captured URLs from Roblox's CDN. Images can expire and may differ from personalized Home art. The creators' images stay on their servers.

| Listing | What I could see | Decision for Rex |
| --- | --- | --- |
| [Mouse Hide & Seek](https://www.roblox.com/games/94916318916766) | A cat reaches into cheese toward a tiny mouse in the icon. The gallery puts both faces beside a hole. At small size the cat reads first. | Make one green head recognizable in the square. Reserve the entire room for wide art. |
| [Hide From Mom!](https://www.roblox.com/games/105099067392972) | A large angry parent dominates the icon. The gallery shows her asleep beside snack carriers. Their food is harder to read when small. | Make the exposed tail as wide as the avatar's arms. Show Mom in the doorway for context. |
| [Steal An Egg](https://www.roblox.com/games/107778070777162) | A character carries an oversized egg past a creature in the gallery. The relative size reads before the small value label. | Show the size problem through the bed itself. Leave out prices, arrows and rarity labels. |

[Read the design decision](Brief.md) · [Check what would change it](Playtest.md)
