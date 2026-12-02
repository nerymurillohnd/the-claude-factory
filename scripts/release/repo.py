"""Read the marketplace, plugin manifests, tags and changelogs from a repository checkout."""

import json
import re
import shutil
import subprocess
from typing import TYPE_CHECKING, TypeGuard

if TYPE_CHECKING:
    from collections.abc import Callable
    from pathlib import Path

MARKETPLACE = ".claude-plugin/marketplace.json"
GIT_TIMEOUT_S = 120
"""Seconds one git command may take; ls-remote reaches the network, and a stalled connection
must end the run with an error instead of hanging it."""
_HEADING = re.compile(r"^## \[(?P<version>[^\]]+)\]")
_LINK_REF = re.compile(r"^\[[^\]]+\]: ")
UNRELEASED = re.compile(
    r"^## \[Unreleased\][^\n]*\n(?P<body>.*?)(?=^## |^\[[^\]]+\]: |\Z)", re.MULTILINE | re.DOTALL
)
VERSION_HEADING = re.compile(r"^## \[([0-9]+\.[0-9]+\.[0-9]+)\]", re.MULTILINE)


class GitError(RuntimeError):
    """A git command failed for a reason other than a missing object."""


def git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """Run git in root without raising, and return the completed process."""
    exe = shutil.which("git")
    if exe is None:
        msg = "git is not installed"
        raise GitError(msg)
    try:
        return subprocess.run(
            [exe, *args],
            cwd=root,
            check=False,
            capture_output=True,
            text=True,
            timeout=GIT_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired as error:
        msg = f"git {' '.join(args)} did not finish within {GIT_TIMEOUT_S} seconds"
        raise GitError(msg) from error


# Decodes JSON as plain objects; is_object() and is_list() narrow what it returns.
_decode: Callable[[str], object] = json.JSONDecoder().decode


def is_object(found: object) -> TypeGuard[dict[str, object]]:
    """Report whether a decoded JSON value is an object."""
    return isinstance(found, dict)


def is_list(found: object) -> TypeGuard[list[object]]:
    """Report whether a decoded JSON value is an array."""
    return isinstance(found, list)


def read_json(text: str) -> dict[str, object]:
    """Parse a JSON object, or raise TypeError when the text holds anything else."""
    data = _decode(text)
    if not is_object(data):
        msg = "expected a JSON object"
        raise TypeError(msg)
    return data


def marketplace(root: Path) -> dict[str, object]:
    """Return the parsed marketplace.json of the work tree."""
    return read_json((root / MARKETPLACE).read_text(encoding="utf-8"))


def marketplace_name(root: Path) -> str:
    """Return the marketplace's name, the `@<name>` users install its plugins with."""
    name = marketplace(root).get("name")
    if not isinstance(name, str) or not name:
        msg = f"{MARKETPLACE} has no name"
        raise TypeError(msg)
    return name


def entries(root: Path) -> list[dict[str, object]]:
    """Return the marketplace's plugin entries, in order."""
    raw = marketplace(root).get("plugins", [])
    items = raw if is_list(raw) else []
    return [e for e in items if is_object(e)]


def plugin_names(root: Path) -> list[str]:
    """Return the names of the marketplace's plugins, in order."""
    return [str(e.get("name", "")) for e in entries(root)]


def manifest_path(plugin: str) -> str:
    """Return the repository path of a plugin's plugin.json."""
    return f"plugins/{plugin}/.claude-plugin/plugin.json"


def manifest(root: Path, plugin: str, ref: str | None = None) -> dict[str, object] | None:
    """Return a plugin's plugin.json from the work tree, or at ref; None when it is absent."""
    if ref is None:
        path = root / manifest_path(plugin)
        return read_json(path.read_text(encoding="utf-8")) if path.is_file() else None
    shown = git(root, "show", f"{ref}:{manifest_path(plugin)}")
    return read_json(shown.stdout) if shown.returncode == 0 else None


def version(data: dict[str, object] | None) -> str | None:
    """Return the manifest's version as a string, or None."""
    value = data.get("version") if data else None
    return value if isinstance(value, str) else None


def remote_tags(root: Path, remote: str = "origin") -> set[str]:
    """Return the tag names on the remote, without the peeled `^{}` entries."""
    listed = git(root, "ls-remote", "--tags", remote)
    if listed.returncode != 0:
        raise GitError(listed.stderr.strip() or f"git ls-remote {remote} failed")
    tags: set[str] = set()
    for line in listed.stdout.splitlines():
        ref = line.partition("\t")[2]
        if ref.startswith("refs/tags/") and not ref.endswith("^{}"):
            tags.add(ref.removeprefix("refs/tags/"))
    return tags


def changelog_section(text: str, wanted: str) -> str | None:
    """Return the body of the `## [wanted]` section, stripped, or None when it is absent."""
    body: list[str] | None = None
    for line in text.splitlines():
        heading = _HEADING.match(line)
        if body is None:
            if heading and heading["version"] == wanted:
                body = []
            continue
        if heading or _LINK_REF.match(line):
            break
        body.append(line)
    return None if body is None else "\n".join(body).strip()
