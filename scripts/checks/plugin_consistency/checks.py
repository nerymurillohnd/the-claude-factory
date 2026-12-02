"""Marketplace, manifest and changelog checks (PC-01 to PC-05, PC-12, PC-13)."""

from typing import TYPE_CHECKING

from scripts.checks.plugin_consistency.listing import icon_findings, url_findings
from scripts.checks.plugin_consistency.model import Finding
from scripts.checks.plugin_consistency.readme import catalog_findings, readme_findings
from scripts.release.repo import (
    MARKETPLACE,
    UNRELEASED,
    VERSION_HEADING,
    GitError,
    entries,
    git,
    is_object,
    manifest,
    marketplace,
    remote_tags,
    version,
)

if TYPE_CHECKING:
    from collections.abc import Iterator
    from pathlib import Path

__all__ = ["Finding", "check"]


def _names(root: Path) -> Iterator[Finding]:
    """PC-01: folder, plugin.json name, entry name and entry source agree; no unlisted folder."""
    listed: set[str] = set()
    for entry in entries(root):
        name = str(entry.get("name", ""))
        listed.add(name)
        data = manifest(root, name)
        if data is None:
            yield Finding("PC-01", MARKETPLACE, f"{name}: no plugins/{name}/ with a plugin.json")
            continue
        if data.get("name") != name:
            path = f"plugins/{name}/.claude-plugin/plugin.json"
            yield Finding("PC-01", path, f"name is {data.get('name')!r}, entry says {name!r}")
        if entry.get("source") != f"./plugins/{name}":
            yield Finding("PC-01", MARKETPLACE, f"{name}: source is {entry.get('source')!r}")
    for folder in sorted((root / "plugins").glob("*/.claude-plugin/plugin.json")):
        name = folder.parent.parent.name
        if name not in listed:
            yield Finding("PC-01", f"plugins/{name}", "folder is not listed in marketplace.json")


def _renames(root: Path) -> Iterator[Finding]:
    """PC-02: no renames key is still a listed plugin."""
    raw = marketplace(root).get("renames")
    keys = set(raw) if is_object(raw) else set[str]()
    for entry in entries(root):
        name = str(entry.get("name", ""))
        if name in keys:
            yield Finding("PC-02", MARKETPLACE, f"{name} is still listed but is a renames key")


def _force_remove(root: Path) -> Iterator[Finding]:
    """PC-03: forceRemoveDeletedPlugins is true."""
    if marketplace(root).get("forceRemoveDeletedPlugins") is not True:
        yield Finding("PC-03", MARKETPLACE, "forceRemoveDeletedPlugins is not true")


def _changelog(root: Path, name: str) -> str:
    """Return a plugin's CHANGELOG.md text, or an empty string."""
    path = root / "plugins" / name / "CHANGELOG.md"
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def _tags(root: Path, tags: set[str]) -> Iterator[Finding]:
    """PC-04: every dated changelog version has its tag, except the current one release.yml tags."""
    for entry in entries(root):
        name = str(entry.get("name", ""))
        current = version(manifest(root, name))
        headings = [match[1] for match in VERSION_HEADING.finditer(_changelog(root, name))]
        for found in headings:
            if found != current and f"{name}--v{found}" not in tags:
                path = f"plugins/{name}/CHANGELOG.md"
                yield Finding("PC-04", path, f"[{found}] has no tag {name}--v{found}")


def _unreleased(root: Path, *, main: bool) -> Iterator[Finding]:
    """PC-05: on main, or with main=True (CI on a detached commit), every [Unreleased] is empty."""
    branch = git(root, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if branch != "main" and not main:
        return
    for entry in entries(root):
        name = str(entry.get("name", ""))
        match = UNRELEASED.search(_changelog(root, name))
        if match and match["body"].strip():
            path = f"plugins/{name}/CHANGELOG.md"
            yield Finding("PC-05", path, "[Unreleased] has notes on main")


def _mirror(root: Path) -> Iterator[Finding]:
    """PC-12: an entry's description, the line users see in /plugin, equals its plugin.json's."""
    for entry in entries(root):
        name = str(entry.get("name", ""))
        listed, own = entry.get("description"), (manifest(root, name) or {}).get("description")
        if listed is not None and own is not None and listed != own:
            yield Finding("PC-12", MARKETPLACE, f"{name}: description differs from plugin.json")


# Skill trees two plugins each ship in full, since an installed plugin carries only its own
# files; they must stay equal file for file, except SKILL.md, which names its plugin.
type Twin = tuple[tuple[str, str], tuple[str, str]]
TWINS: tuple[Twin, ...] = (
    (
        ("typescript6-lsp-intelligence", "skills/ts-6-writing-and-navigation"),
        ("typescript7-lsp-intelligence", "skills/ts-7-writing-and-navigation"),
    ),
)


def _tree(root: Path, folder: str) -> dict[str, bytes]:
    """Return the files git sees under folder (tracked, or new and not ignored) but SKILL.md.

    A file git ignores, such as Finder's .DS_Store, is no difference: CI checks out none.
    """
    listed = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", folder)
    if listed.returncode != 0:
        raise GitError(listed.stderr.strip() or f"git ls-files {folder} failed")
    tree: dict[str, bytes] = {}
    for path in filter(None, listed.stdout.split("\0")):
        rel = path.removeprefix(f"{folder}/")
        if rel != "SKILL.md" and (root / path).is_file():
            tree[rel] = (root / path).read_bytes()
    return tree


def twin_findings(root: Path, twins: tuple[Twin, ...] = TWINS) -> Iterator[Finding]:
    """PC-13: each pair of twin skill trees is identical except SKILL.md, and both exist.

    check() passes the pairs with a listed plugin, so a renamed or removed twin is reported.
    """
    for (plugin_a, skill_a), (plugin_b, skill_b) in twins:
        a, b = f"plugins/{plugin_a}/{skill_a}", f"plugins/{plugin_b}/{skill_b}"
        missing = [path for path in (a, b) if not (root / path).is_dir()]
        if missing:
            yield Finding("PC-13", missing[0], "twin skill folder is missing")
            continue
        tree_a, tree_b = _tree(root, a), _tree(root, b)
        for rel in sorted(tree_a.keys() | tree_b.keys()):
            if tree_a.get(rel) != tree_b.get(rel):
                yield Finding("PC-13", f"{a}/{rel}", f"differs from {b}/{rel}")


def check(
    root: Path,
    *,
    offline: bool = False,
    main: bool = False,
) -> list[Finding]:
    """Run every check; offline skips PC-04, which reads the remote's tags."""
    findings = [*_names(root), *_renames(root), *_force_remove(root), *_mirror(root)]
    if not offline:
        findings += _tags(root, remote_tags(root))
    findings += _unreleased(root, main=main)
    findings += readme_findings(root)
    findings += catalog_findings(root)
    findings += icon_findings(root)
    findings += url_findings(root)
    listed = {str(entry.get("name", "")) for entry in entries(root)}
    findings += twin_findings(root, tuple(t for t in TWINS if {t[0][0], t[1][0]} & listed))
    return findings
