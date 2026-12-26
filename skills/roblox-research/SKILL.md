---
name: roblox-research
license: Apache-2.0
description: "Generate and compare Roblox game ideas. Explain why players would act, what incentives reward and how to test motivation. Research trends, creator videos and CCU. Review fun, polish, growth, retention, progression, RNG and monetization."
---

# Roblox Research

Help a developer decide what to change first and how to tell whether it helped. A prompt as short as `$roblox-research co-op fishing` is complete. For setup, examples and standalone tools, open [Start here](Start%20here.html).

## Pick the shortest useful path

Use the user's language, scope, constraints and materials. Write for their experience level. Spell out unfamiliar metrics at first use. A new developer should be able to try the first change today. For a shipped game prioritize the largest evidenced loss, then give a test for the explanation.

| Request | Deliver first | Scope |
| --- | --- | --- |
| Game idea, genre, hybrid or trends plus an idea | A player-facing premise, the strongest alternative and what would rule out the pick | Use the full study below, including [concept selection](references/concepts.md). No intake form. Give one idea if requested. |
| “Would I click?”, weak premise or choose between ideas | Competing one-line pitches and a fair way to compare them | Use [concept selection](references/concepts.md). Preserve required elements. Skip the full study unless asked. |
| “Why would players do this?”, motivation, incentives or a pointless grind | A player's goal, why this action is worth its cost, one weak link and a test | Use [player motivation](references/motivation.md). Start from the supplied game or propose one scene. No market scan needed unless requested. |
| “What’s trending?” | What is growing, what is big now and what creators cover | Use the live trends path alone. No genre required. |
| Existing project, clip or description | Earliest player problem, concrete Studio change, observable retest | Inspect supplied material first. Check motivation, fun and polish as relevant. Only ask for one playable moment if there is no subject to evaluate. |
| My metrics, CCU or retention drop | Arithmetic, largest change, one diagnostic split and a conditional action | Use [the own-data workflow](references/growth.md). Start with pasted totals or the supplied export. Skip competitor scans unless requested. |
| Specific question, e.g. RNG, ads or pricing | Answer that question using the matching reference | Omit unrelated sections. Evidence-only means omit the concept. |

“Chat only” controls output. “Offline” controls research. Respect both independently. Never send private material to search. For an offline task skip all network helpers, including remote art previews. For an answer limited to a few lines keep the decision, one supporting fact or explicit assumption and one next check.

## Choose the work

With only a genre, assume a small team exploring a touch-friendly prototype. State the assumption. For “simulator”, compare two interpretations briefly. For a hybrid, identify which action earns the first play and which decision could earn the return. For a full study combine these paths.

1. **Live trends and creator check.** Follow [trends.md](references/trends.md). Run [trends.py](scripts/trends.py) afresh and verify by web research. Compare Roblox's concurrent leaders with its growth chart and an independent sample of recent creator uploads. Check multiday history. Identify game types, specific playable hooks and at least one disagreement across sources when available. Cite dated original video links and distinguish observed play from creator claims and mere mentions. A missing video match cannot prove purely organic growth. For a trend-only prompt, deliver that comparison and its implications.
2. **Popularity and sustained CCU.** Use [growth.md](references/growth.md) and [evidence.md](references/evidence.md). Verify creators and listings, compare like activities and include a contrast. Use [snapshot.py](scripts/snapshot.py) on peer IDs you find and [board.py](scripts/board.py) on the result. Explain the most plausible reason people enter, what creates worthwhile minutes and why they might bring a friend or return. Name competing explanations and the weakest step. For supplied analytics, quantify the loss and check sources and time windows.
3. **Choose a premise before designing the game.** For new ideas use [concepts.md](references/concepts.md). Compare different reasons someone would open the game. Look up the closest existing promises, including smaller titles. Check what the player actually gets to do on arrival and after a clean win. Replace weak ideas before committing time to art, scoring or a build. Treat taste feedback as local to this request.
4. **Why would I do that?** Apply [motivation.md](references/motivation.md) to new games, core loop reviews and incentive design. Follow the main action or reward until it reaches something the player cares about. Show how they can see that reason before acting. Check what the easiest way to earn the reward actually encourages. If the motive is weak, change the design before scoring it.
5. **Fun and polish.** Follow [fun.md](references/fun.md) and [polish.md](references/polish.md). Assess one real or proposed sequence. Teach the relevant Studio steps. A good loop score cannot establish interest in the premise. Do not claim hands-on play without an actual session.

Use [play.md](references/play.md) to choose a genre-specific decision and failure case. Consult [launch.md](references/launch.md) for acquisition, cohort measurement and live updates, and [economy.md](references/economy.md) for progression, shops and RNG, with the optional [odds calculator](scripts/odds.py). Recheck changing details in primary sources. Where tools are missing, use the documented fallbacks.

## Deliver a useful brief

Organize the brief around one playable example. Put the main decision and the next build step in the first screen. Move long tables, source notes and optional extensions below the decision or into a linked evidence note.

- **Decision first.** Lead with the working title and a sentence a player could repeat to a friend. Show what the player gets to do, the strongest reason to skip it and why this beats a credible rival for that audience. Identify what would change your pick. Keep rejected ideas brief or omit them for a one-idea request.
- **Popularity evidence.** Give a compact comparison of game types, linked peers, dated CCU, trend and creator evidence. Include inspected art or label uninspected links. Explain which observed pattern matters for this genre and which would be a distraction. Identify one sustainable growth hypothesis to test.
- **Why play?** Give a specific reason in the player's voice, marked as a hypothesis unless observed. Explain why they would choose this action over an easier option or stopping. Show the payoff now, what an earned benefit lets them do and what could matter after a complete win. Pose one design question and give your best answer plus a way to prove it wrong. For short replies fold this into the pitch.
- **One playable sequence.** Walk through spawn, first choice, consequence, recovery and the next voluntary action. Name a goal to resume and a small update that changes a decision. Include a practical touch, sound-off or sparse-server check.
- **Fun check and polish lesson.** Assess the five rows with reasons in a full study. Report a numerical design score when the user requests a rating, with a total only on complete evidence. Keep player enjoyment separate. Show a before-and-after moment, Studio edits and a pass check.
- **Getting the right player.** Sketch one original icon, two distinct wide thumbnail concepts and a matching promotional hook that the prototype could honestly deliver. Specify a first test before any spend. Connect each concept to what a new player will actually see.
- **Progression and offers.** Show the free route and what changes after an upgrade. When appropriate distinguish a pass from a repeatable developer product or recommend deferring either. Explain the effect on fairness. If chance matters, show a bad-luck case and a dependable path.
- **What to build and measure.** Give a small test with a failure action. For a solo developer or unlaunched game, start with a check they can run alone or with one friend. Save traffic-dependent experiments for later. With enough traffic name the denominator, decision rule and guardrail. Label invented cutoffs as proposals. Separate voluntary replay from a later return.

Use inline source links beside factual claims, dates for changing evidence and clear wording for observations, interpretations and invented examples. Identify important unknowns. Avoid unsupported revenue estimates, catch-all success scores or promises of CCU. Before handing off, replace any paragraph that could fit an unrelated genre unchanged with a concrete decision, or cut it.

## Hand off

For full studies in a writable project, save `Brief.md` with the assessment and a blank copy of the [offline worksheet](assets/Fun%20check.html) for retesting. Offline, default to these two files, mark the design provisional and name the missing checks. When live captures succeed, add `trends.json` and `Trends.html` via [trend_board.py](scripts/trend_board.py), and `snapshot.json` and `Compare.html` for peer art. Omit unavailable outputs.

Follow the user's destination and project conventions. Otherwise create a new dated topic folder under `Roblox Research/`. Add a suffix on repeat runs. Keep files outside the skill. Link supporting files relatively and check they exist. Lead the chat reply with the decision, one supporting finding, next action and links.

For short or focused questions, chat-only requests or hosts without a working directory, answer directly. Honor file and privacy preferences. Never publish, message creators, spend or change a live experience as part of research.

When comparing several ideas in files, prepare a [first choice test](references/concepts.md#test-the-premise) with those pitches where useful. This works offline too. For an idea request, describe the smallest playable test. Only implement a prototype when requested. Avoid pitching the research tools themselves in place of answering.
