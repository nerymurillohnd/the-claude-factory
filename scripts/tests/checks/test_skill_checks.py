"""Tests for lint:skills, which runs skills-engineering's shipped checker on this repo's skills."""

import contextlib
import io
from pathlib import Path
import tempfile
import unittest

from scripts.checks.skill_checks import main

CLEAN = "---\nname: demo\ndescription: Writes demo files. Use when the user asks for a demo.\n---\n"
UPLOAD_ONLY = (
    "---\nname: demo\ndescription: Writes demo files. Use when the user asks for a demo.\n"
    "argument-hint: '[path]'\n---\n"
)
BROKEN = "---\nname: de<mo\ndescription: Writes demo files. Use when asked.\n---\n"


def _skill(root: Path, text: str) -> Path:
    """Write a skill folder holding text as its SKILL.md and return the folder."""
    folder = root / "demo"
    folder.mkdir()
    _ = (folder / "SKILL.md").write_text(text, encoding="utf-8")
    return folder


def _main(args: list[str]) -> tuple[int, str]:
    """Run the CLI and return (exit code, stdout)."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = main(args)
    return code, out.getvalue()


class SkillChecksTest(unittest.TestCase):
    """Only findings that apply in Claude Code fail the run."""

    def test_clean_skill_passes(self) -> None:
        """A skill with no finding exits 0."""
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(_main([str(_skill(Path(tmp), CLEAN))])[0], 0)

    def test_upload_only_finding_passes(self) -> None:
        """A key only uploads reject, such as argument-hint, does not fail a Claude Code skill."""
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(_main([str(_skill(Path(tmp), UPLOAD_ONLY))])[0], 0)

    def test_claude_code_finding_fails(self) -> None:
        """A name character Claude Code refuses fails the run, printed with its file and line."""
        with tempfile.TemporaryDirectory() as tmp:
            folder = _skill(Path(tmp), BROKEN)
            code, out = _main([str(folder)])
        self.assertEqual(code, 1)
        self.assertIn(f"{folder / 'SKILL.md'}:2: frontmatter.name", out)

    def test_folder_without_skill_is_a_usage_error(self) -> None:
        """A folder with no SKILL.md exits 2."""
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(_main([tmp])[0], 2)


if __name__ == "__main__":
    _ = unittest.main()
