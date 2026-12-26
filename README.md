# Roblox Research

**Give Codex a game type. Get one idea to prototype, the evidence behind it, and a way to find out if players would come back.**

```text
$roblox-research co-op fishing
```

[Install in Codex](#install-in-codex) · [Try it without Codex](#try-it-without-codex) · [Example study](examples/hide-a-t-rex-from-mom/README.md) · [Prompts](#what-can-i-ask) · [Apache 2.0](LICENSE)

## Install in Codex

**From GitHub** · Paste this into Codex, then open a fresh chat and try the prompt above.

```text
$skill-installer install https://github.com/sideicon/roblox-research-skill/tree/main/skills/roblox-research
```

If the installer reports a download or certificate error, ask Codex to retry with the installer's `--method git` option, or use the ZIP below.

**From a download** · [Download the ZIP](https://github.com/sideicon/roblox-research-skill/archive/refs/heads/main.zip), extract it, and open a terminal in the folder containing `install.py`. Run one command.

| Windows | macOS or Linux |
| --- | --- |
| `py install.py` | `python3 install.py` |

The local installer uses Python 3.9+ with no extra packages. It copies the skill to your personal skills directory and leaves existing changes alone. **No Python?** [Copy one folder manually](#manual-install) or use the browser tools below.

**One project only?** Add `--project "path/to/your/game"` to the install command, using your existing project folder. Start the new Codex chat **inside that project**.

**Check it worked.** Type `$roblox-research` in Codex and look for **Roblox Research**. Try this offline prompt for a quick check without live data.

```text
$roblox-research Offline, chat only. Players mine rocks to buy a pickaxe that mines faster.
Why would they bother? Give me one change and one way to test it.
```

Expect a reason players can see before swinging, a use for the upgrade and a test. If the skill is missing, restart Codex once and check the [folder path](#manual-install).

## Example · Hide a T-Rex From Mom!

> Your friend is the T-Rex. You hide their tail. Their nose pops out. Mom’s at the door.

[![A player tries to push a T-Rex’s tail behind the bed as Mom opens the door. Original AI-generated concept art.](examples/hide-a-t-rex-from-mom/cover.png)](examples/hide-a-t-rex-from-mom/README.md)

**The prompt** asked for a fresh idea based on current Roblox trends, why players would care and what could sustain concurrent users (CCU).

**The decision** was to prototype one bedroom. Feed Rex so he can reach the secret attic. Now he's longer than the bed. You can get him upstairs safely or risk opening a squeaky laundry basket to rescue his favorite rabbit. After a clean win, will friends swap roles without another reward?

**The evidence** includes [two Roblox charts, 87 uploads from 11 channels and 12 peer listings](examples/hide-a-t-rex-from-mom/Market.md). The study is frozen at December 26, 2026. The cover is AI-generated concept art. Player enjoyment and future CCU are open questions.

[Read the study](examples/hide-a-t-rex-from-mom/README.md) · [Why the loop might work](examples/hide-a-t-rex-from-mom/Brief.md) · [What would change the decision](examples/hide-a-t-rex-from-mom/Playtest.md)

## Try it without Codex

1. Download and extract the repository. Double-click **[Start here.html](Start%20here.html)** in the top folder. GitHub shows HTML as source, so open the extracted copy in a browser.
2. Choose **Build a prompt**. Enter a game type, copy the result and paste it into your preferred assistant. For current research, use one with web access.
3. Or use the four local tools independently. Compare pitches, trace a player's motivation, review a game loop or explain a CCU change. No accounts or Python required for the tools. Export worksheet notes before closing.

The browser builds prompts and runs worksheets. The assistant does the research. Automatic captures and saved reports depend on the assistant's file, web and Python access.

## What can I ask?

| Goal | Try this in Codex |
| --- | --- |
| Find a trend | `$roblox-research What's growing this week? Compare Roblox charts with what creators are playing.` |
| Make a game worth opening | `$roblox-research Give me three mobile horror pitches and a blind ballot. Solo developer, two weekends.` |
| Learn why players stop | `$roblox-research Players grow ingredients but ignore my potion shop customers. Why would they serve anyone?` |
| Improve feel | `$roblox-research My obby resets you after one miss. Rate the loop and teach me one Studio fix.` |
| Check the art | `$roblox-research Compare fishing game icons with the first minute they promise. Evidence only.` |
| Review rewards | `$roblox-research My pet game has a 1% rare egg. Check bad luck, the free route and whether a pass makes sense.` |
| Explain a drop | `$roblox-research Two full days. 12,000 players at 15 minutes each, then 8,400 at 17. Explain average CCU using only these numbers.` |

Append **chat only** to skip files or **offline** to skip live research. Combine them as needed. A genre alone is enough. Team size, devices, language and time budget are optional.

## What comes back?

A focused question gets a focused answer. A full study in a writable project usually creates a dated folder inside `Roblox Research/`. Open `Brief.md` first. If the captures worked, open `Trends.html` for chart and creator filters, or `Compare.html` for public listing art and counts. The matching JSON files preserve the sources and coverage gaps. Use the blank fun worksheet to record real playtests.

New live studies need internet access. The Python helpers use public Roblox endpoints and YouTube feeds without a Roblox login or API key. Public sources can change or be incomplete. The comparison board loads images from Roblox on open. The remaining local tools work offline. Share anonymized totals with your assistant and leave out private player details, tokens and cookies.

## Manual install

Copy [`skills/roblox-research`](skills/roblox-research) as a whole. In a standalone skill ZIP, copy the inner `roblox-research` folder. Find the folder containing both `SKILL.md` and `Start here.html`.

| Scope | Final file location |
| --- | --- |
| Windows, personal | `%USERPROFILE%\.agents\skills\roblox-research\SKILL.md` |
| macOS or Linux, personal | `~/.agents/skills/roblox-research/SKILL.md` |
| One project, any OS | `.agents/skills/roblox-research/SKILL.md` inside the project |

Create missing parent folders. Keep only one active copy. If you have an existing install under `~/.codex/skills/`, update it there. See [OpenAI's skills guide](https://developers.openai.com/codex/skills/).

<details>
<summary><strong>Project installs, updates and removal</strong></summary>

Run from the extracted repository. Use `py` or `python3` if that is how your system runs Python.

- `python install.py --project "path/to/your/game"` installs into an existing project. Replace the quoted path with yours.
- `python install.py --check` compares the installed files with this download without writing anything.
- `python install.py --update` backs up the previous folder outside skill discovery and prints its location. Run this from a new download. For project installs, use the same `--project` argument each time.
- To uninstall, move the installed `roblox-research` folder out of the skills directory. Your saved study folders stay in your project.

</details>

## Contributing and license

[Run the checks and build a ZIP](CONTRIBUTING.md) · [Read the skill](skills/roblox-research/SKILL.md) · [Browse the research guides](skills/roblox-research/references)

Copyright 2026 Roblox Research contributors. Original project files are licensed under the [Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE). Third-party names, metadata and linked art or videos remain subject to their respective rights and terms. This is an independent community project.
