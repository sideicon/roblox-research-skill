# Would they choose to hide Rex twice?

[Overview](README.md) · [Design](Brief.md) · [Market evidence](Market.md)

**Status · ready to test.** No participants, ratings, clicks or play sessions have been recorded. This is a plan for trying to disprove the recommendation. The estimated times and decision rules are proposals for this project.

## 1 · Would they open it?

Give someone deciding what to play with a friend the [First pick ballot](First%20pick.html) on its own. This page and the cover give away the recommendation. Use premise mode, start the turn before handing over the screen and rotate who sees each order. Ask once per person. Let “none” stand. No votes come with the example.

Ask *“What did you think you'd get to do?”* and *“What made you choose or skip it?”* after they decide. Record each choice out of all completed ballots, including skips. Keep nonresponses separate. Compare the three pitches on the same questions.

| Premise | What could beat Rex? | What would have to work on a second try? |
| --- | --- | --- |
| Hide a T-Rex From Mom! | The first sight gag is easy to explain. The player may want a chase or a pet simulator instead. | An extra look changes the safe side, and switching roles changes who makes the decision. |
| Steal a Skyscraper! | Giant power and a pocket-sized bank could sell the fantasy in one frame. [Eat The City!](https://www.roblox.com/games/132656935310517) already offers consuming buildings. This bet is exchanging size with one object at a time. | Stay tall to step over barricades or swap with a duck to slip down a drain. Costs more to test the camera and collision at both scales. |
| I Am the Haunted House | Being the whole building may excite players who want control. [Make A Haunted House](https://www.roblox.com/games/109900990473922) already offers designing a route to frighten guests. This pitch moves rooms while hunters are inside. | Split a pair of hunters or lure both into a trap. Harder to read on a small screen and needs believable moving visitors. |

**What reverses my pick.** If people accurately picture Rex and consistently prefer the bank across fresh conversations, test the bank first. If people choose Rex expecting to roam the world as a dinosaur, show the tail shove earlier or change the pitch. A handful of friends can expose a misunderstanding. They cannot estimate Roblox click-through.

Next, with fresh viewers, show the cover alone at phone size for a few seconds. Ask what they expect to control. Try the rescue image separately when it exists. Keep the title, size and surrounding listings the same. If the action is hard to identify, fix the image before spending.

## 2 · Can the joke survive contact with a player?

**Today, alone.** Use [the diagram](Sightlines.html). Cover each explanation and predict which end Mom sees. Then use a book for the bed, a pencil longer than the book for Rex and a cup for the basket. Push the pencil in until the opposite end appears. Move to the doorway and then to the side. If both ends are visible from Mom's side, change the camera or the bed before writing detection code.

**With one friend and a rough build.** Let them start solo on a small muted phone. Say only “Try this for as long as you want.” Watch the first wrong action. Don't describe the basket, the bunny or the replay option. After they decide, ask what they were trying to do. Play as a pair next and exchange jobs if they want to. Record that session separately because they have seen the trick.

| Observation | What it might mean | Next edit |
| --- | --- | --- |
| The player never feeds Rex. | They feel safer while he's small or never saw the cord. | Show him trying to reach the hatch before presenting the snack. Ask what they expect feeding to change. |
| They cover the tail but blame the game when caught. | The inspection changed without a readable cue. | Show a footprint destination and the exact exposed part on a miss. Retest before adjusting speed. |
| Both players press the right thing and one sees a different result. | Shared state is broken. | Resolve the same turn on both clients, including late input. Exclude this run from judgments about motive and report the failure. |
| They notice the bunny, understand the risk and always save only Rex. | The rabbit may matter less than a clean escape. | Give them the saved bunny in a test copy. If they ignore tug, try a different goal. If they play with it, show that interaction before the choice. |
| They win, laugh and close the game. | The gag may have a satisfying ending. | Accept a short experience or revisit the central choice. Don't buy traffic to solve a replay problem. |

## 3 · Is the rabbit worth the risk?

Run one small comparison after the controls work. In both setups players see the same rabbit, hear the same cues and get the same free attic. One group sees Rex glance at the basket. In the other he reaches for the rabbit and the rabbit squeaks, with a visible ear wiggle for muted play. The second version tests whether a **visible bond** changes what players try.

Keep the walk length, path, input rules, scoring, number of prompts and ending fixed. Use fresh players for each version. Look for a deliberate grab, whether the pair still gets out together and whether the person later starts tug unprompted. If more people reach but fewer get out, test a more forgiving cancel window. If they collect the bunny and ignore it afterward, the extra challenge itself could be the attraction.

**After both inspections are familiar.** If a pair still wants another try, offer a job swap, a regular repeat or a paper test in which one friend plays Mom. Keep an exit available. Ask what they noticed the other player doing. Stop if every explanation comes down to guessing. Record this comparison separately from first-session replay.

### Leave a real exit

After a successful rescue, offer the attic, another inspection and leave with equal prominence. No autoplay, bonus or countdown. Record what happens next in the same session.

- **Retry** means returning after getting caught.
- **Unfinished business** means trying for a bunny missed on a safe escape.
- **Voluntary replay after success** means choosing a new inspection and making the first deliberate move after already escaping with the bunny.
- **Later return** means coming back on a different day. Separately record whether the player played tug, fed Rex or started an inspection.

For each participant record attempted actions, observed outcome, what they told you afterward and another plausible explanation. Keep notes local and omit identifying details. Use [Why play?](Why%20play.html) to compare the prediction with the observation, then [Fun check](Fun%20check.html) to keep design and real sessions separate. Export notes before closing.

Ask *“How much did you enjoy that part, from 1 to 10?”* once per person, including early leavers where possible, then *“What would you change?”* Report replies out of invitations, median, range and any split. Keep the two jobs separate. A happy dinosaur can hide a bored partner.

## 4 · Would it support sustained concurrency?

Average concurrent users over a full UTC day = total minutes spent in the experience during that day ÷ 1,440. Equivalently, multiply distinct active players by their average total minutes across all sessions, then divide by 1,440. Clip sessions at midnight.

**Sensitivity check, invented numbers.** At 100,000 daily players and six minutes each, the average is about 417. If one quarter voluntarily add a two-minute round with the same daily audience, that adds 50,000 player-minutes, about 35 average concurrent players. That modest gain is a reason to measure new starts and returns too. No audience size or session length is forecast here.

| Decision | Count once per eligible person | Response to a miss |
| --- | --- | --- |
| Did the tile deliver? | First joins reaching a confirmed shove or scoot within 60 seconds ÷ all recorded first joins. Count client-ready failures separately. | Split by device and entry source. Fix loading or the opening cue first. |
| Did they want the risk? | Deliberate rabbit attempts ÷ players with a real opportunity to see and make that choice. Also report opportunities ÷ first joins. | If few saw the chance, fix visibility before changing the reward. |
| Was a second round voluntary? | Players who started a fresh attempt after full success ÷ all first joins, and again ÷ everyone who escaped with the bunny. | A low share among finishers challenges the repeat-play hypothesis. |
| Was returning worthwhile? | New players seen again on exact UTC day 1 or 7 ÷ that original new-player cohort with the full day elapsed. Also report the subset performing a core action over the same base. | If visits return but play does not, inspect the saved room and first visible goal. |
| Did co-op help both people? | Pairs in which both acted before the first check ÷ all pairs starting together. Track time spent waiting and each role's exits. | Restore solo control fast, then give the less active role a consequential choice. |

Use [Roblox acquisition](https://create.roblox.com/docs/production/analytics/acquisition) and [retention](https://create.roblox.com/docs/production/analytics/retention) alongside these custom measures. Home engagement, a premise ballot and a paid click answer different questions. Compare the same source, device, build and weekday where possible. Keep event peaks separate from ordinary days.

**Only with enough traffic.** For the rabbit comparison, assign each solo room or pair once at first entry and analyze independent rooms. Keep the same variant if the room retries. Predefine handling for returning partners and mixed assignments. Primary result is rooms with an intentional grab during the first inspection divided by all eligible assigned rooms. Count early departures in the denominator. Guard against a drop in first-session escapes and participation by both partners. Decide the smallest worthwhile improvement, tolerable losses, sample size and fixed horizon from baseline data before starting. Adopt the cue only when the interval clears the improvement threshold and guardrails pass. If the interval spans useful and trivial effects, call it inconclusive.

**Spending decision.** Fix unrecognized shoves first. Test voluntary replay second. Defer ads, a shop and more rooms until players understand the premise, enjoy both roles and choose another plan without a new prize.
