# What could support high, sustained CCU?

## Own-data workflow

For a developer asking about their game, answer from their numbers first. Use the [offline CCU check](../assets/CCU%20check.html) when a visual comparison would help. Calculate the result directly even if you also share the tool. Four numbers can be enough. Never require a dashboard export when the supplied figures answer the question.

1. **Check comparability.** Identify the dates, timezone, complete duration, same filters and units. Distinguish average session time from total minutes per active player across all sessions. For a partial day or a daylight saving change use the actual elapsed minutes. Do not extrapolate from a live count. If the input is ambiguous, give a conditional answer and name the assumption.
2. **Size the loss.** Show old and new numbers, absolute and relative change, and the total player-minutes behind them. Avoid percentage change from zero. If one factor improves while the other falls, say which accounts for the net direction. Investigate the cause separately.
3. **Choose one split.** A player loss suggests first visits versus returns. A time loss suggests visits per player versus minutes per visit. A first-action drop suggests device and build. If counts are available, check them yourself. Otherwise tell the developer exactly which two totals to compare. Avoid adding other requests for data until they change a decision.
4. **Give conditional next steps.** Name the first fix for each plausible branch and a way to check it. For a reported D1 or D7 change, use original first-play cohorts, calendar and complete follow-up. A higher percentage can yield fewer actual returners. Use [launch.md](launch.md) for cohort and source checks.

**Worked answer using hypothetical numbers.** “Start with the 3,600 fewer daily players. With comparable full days, 12,000 × 15 minutes gives 180,000 player-minutes or 125 average CCU. Now 8,400 × 17 gives 142,800 or 99.17 CCU, down 20.7%. Additional minutes per player softened the decline. If first visits fell, compare impressions and starts at the largest lost source. If returning counts fell, check event timing and rejoin or save failures. Verify the pattern on another ordinary Monday before rebuilding. A D1 increase from 20% to 26% is six percentage points. Without the first-play cohort sizes we cannot tell whether more people returned.”

## Market research

Start with the specific player action that creates time worth spending and the way another player discovers it. Separate observed facts about peers, hypotheses about why they work, and the numbers needed to test those hypotheses in the user's game. Aim for satisfying sessions and voluntary returns. Treat idle time, captive queues and event waits as costs to investigate.

## Take the number apart

**Average concurrent users** = player-minutes inside the observation window ÷ elapsed minutes. Over a complete 24-hour day it also equals distinct daily active players × average minutes per daily active player ÷ 1,440. Count each player's time across all sessions and clip at the day boundary. Peak concurrency, one live count, daily unique users and visits are different measures. Uneven public samples cannot reconstruct a daily average reliably.

**Worked scenario.** 10,000 daily players averaging 12 minutes each yield about 83 average CCU. Reaching 125 on the same basis would require 15,000 at 12 minutes or 10,000 at 18 minutes. The arithmetic alone gives no reason to expect either outcome. Test the weaker part first. For an existing game with player counts, split daily minutes into new versus returning players. Check whether a surge comes from more starts, more returning people, more sessions per person, or longer sessions. Report the missing quantities if they cannot be identified.

## Compare one rising, one durable and one contrasting game

Use [trend evidence](trends.md) to choose informative cases. If a label lacks evidence, call it a candidate. Compare the same questions across the games. What action is immediately legible? What can someone do alone in a quiet server? What could they show a friend? What would change on the second try? What persists through an update? What happens when the novelty or seasonal reward goes away? Seek a smaller game with the same attractive feature. Explain why the feature alone cannot establish the cause of scale.

For a new concept, identify one likely bottleneck and one advantage over a credible substitute. For a live game, choose by measured loss and player consequence. Avoid benchmarking against an arbitrary hit. Use [similar-experience benchmarks](https://create.roblox.com/docs/production/analytics/analytics-dashboard) when the user supplies them.

| Where time or people may be lost | Diagnostic | Concrete first intervention |
| --- | --- | --- |
| Few visitors see the game | Eligibility, device availability, source mix or declining impressions | Verify listing quality and [Discovery](https://create.roblox.com/docs/discovery) requirements. Find where the intended audience can enter. |
| Many see it, few start | Compare relevant play-through metrics by source and artwork | Test one instantly readable action against one achievable result. Ask what each viewer expects. |
| Plenty start, few reach control | Compare joins, ready state, errors and time to first input by device | Make the small playable area load first. Test on an actual low-end phone. |
| Control works, first payoff fails | Watch a fresh uncoached attempt | Align spawn, instructions, sight lines and the first action with the tile. |
| Players finish once and stop | Separate forced loops, voluntary next decisions and satisfying finite endings | Give one new problem the earned tool solves. Test the decision with the same payout. |
| Parties arrive but cannot play together | Track time to first shared action, reunions and quits while waiting | Make the solo path playable immediately and allow a late friend to contribute. |
| Good first session, little return | Review mature D1 and D7 plus a meaningful return action | Restore a saved project or choice. Check whether returning players actually use it. |
| Event or video spike disappears | Compare pre-event, event and ordinary post-event hours by source and build | Preserve a new interaction in routine play. Test whether participants voluntarily repeat it after the reward ends. |

## Teach the popularity mechanism

If a design decision depends on why people play, [test that explanation](motivation.md). For instance, compare upgrade claims with actual use after unlocking. Keep that inference separate from the arithmetic of a change in CCU.

Describe a **moment worth showing** and a **reason to stay after seeing it**. For a co-op delivery game, a crate swinging across a gap is easy to film. One person steering the crane while another adjusts the line can keep friends trying different approaches. Test whether a new pair can recreate the rescue without voice chat or developer help. Give a solo arrival control of one lever at a time.

Check the whole path from clip or Home impression to a second voluntary choice and a later return. Compare qualified players and player-minutes, including early exits, across matched entry sources. A creator upload near a CCU spike is a timing association. A simultaneous update, paid campaign or recommendation change can explain both. Verify [acquisition](https://create.roblox.com/docs/production/analytics/acquisition) and [retention](https://create.roblox.com/docs/production/analytics/retention) definitions. Follow [launch.md](launch.md) for attribution and experiment design.

End with a ranked short list. **Fix now** the earliest blocker. **Test next** the interaction that could add enjoyable time. **Defer** expensive content until the player signal improves. For each choice state the observable result that would make you reconsider.
