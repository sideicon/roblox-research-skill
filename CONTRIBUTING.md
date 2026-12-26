# Contributing to Roblox Research

Start with a decision a developer needs to make. Include a short prompt, what happened and how someone else can tell the answer improved. Reproduce issues with fictional numbers, public game IDs or the saved example. Keep player records, private builds, credentials and custom study exports out of issues and commits.

## Where changes belong

- [SKILL.md](skills/roblox-research/SKILL.md) routes requests. Put specialized advice in the corresponding [reference](skills/roblox-research/references) and keep the skill usable after its folder is copied on its own.
- [Helper scripts](skills/roblox-research/scripts) run with Python 3.9+ and the standard library. Use saved or synthetic responses for tests. A failed request and a game with zero players mean different things.
- [Browser tools](skills/roblox-research/assets) should work from extracted files on a small screen. Keep the worksheets local. Make external requests explicit where a feature needs them.
- [Hide a T-Rex From Mom!](examples/hide-a-t-rex-from-mom/README.md) is a dated worked example. Keep historical observations intact. Put later research in a new study with timestamps, source links and explicit gaps.
- [install.py](install.py) lists the files that ship. If you add a resource, include it there and confirm the extracted ZIP works. Keep the [license](LICENSE) and [notice](NOTICE) identical at the root and inside the standalone skill.

## Run the offline checks

From the repository root, use Python 3.9+ with no extra packages. Substitute `py` on Windows or `python3` on macOS and Linux as needed.

```sh
python -I -B -m unittest discover -s tests
python -I -B examples/hide-a-t-rex-from-mom/verify.py
python -I -B tools/package.py
```

The last command builds and verifies `dist/roblox-research.zip`. It uses the installer's file list, excludes local notes and wraps everything in one `roblox-research` folder. The full repository also includes the launcher, study, tests and installer.

For UI changes, follow the [browser checks](tests/README.md). For instructions, try a fresh conversation with just a genre, an offline problem and a request for recent evidence. Record any remaining limitations. Separate designer expectations, observed actions and reported enjoyment.

## Before a release

1. Review the staged file list. Exclude private data and third-party media. Recheck changing documentation and public endpoints.
2. Check a clean download. Open **Start here.html**, build both prompt types and try the example walkthrough. Install the skill in a disposable project and confirm Codex finds it from that project.
3. Run the checks above. If publishing a release, attach the verified standalone ZIP. GitHub's source download already includes the full example. The [workflow](.github/workflows/checks.yml) tests and packages the skill. It has read-only repository permissions and publishes no release.

Contributions are submitted under the project's [Apache License 2.0](LICENSE). Share only material you have permission to contribute.
