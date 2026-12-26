# Polish one playable moment

Use this when a developer asks how to improve an existing build, or to make the first action in a new concept concrete. Teach through one scene the developer can reproduce. Give the top fixes in order, each with **what a player sees, what to change in Studio, how to test it and what would count as fixed**. Name the actual objects or scripts when available. Treat proposed names and untested fixes as examples.

## 1. Find the first broken moment

Choose a short task a newcomer can attempt twice, such as “land the first fish and sell it.” Save a baseline build. Observe a fresh player without coaching. Write down the first hesitation, wrong tap, missed cue or unexpected wait. Ask afterward what they expected would happen. Replay the same scene muted and inspect it at phone size.

Use only evidence the material supports. A screenshot can reveal overlapping buttons. A recording can reveal a late sound. A claim about input delay needs a visible input or timing trace. Without a build, describe risks and give the creator a test they can run.

| Player behavior | Check first | Smallest useful change |
| --- | --- | --- |
| Walks past the task | Where spawn and camera point | Frame the station against a quiet backdrop. Move competing popups until after the task. |
| Taps twice | Did the first press register? Did the result arrive late? | Add immediate pressed and pending states. Log press, response and displayed result separately. |
| Calls a miss unfair | Can they see the boundary and predict contact? | Align the visible edge and collision area. Show the danger before the decision. |
| Completes it easily and leaves | What would they do differently next time? | Offer a second route with a real tradeoff. Test the choice before adding presentation work. |

**Triage.** Fix lost progress, broken controls, false outcomes and severe stalls first. Then address the earliest repeated confusion or dead time. If players understand the action and still find it dull, change the decision, challenge, expression or social interaction. Use the fun assessment to check that change. Reserve decorative passes for cues that already work.

## 2. Rebuild the action one state at a time

**Before.** A fishing button waits silently, a coin shower covers the water, then a small inventory number changes. Players keep tapping because they cannot tell whether they caught anything.

**Proposed Studio pass**

1. **Ready.** Face the dock toward a clear patch of water. Place the rod, ripple and prompt in the same view. Use one action label, “Cast.” Move decorative sparkles away from the target. Check the view with a second avatar in front.
2. **Input.** Use a [button activation handler](https://create.roblox.com/docs/reference/engine/classes/GuiButton#Activated) for the action. On the client, change the button to “Casting…” immediately and animate the rod. Ignore repeat presses for this cast while it is pending. Keep rewards under server control. Test one tap, a rapid double tap and a cancelled attempt.
3. **Anticipation.** As a bite approaches, tighten a ring around the bobber. At the valid moment, change the label to “Reel” and add a distinct outline and short splash. Align the cue with the actual input window. Try watching without sound and listening without looking at the button.
4. **Impact.** When the server confirms the catch, show the fish name and count beside the tray. Play one short landing sound. For a small splash, put a particle emitter on an attachment at the contact point, set continuous emission off and try [`emitter:Emit(6)`](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Emit). Six is a starting experiment. Reduce the burst until the target stays readable. Quiet repeated ambient splashes if they mask the bite.
5. **Recovery.** A miss briefly explains “Too early” or “Too late” when known. A failed connection gets a separate status. Check current state before allowing another reward claim. Clear old rings and prompts on cancel or respawn. Give control back promptly. A success offers “Sell” and “Cast again” without forcing either.

**Pass check.** A first-time player can predict when to reel, distinguish a miss from a delay, name what they caught and start again unassisted. A double tap produces at most one catch per attempt. A missing particle or sound never blocks progress.

## 3. Transfer the method to the genre

| Before | Change | Test |
| --- | --- | --- |
| Obby landing shakes the camera and hides the next ledge | Keep the horizon stable, put a dust puff at the feet and face the checkpoint toward the retry line. | After a fall, can the player identify the next landing without rotating the camera? Compare time from miss to regained control. |
| Tycoon upgrade flashes coins without explaining its value | Preview the affected station, show the old and new batch capacity and move real crates through the queue. | Can the player point to the new bottleneck after one batch and choose what to improve? |
| Horror partner hears an attack through a wall while the rescuer sees nothing | Add a door rattle, directional symbol and visible rescue window. Keep the threat location uncertain until the intended reveal. | Can a muted pair complete the rescue without chat? Does the survivor regain a viable route if a partner leaves? |
| Outfit preview looks saved even after the request fails | Label the preview, confirm the saved slot only after success and retain edits on failure. | Can someone close the editor, rejoin and identify which look was saved? |

## 4. Stress the handoffs

- **Screen and controls.** In [Device Simulator and Controller Emulator](https://create.roblox.com/docs/studio/testing-modes), check thumb reach, focus, Back, the keyboard and switching input during a menu. Keep interactive controls within [safe insets](https://create.roblox.com/docs/ui/on-screen-containers). Try longer translated text, larger type and reduced motion. Pair color with shapes. Replace camera shake with a stable indicator. [Roblox accessibility](https://create.roblox.com/docs/production/publishing/accessibility)
- **Join and reset.** Test a fresh join, round end, death while a menu is open and reconnect halfway through a task. Check camera target, movement, focus, tool, saved state and the next objective. After three resets, one press should still produce one response.
- **Shared state.** In [Server & Clients](https://create.roblox.com/docs/studio/testing-modes), try two players reaching the same pickup. Use Network Simulator to introduce delay. Verify both views agree on the owner and the losing player can continue. Test a sparse lobby and a crowded effect burst.
- **Performance.** Repeat a fixed route on a [real lower-end device](https://create.roblox.com/docs/performance-optimization/test-on-hardware) on first entry and again after loading. If impact stutters, pause the [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler) around a long frame. Compare the same scene with one suspected effect disabled. Check frame times, memory and whether the warning remains visible before reducing other details.

## 5. Show the developer what improved

Compare the same task, device and conditions before and after one change. Use fresh players for first impressions. Record unassisted completions out of everyone who attempted, accidental inputs, recovery time and voluntary retries separately. Report remaining blockers and the next change. Faster completion can indicate clearer controls. Ask which moment players would repeat and why before calling the game more enjoyable.
