# Choosing a game someone might open

Use this for an original concept, a shortlist, or “the idea doesn’t make me want to click.” Start with the moment a player imagines getting to do. The title, art and controls come later. Do not force a new premise on someone who wants to improve their existing game.

## Find competing reasons to play

**Separate observations from old pitches.** When reusing a report, extract facts from its captures and source links first. Previous recommendations, sample prompts and worked examples are design opinions. They can accidentally seed every new idea with the same theme. For a fresh pass, put them aside until the options are written. When a user has already rejected the premise, change the player’s ambition or predicament. A new name, bigger props or a different control scheme can leave the rejected idea intact.

1. **Name the player and their alternative.** “A friend group deciding what to play together for ten minutes” is more useful than “everyone.” Use the supplied game type and any constraints. Keep the audience assumption reversible. When the user likes several examples, preserve the range. Treat their reaction as one preference, never as audience demand.
2. **Read the games behind the ranks.** For each serious contender identify a specific observable action in a relevant peer, the desire it might serve, the part your concept preserves, and the leap still untested. Check a smaller or declining counterexample. Broad genre counts, a hit's audience size and a creator's funny clip cannot establish demand for a new premise. Use [trend research](trends.md) for current claims. Offline, mark analogies as hypotheses.
3. **Explore genuinely different promises.** For a broad request sketch several divergent options before selecting. Try a power people wish they had, a familiar activity with an unexpected consequence, or a social dilemma. Vary the desire and the decision. Three reskins with the same upgrade loop count as one. Respect a fixed genre. A peaceful game can offer belonging, expression or discovery without danger.
4. **Write each pitch without the sales copy.** In one short line, give the player a role or action, a concrete surprise or payoff and something to wonder or decide. Use words someone might actually say. Remove titles, rarity labels, marketing adjectives, updates and future features. Can a target player still picture a moment they want? Write the strongest reason they might keep scrolling. Revise weak options before building out a winner.

If the request is for one idea, compare alternatives during selection and present one answer. For a shortlist give equally developed one-liners before naming the recommended test. State why your pick wins over the strongest runner-up for that audience, even in a short answer. Do not demand a vote, favorite genre or team size to start. If the user wants a blind choice, withhold your preference until the choice is recorded.

## Try to disprove the front-runner

- **Closest substitute.** Search for the same promise in the user's language and common aliases, including listings away from the chart. Search by verb and consequence as well as name. Open the listing and distinguish advertised features from observed gameplay. If another game delivers the same reason to click, make the player's first decision meaningfully different or replace the idea. Missing results cannot establish uniqueness.
- **Expectation.** Describe a single honest thumbnail frame and what a newcomer should expect to control. Can they do it on the first free attempt? If the best moment is a late unlock, move a simple version forward or change the pitch. If the idea only sounds good after a paragraph, try a different fantasy.
- **Motivation.** Once the surprise is over, [why would someone choose this action](motivation.md)? Compare what the finalists let players achieve or feel. If the real answer depends on a reward, show what players want to do with it.
- **Choice after success.** Play through an ordinary success in words. Then change one condition and show a different sensible strategy. Remove coins, streaks, new maps and a second chance at an unfinished goal. Identify what is still worth doing after a perfect run or which satisfying ending completes a finite game. A game can be a good five-minute activity and a weak bet for sustained concurrency.
- **Roblox fit.** Show what another actual player adds, where they might get stuck waiting or griefing, and how a solo arrival plays if that matters. A hypothetical future editor, trading market or social hub cannot carry the case for replay today. If the argument depends on a friend interaction, test it with two people before recommending a build.
- **Choose using the same questions.** Compare the finalists on immediate desire, nearest substitute, first playable proof, different decision after success and the cost of finding out. The easiest prototype can lose on appeal. Name the biggest uncertainty and what evidence would reverse the pick. If every candidate is weak, change the premise and try another direction. Recommend the best experiment without predicting CCU or fabricating click scores.

**Worked contrast.** “A two-player restaurant with upgrades” names the product. “You run a drive-through for giants. Your friend has to climb inside each sandwich to build it” gives the player a specific job. If actual play is clicking a menu to add lettuce, that promise fails. Try letting the climber place a pickle as a ramp while the cook rotates the sandwich. See if they choose a different route when the bread starts sliding. A solo player could pin the sandwich and climb. The risk is waiting while the other person works. If that consumes most of a round, change the roles before adding recipes.

## Test the premise

Use [First pick](../assets/First%20pick.html) or plain text. For a new concept the first useful test can cost one conversation. Write comparable lines of similar length for the same audience. Include a credible competing pitch. Keep production value, social proof and your recommendation hidden. Leave a real option to pick none. Ask once per person before explaining anything.

1. **Interest.** “Which would you open first, if any?” Rotate order across people. Test bare premises first. Use a separate group if comparing titles or art. A title test and a premise test answer different questions.
2. **Expectation.** After the choice, ask “What did you think you'd get to do?” and “What made you choose or skip it?” Use their words. If they expected something more exciting, either make that action real or tighten the pitch.
3. **Interpretation.** Report raw choices out of completed ballots including skips, the audience and the mode. Keep nonresponses separate. A split or small sample is a lead. This exercise measures stated preference, never platform click-through, fun, market share or retention. If people understand and pass, change the premise. If they choose it but misunderstand, fix the promise. If they choose and understand it, test the first playable moment.
4. **Follow-through.** Watch actual starts, successful first actions, voluntary repeat after success and subsequent returns separately. Use [the fun review](fun.md) for play and [acquisition guidance](launch.md) for actual listing metrics. A high score in one stage cannot rescue a failure at another.

When comparing ideas in a writable study, prepare a local ballot with the exact pitches using [first_pick.py](../scripts/first_pick.py). Run from the new report folder with two to five repeated `--idea` pairs. Keep each title within 50 and each sentence within 110 UTF-16 units. Put only public-safe game ideas in this file. Pass arguments as data and use the host’s safe quoting for user text.

```sh
python -B "<skill-directory>/scripts/first_pick.py" --idea "Giant Diner" "Build lunch for giants. Your friend has to climb inside each sandwich." --idea "Table for Two" "Run a tiny rooftop cafe where each guest brings a piece of your garden." --out "First pick.html"
```

Open the ballot, review the entries, then start the first turn before handing over the screen. Keep the analysis in the brief. No responses are prefilled. If Python is unavailable, copy the blank HTML and provide the lines to enter. For brief or chat-only work, just give the comparison or a question the developer can try with a friend.
