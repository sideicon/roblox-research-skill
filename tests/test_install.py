"""Exercise the installer as a user would, with all destinations in a sandbox."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
NAME = "roblox-research"


def tree(folder, *, timestamps=False):
    """Compare file bytes and directory names, including unexpected extra folders."""
    result = {}
    for path in folder.rglob("*"):
        content = path.read_bytes() if path.is_file() else None
        if timestamps:
            content = (content, path.stat().st_mtime_ns)
        result[path.relative_to(folder).as_posix()] = content
    return result


class InstallerTests(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.tmp = Path(sandbox.name).resolve()
        self.home = self.tmp / "test home"
        self.codex = self.tmp / "custom Codex"
        self.project = self.tmp / "My game"
        for folder in (self.home, self.codex, self.project):
            folder.mkdir()
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                        CODEX_HOME=str(self.codex))
        self.user_target = self.home / ".agents" / "skills" / NAME
        self.legacy = self.codex / "skills" / NAME
        self.local = self.project / ".agents" / "skills" / NAME

        # Model an extracted repository. A stray file must never be installed.
        package = self.tmp / "unpacked project"
        source = package / "skills" / NAME
        shutil.copytree(ROOT / "skills" / NAME, source, ignore=shutil.ignore_patterns(
            "__pycache__", "*.pyc", "*.pyo", ".DS_Store", "Thumbs.db"))
        self.script = package / "install.py"
        shutil.copyfile(ROOT / "install.py", self.script)
        self.expected = tree(source)
        (source / "private draft.txt").write_bytes(b"local")

    def cli(self, *args, success=True):
        cmd = [sys.executable, "-I", "-B", "-X", "utf8", str(self.script), *map(str, args)]
        result = subprocess.run(cmd, cwd=self.tmp, env=self.env, capture_output=True,
                                encoding="utf-8", timeout=20)
        self.assertEqual(result.returncode, 0 if success else 1, result.stdout + result.stderr)
        return result

    def assert_unchanged(self, *args, success=True):
        before = tree(self.tmp, timestamps=True)
        self.cli(*args, success=success)
        self.assertEqual(tree(self.tmp, timestamps=True), before)

    def test_clean_install_and_idempotence(self):
        for args, target in [((), self.user_target), (("--project", self.project), self.local)]:
            with self.subTest(target=target):
                self.assert_unchanged(*args, "--check", success=False)
                self.cli(*args)
                self.assertEqual(tree(target), self.expected)
                self.assertEqual(list(target.parent.iterdir()), [target])
                self.assertFalse((target / NAME).exists())
                self.assertFalse(self.legacy.exists())
                self.assert_unchanged(*args, "--check")
                self.assert_unchanged(*args)
                self.assert_unchanged(*args, "--update")

    def test_project_install_stays_in_project(self):
        self.cli("--project", self.project)
        self.assertEqual(tree(self.local), self.expected)
        self.assertEqual(tree(self.home), {})
        self.assertEqual(tree(self.codex), {})
        self.assert_unchanged("--project", self.tmp / "missing", success=False)

    def test_update_backs_up_edits_and_extra_files(self):
        self.cli()
        (self.user_target / "references" / "fun.md").write_bytes(b"local edit")
        (self.user_target / "notes.md").write_bytes(b"personal notes")
        original = tree(self.user_target)
        self.assert_unchanged("--check", success=False)
        self.assert_unchanged(success=False)
        self.cli("--update")
        self.assertEqual(tree(self.user_target), self.expected)
        self.assertEqual(list(self.user_target.parent.iterdir()), [self.user_target])
        backup, = (self.home / ".agents" / "skill-backups").iterdir()
        self.assertEqual(tree(backup), original)
        self.assert_unchanged("--check")

    def test_unrecognized_target_is_preserved(self):
        self.local.mkdir(parents=True)
        (self.local / "SKILL.md").write_bytes(b"---\nname: unrelated-skill\n---\n")
        self.assert_unchanged("--project", self.project, success=False)
        self.assert_unchanged("--project", self.project, "--update", success=False)

    def test_legacy_install_updates_in_place(self):
        self.legacy.mkdir(parents=True)
        (self.legacy / "SKILL.md").write_bytes(b"---\nname: roblox-research\n---\nold\n")
        previous = tree(self.legacy)
        self.assert_unchanged("--check", success=False)
        self.assert_unchanged(success=False)
        self.cli("--update")
        self.assertEqual(tree(self.legacy), self.expected)
        self.assertEqual(tree(self.home), {})
        backup, = (self.codex / "skill-backups").iterdir()
        self.assertEqual(tree(backup), previous)
        self.assert_unchanged("--check")
        self.assert_unchanged()

    def test_ambiguous_personal_install_preserves_both(self):
        self.cli()
        shutil.copytree(self.user_target, self.legacy)
        (self.legacy / "SKILL.md").write_bytes(b"older version")
        self.assert_unchanged("--check", success=False)
        self.assert_unchanged("--update", success=False)


if __name__ == "__main__":
    unittest.main()
