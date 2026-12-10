"""Event card generation from news/event front matter.

Registered on the macros environment by ``macros/main.py``:

- ``{{ event_cards() }}``: the News & Events list, built by scanning
  ``docs/<news_dir>/*.md`` and ordering posts by date, most recent first.
- ``{{ event_meta() }}``: the category badge/date header of a single
  news page, built from that page's own front matter.

``macros/generate_nav.py`` reuses ``collect_events`` to regenerate the
News & Events dropdown entries in ``zensical.toml``'s ``nav``.
"""

from __future__ import annotations

import html
import logging
from datetime import datetime

import jinja2
from macro_utils import collect_pages, resolve_docs_dir, slug

log = logging.getLogger("zensical.macros.events")

# Default directory holding the news/event pages, relative to the
# docs directory. Overridden by
# [project.extra.portfolio_framework].news_dir in zensical.toml.
_DEFAULT_NEWS_DIR = "news"


def _get_news_dir(conf: dict) -> str:
    """Read the news directory from the site config, with a fallback.

    Args:
        conf: Zensical project configuration dict.

    Returns:
        Directory name relative to ``docs/``.
    """
    return (
        conf.get("extra", {})
        .get("portfolio_framework", {})
        .get("news_dir", _DEFAULT_NEWS_DIR)
    )


def _category_badge(category: str) -> str:
    """Render a category badge span.

    E.g. ``Workshop`` -> ``badge--workshop``.
    """
    return f'<span class="badge badge--{slug(category)}">{html.escape(category)}</span>'


def _parse_date(value: object) -> datetime | None:
    """Parse an ISO date or datetime string, returning ``None`` on failure."""
    if not isinstance(value, str):
        value = str(value) if value is not None else ""
    text = value.strip()
    if not text:
        return None
    for fmt in ("%Y-%m-%d",):
        try:
            return datetime.strptime(text, fmt)  # noqa: DTZ007
        except ValueError:
            pass
    try:
        parsed = datetime.fromisoformat(text)
        return parsed.replace(tzinfo=None) if parsed.tzinfo else parsed
    except ValueError:
        return None


def _format_date(value: object) -> str:
    """Format an ISO date (``2026-07-10``) for display (``July 10, 2026``).

    Returns *value* unchanged if it isn't a valid ISO date.
    """
    parsed = _parse_date(value)
    if parsed is not None:
        return parsed.strftime("%B %d, %Y")
    return str(value)


def _build_card(meta: dict, filename: str, base: str = "") -> str:
    """Build a single event card.

    Args:
        meta: Front matter metadata of the event page.
        filename: Basename of the event Markdown file.
        base: Path prefix to the news directory, relative to the page
            the card is rendered on (e.g. ``''`` from the events index
            itself, ``'news/'`` from the site homepage).

    Returns:
        A Markdown block wrapped in the ``event-card`` container.
    """
    title = str(meta.get("title", filename))
    title_escaped = title.replace("[", "\\[").replace("]", "\\]")
    summary = str(meta.get("summary", ""))
    date = meta.get("date", "")
    category = str(meta.get("category", ""))

    lines = [
        '<div class="event-card" markdown>',
        "",
        f'<p class="card-title" markdown>[{title_escaped}]({base}{filename})</p>',
        "",
    ]

    if date:
        lines += [f"### {_format_date(date)} {{: .event-date }}", ""]

    if category:
        lines += [_category_badge(category), ""]

    if summary:
        lines += [summary, ""]

    lines.append("</div>")
    return "\n".join(lines)


def collect_events(
    docs_dir: str, news_dir: str = _DEFAULT_NEWS_DIR
) -> list[dict]:
    """Collect front matter of every event page.

    Scans the news subdirectory of *docs_dir* for Markdown files,
    skipping the index and files prefixed with an underscore (templates,
    drafts).

    Args:
        docs_dir: Absolute path to the ``docs`` directory.
        news_dir: Subdirectory name, relative to *docs_dir*.

    Returns:
        A list of metadata dicts, each carrying an extra ``filename``
        key, sorted by date, most recent first.
    """
    pages = collect_pages(docs_dir, news_dir)
    return sorted(
        pages,
        key=lambda meta: (
            _parse_date(meta.get("date")) or datetime.min,
            str(meta.get("date", "")),
        ),
        reverse=True,
    )


def define_env(env) -> None:
    """Register the event macros with the macros environment.

    Args:
        env: Macros environment provided by the macros extension.
    """
    docs_dir = resolve_docs_dir(env.conf, __file__)
    news_dir = _get_news_dir(env.conf)

    @env.macro
    def has_news() -> bool:
        """Whether the news directory exists and contains at least one event.

        Drives the homepage's "Recent News & Events" teaser: the
        section is omitted when the directory does not exist or has zero
        news pages.
        """
        return bool(collect_events(docs_dir, news_dir))

    @env.macro
    def event_cards(limit: int | None = None, from_home: bool = False) -> str:
        """Render the News & Events list, most recent first.

        Args:
            limit: If given, render only the *limit* most recent events
                (e.g. for a homepage teaser).
            from_home: Whether this is rendered from the site homepage
                rather than the news index itself, so links need the
                news directory prefixed onto them, and a button to the
                full news index is appended.
        """
        base = f"{news_dir}/" if from_home else ""
        events = collect_events(docs_dir, news_dir)
        if not events or (limit is not None and limit <= 0):
            return "*No news or events are currently listed.*"
        if limit is not None:
            events = events[:limit]

        cards = "\n\n".join(
            _build_card(meta, meta["filename"], base) for meta in events
        )
        if from_home:
            cards += (
                "\n\n[All News & Events :material-arrow-right:]"
                f"({news_dir}/index.md){{ .md-button }}"
            )
        return cards

    @jinja2.pass_context
    def event_meta(ctx) -> str:
        """Render the category badge/date header of the current event page."""
        parts = []

        category = ctx.get("category")
        if category:
            parts.append(_category_badge(str(category)))

        date = ctx.get("date")
        if date:
            date_line = f"**{_format_date(str(date))}**"
            location = ctx.get("location")
            if location:
                date_line += f" · {html.escape(str(location))}"
            parts.append(f'<span class="event-date">{date_line}</span>')

        return "\n".join(parts)

    env.macro(event_meta, "event_meta")
