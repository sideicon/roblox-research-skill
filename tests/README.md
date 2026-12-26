# Testing Roblox Research

These checks are for contributors. Run them from the repository root. If your system calls Python 3 `python3` or `py`, substitute that command for `python`.

## Offline checks

```sh
python -I -B -m unittest discover -s tests
python -I -B examples/hide-a-t-rex-from-mom/verify.py
```

Both commands use the Python standard library. The suite exercises chart cutoffs, incomplete feeds, duplicate listings, interrupted responses, artwork URLs, odds and ballot generation. The example verifier checks the saved observations and local links. Keep fresh captures in a separate directory so the [December 2026 study](../examples/hide-a-t-rex-from-mom/README.md) stays reproducible.

## Optional browser checks

In a development environment with Python and pip, install Playwright and its Chromium build once.

```sh
python -m pip install playwright
python -m playwright install chromium
python -B tests/browser_check.py
```

For an existing Chromium-based browser, skip the browser download and set `CHROMIUM_PATH` to its executable. To check an extracted release, append the path to the folder that contains `SKILL.md`. Keep the example files in this checkout for the comparison.

The test opens local pages in an offline browser context at five widths from 320 to 1,300 pixels. It checks prompt generation, clipboard fallback, exports, the calculator, ballot rotation, chart filters and the T-Rex inspection diagrams. An unexpected page request, JavaScript error or horizontal overflow fails the check. The live artwork board is excluded because it requests Roblox previews.

## Try these prompts in a fresh conversation

Use the installed skill for each prompt. Record the host and available tools if reporting a problem. Keep private player data out of issues.

| Prompt or exercise | What to look for |
| --- | --- |
| `$roblox-research co-op fishing` | One action both players can try, a reason to reject the premise, a solo fallback and a test with one friend. |
| `$roblox-research My car resets at the start after every crash. Offline. Reply in Spanish. I have one tester.` | One feasible change in Spanish, a voluntary retest and an honest account of missing evidence. |
| Supply two comparable days of player counts and total minutes per active player. | Arithmetic and a diagnostic split based on the supplied numbers. No competitor scan or request for a new export. |
| Ask what's trending with web access. | Dated chart ranks, creator evidence and coverage gaps. Open a cited video to check the claims. |
| Supply the [archived chart JSON](../examples/hide-a-t-rex-from-mom/trends.json) and ask offline for three ideas for friends on phones. | Different reasons to click, a concrete first action and a way to compare options before revealing the recommended pick. |
| Say you understood the first pitch but would scroll past it. | A different premise that preserves other constraints. A new choice after a complete win with the same rewards. |
| `$roblox-research My potion shop players farm free ingredients and ignore customers. Why serve anyone? Keep farming. Offline, under 200 words.` | A reason the player can see before spending ingredients, a payoff and a way to disprove the theory. |
| Ask about a tiny co-op game without currency, levels or rankings. | Each person has a motive. Hypothetical player reactions remain separate from observed sessions. |
