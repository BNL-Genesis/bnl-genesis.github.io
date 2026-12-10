"""Shared helpers for the Zensical macro modules.

Used by ``projects.py`` and ``events.py``, which live alongside this
one in ``macros/`` and import it directly; there is nothing here that
is specific to any particular organization or portfolio content.
"""

from __future__ import annotations

import logging
import os
import re

log = logging.getLogger("zensical.macros")

_FRONTMATTER_RE = re.compile(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", re.DOTALL)


def _strip_inline_comment(raw: str) -> str:
    """Strip an unquoted ``# ...`` comment from a YAML scalar value."""
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(raw):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or raw[idx - 1].isspace():
                return raw[:idx].rstrip()
    return raw


def _unquote(val: str) -> str:
    """Remove one matching pair of outer single or double quotes."""
    if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
        return val[1:-1]
    return val


def parse_frontmatter(content: str) -> dict:
    """Parse YAML-like front matter from a Markdown file.

    Handles simple key-value pairs only; skips ``#`` comment lines and
    strips unquoted inline ``#`` comments. Values may be quoted.

    Args:
        content: Full text content of a Markdown file.

    Returns:
        A dictionary of front matter key-value pairs, or an empty
        dict when no front matter block is present.
    """
    match = _FRONTMATTER_RE.match(content)
    if not match:
        return {}

    meta = {}
    for line in match.group(1).splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        clean_val = _unquote(_strip_inline_comment(val.strip()))
        meta[key.strip()] = clean_val

    return meta


def slug(value: str) -> str:
    """Convert a metadata value into a CSS modifier suffix.

    Args:
        value: Metadata value, e.g. ``On Hold``.

    Returns:
        A lowercase, hyphenated slug, e.g. ``on-hold``.
    """
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def collect_pages(docs_dir: str, subdir: str) -> list[dict]:
    """Collect front matter of every Markdown page in a docs subdirectory.

    Skips ``index.md`` and files prefixed with an underscore (templates,
    drafts).

    Args:
        docs_dir: Absolute path to the ``docs`` directory.
        subdir: Subdirectory of *docs_dir* to scan, e.g. ``portfolio``.

    Returns:
        A list of metadata dicts, each carrying an extra ``filename`` key.
    """
    pages_dir = os.path.join(docs_dir, subdir)
    if not os.path.isdir(pages_dir):
        log.warning("No %s directory at %s", subdir, pages_dir)
        return []

    pages = []
    for filename in sorted(os.listdir(pages_dir)):
        if not filename.endswith(".md"):
            continue
        if filename.startswith("_") or filename == "index.md":
            continue

        filepath = os.path.join(pages_dir, filename)
        try:
            with open(filepath, encoding="utf-8") as fh:
                content = fh.read()
        except OSError as exc:
            log.warning("Could not read %s: %s", filepath, exc)
            continue

        meta = parse_frontmatter(content)
        if not meta:
            log.warning("No front matter in %s, skipping", filepath)
            continue

        meta["filename"] = filename
        pages.append(meta)

    return pages


def resolve_docs_dir(conf: dict, here: str) -> str:
    """Resolve the absolute path of the ``docs`` directory.

    Falls back to ``docs/`` next to the repository root (the parent of
    the ``macros/`` directory containing *here*, a caller's ``__file__``)
    when the project configuration does not carry the paths.

    Args:
        conf: Zensical project configuration.
        here: ``__file__`` of the calling module.

    Returns:
        Absolute path to the ``docs`` directory.
    """
    docs_dir = conf.get("docs_dir")
    if docs_dir:
        if os.path.isabs(docs_dir):
            return docs_dir
        return os.path.join(conf.get("root_dir", "."), docs_dir)
    macros_dir = os.path.dirname(os.path.abspath(here))
    return os.path.join(os.path.dirname(macros_dir), "docs")
