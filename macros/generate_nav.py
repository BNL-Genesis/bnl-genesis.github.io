"""Regenerate the dynamic dropdown entries in zensical.toml's ``nav``.

Zensical has no build hook to populate ``nav`` from front matter at
render time, so this script does it ahead of time instead. Run it
(from anywhere) whenever a portfolio or news page is added, removed,
renamed, or its ``nav_title``/``title`` changes:

    python macros/generate_nav.py

The GitHub Actions deploy workflow runs it automatically before
``zensical build``, so a forgotten run locally just means the dropdown
is stale until the next push, not a broken build.

Only the entries inside the portfolio and news nav sections are
rewritten; the ``Overview`` entry and everything else in
``zensical.toml`` is left untouched.

The portfolio dropdown only lists projects with ``state: Active`` in
their front matter; other projects still get a page and are reachable
via the portfolio gallery instead of the nav.

Portfolio dir, news dir, and nav label names are read from
``[project.extra.portfolio_framework]`` in ``zensical.toml`` so they
match whatever ``sci-portfolio init`` configured.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Bootstrap sys.path so sibling macro modules can be imported directly
# ---------------------------------------------------------------------------
MACROS_DIR = Path(__file__).resolve().parent
if str(MACROS_DIR) not in sys.path:
    sys.path.insert(0, str(MACROS_DIR))

ROOT = MACROS_DIR.parent
TOML_PATH = ROOT / "zensical.toml"
DOCS_DIR = str(ROOT / "docs")

# ---------------------------------------------------------------------------
# Read framework metadata from zensical.toml
# ---------------------------------------------------------------------------
try:
    if sys.version_info >= (3, 11):
        import tomllib
    else:
        import tomli as tomllib  # type: ignore[no-redef]

    with open(TOML_PATH, "rb") as _fh:
        _conf = tomllib.load(_fh)
    _pf = (
        _conf.get("project", {}).get("extra", {}).get("portfolio_framework", {})
    )
except Exception as exc:  # noqa: BLE001
    print(f"warning: failed to parse {TOML_PATH}: {exc}", file=sys.stderr)
    _pf = {}

_PORTFOLIO_DIR: str = _pf.get("portfolio_dir", "portfolio")
_PORTFOLIO_LABEL: str = _pf.get("portfolio_label", "Portfolio")
_NEWS_DIR: str = _pf.get("news_dir", "news")
_NEWS_LABEL: str = _pf.get("news_label", "News & Events")

from events import collect_events
from projects import collect_projects


def _quote_label(label: str) -> str:
    """Quote nav label if it contains spaces or ampersands."""
    return f'"{label}"' if (" " in label or "&" in label) else label


# Build the regex patterns dynamically from the configured labels so they
# match whatever nav labels the user chose.
_portfolio_q = _quote_label(_PORTFOLIO_LABEL)
_news_q = _quote_label(_NEWS_LABEL)

_PORTFOLIO_BLOCK_RE = re.compile(
    rf"(\{{ {re.escape(_portfolio_q)} = \[\n).*?(\n  \] \}},)", re.DOTALL
)
_NEWS_BLOCK_RE = re.compile(
    rf"(\{{ {re.escape(_news_q)} = \[\n).*?(\n  \] \}},)", re.DOTALL
)


def _nav_label(meta: dict) -> str:
    label = str(meta.get("nav_title") or meta.get("title") or meta["filename"])
    return (
        label.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\r", "\\r")
        .replace("\t", "\\t")
    )


def _render_block(overview_url: str, subdir: str, pages: list[dict]) -> str:
    lines = [f'    {{ Overview = "{overview_url}" }},']
    lines += [
        f'    {{ "{_nav_label(meta)}" = "{subdir}/{meta["filename"]}" }},'
        for meta in pages
    ]
    return "\n".join(lines)


def main() -> None:
    """Regenerate the portfolio/news nav blocks in zensical.toml."""
    toml_text = TOML_PATH.read_text(encoding="utf-8")

    projects = collect_projects(DOCS_DIR, _PORTFOLIO_DIR)
    active_projects = [
        meta
        for meta in projects
        if str(meta.get("state", "")).strip().lower() == "active"
    ]
    projects_by_label = sorted(
        active_projects, key=lambda meta: _nav_label(meta).lower()
    )
    events = collect_events(DOCS_DIR, _NEWS_DIR)  # already most-recent-first

    portfolio_block = _render_block(
        f"{_PORTFOLIO_DIR}/index.md", _PORTFOLIO_DIR, projects_by_label
    )
    news_block = _render_block(f"{_NEWS_DIR}/index.md", _NEWS_DIR, events)

    toml_text, n_portfolio = _PORTFOLIO_BLOCK_RE.subn(
        lambda m: m.group(1) + portfolio_block + m.group(2), toml_text, count=1
    )
    toml_text, n_news = _NEWS_BLOCK_RE.subn(
        lambda m: m.group(1) + news_block + m.group(2), toml_text, count=1
    )
    if not (n_portfolio and n_news):
        raise SystemExit(
            f"Could not locate the {_PORTFOLIO_LABEL!r} and/or "
            f"{_NEWS_LABEL!r} nav blocks in zensical.toml — "
            "has the nav structure changed?"
        )

    TOML_PATH.write_text(toml_text, encoding="utf-8")
    print(
        f"nav regenerated: {len(projects_by_label)} portfolio entries "
        f"(of {len(projects)} total), {len(events)} news entries."
    )


if __name__ == "__main__":
    main()
