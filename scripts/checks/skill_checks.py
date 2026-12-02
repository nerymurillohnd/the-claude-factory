"""Run skills-engineering's shipped skill checker on this repository's skills (lint:skills).

The checker ships in plugins/skills-engineering/scripts/skill-checks.py, so the repository and
its users check skills with the same code. Every finding is printed; only a finding whose
surfaces include claude-code fails the run, since every skill here is a Claude Code skill. A
finding for the open specification or uploads alone, such as argument-hint, is shown, not failed.
"""

import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

from scripts import REPO_ROOT
from scripts.release.repo import is_list, is_object, read_json

CHECKER = REPO_ROOT / "plugins" / "skills-engineering" / "scripts" / "skill-checks.py"
SKILL_GLOBS = ("plugins/*/skills/*/SKILL.md", ".claude/skills/*/SKILL.md")
FAILING_SURFACE = "claude-code"
RUN_TIMEOUT_S = 120

EPILOG = """\
output:
  one finding per line, as "<SKILL.md>:<line>: <check> <rule> [<surfaces>]: <expected>".

exit codes:
  0  no finding applies to Claude Code
  1  at least one finding applies to Claude Code
  2  usage error, a folder without SKILL.md, or a checker that could not run

example:
  npm run lint:skills -- plugins/<plugin>/skills/<skill>
"""


class Args(argparse.Namespace):
    """The parsed command line, typed."""

    def __init__(self) -> None:
        """Start from the defaults; argparse sets every attribute it parses."""
        super().__init__()
        self.paths: list[str] = []


class RunError(Exception):
    """The checker could not run, or a path holds no SKILL.md (exit code 2)."""


def _skill_files(paths: list[str]) -> list[Path]:
    """Return the SKILL.md of each folder or file given, or of every skill in the repository."""
    if not paths:
        return sorted(path for glob in SKILL_GLOBS for path in REPO_ROOT.glob(glob))
    found: list[Path] = []
    for raw in paths:
        path = Path(raw)
        skill = path / "SKILL.md" if path.is_dir() else path
        if skill.name != "SKILL.md" or not skill.is_file():
            msg = f"{raw}: no SKILL.md"
            raise RunError(msg)
        found.append(skill)
    return found


def _findings(skill: Path) -> list[str]:
    """Run the checker on one SKILL.md and return its findings that fail the run, printing all."""
    failing: list[str] = []
    with tempfile.TemporaryDirectory() as out:
        try:
            done = subprocess.run(
                [sys.executable, str(CHECKER), "run", str(skill), "--out", out],
                capture_output=True,
                text=True,
                check=False,
                timeout=RUN_TIMEOUT_S,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            msg = f"{skill}: the checker could not run: {error}"
            raise RunError(msg) from error
        if done.returncode != 0:
            msg = f"{skill}: the checker exited {done.returncode}: {done.stderr.strip()}"
            raise RunError(msg)
        for result in sorted(Path(out).glob("*/*.json")):
            if result.name == "summary.json":
                continue
            data = read_json(result.read_text(encoding="utf-8"))
            check = data.get("check", result.stem)
            found = data.get("findings")
            for item in found if is_list(found) else []:
                if not is_object(item):
                    continue
                raw_surfaces = item.get("surfaces")
                surfaces = [str(s) for s in raw_surfaces] if is_list(raw_surfaces) else []
                line = (
                    f"{skill}:{item.get('line')}: {check} {item.get('rule')} "
                    f"[{', '.join(surfaces)}]: {item.get('expected')}"
                )
                _ = sys.stdout.write(f"{line}\n")
                if FAILING_SURFACE in surfaces:
                    failing.append(line)
    return failing


def main(argv: list[str] | None = None) -> int:
    """Parse the arguments, check each skill and report."""
    parser = argparse.ArgumentParser(
        prog="lint:skills",
        description=__doc__.splitlines()[0] if __doc__ else None,
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    _ = parser.add_argument("paths", nargs="*", help="skill folders or SKILL.md files")
    args = parser.parse_args(argv, namespace=Args())
    try:
        failing = [line for skill in _skill_files(args.paths) for line in _findings(skill)]
    except RunError as error:
        _ = sys.stderr.write(f"error: {error}\n")
        return 2
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(main())
