#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///
"""Each rule of check.py against a small skill that breaks it."""

import tempfile
import unittest
from pathlib import Path

import check


class Check(unittest.TestCase):
    def skill(self, body="", front="name: demo\ndescription: Use when testing.", script=None, public=False):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = Path(tmp.name, "real", "demo")
        (folder / "scripts").mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"---\n{front}\n---\n{body}\n")
        if script is not None:
            (folder / "scripts/run.py").write_text(script)
            (folder / "scripts/run.py").chmod(0o755)
        if public:
            link = Path(tmp.name, "demo")
            link.symlink_to(folder)
            folder = link
        return check.check(folder)

    def test_good(self):
        template = Path(__file__).parent.parent / "assets/script.py"
        self.assertEqual(self.skill("Run `uv run --script scripts/run.py`.", script=template.read_text()), ([], []))

    def test_errors(self):
        for text, kwargs in {
            "folder name": {"front": "name: other\ndescription: x"},
            "description is 0": {"front": "name: demo"},
            "em dash": {"body": "a \u2014 b"},
            "use `uv run": {"body": "Run `python3 scripts/run.py`."},
            "missing references/gone.md": {"body": "[x](references/gone.md)"},
            "uv script header": {"script": "#!/usr/bin/env python3\nprint()\n"},
            "home folder path": {"body": "see /Users/somebody/x", "public": True},
        }.items():
            errors, _ = self.skill(**kwargs)
            self.assertEqual(len(errors), 1, (text, errors))
            self.assertIn(text, errors[0])

    def test_private_paths_modules_and_warnings(self):
        self.assertEqual(self.skill("see /Users/somebody/x", script="def helper(): pass\n"), ([], []))
        self.assertEqual(len(self.skill("It hangs (observed 2026-01-02).\n" * 501)[1]), 2)


if __name__ == "__main__":
    unittest.main()
