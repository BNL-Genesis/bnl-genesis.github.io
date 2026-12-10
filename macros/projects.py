"""Project card generation from project front matter.

Registered on the macros environment by ``macros/main.py``:

- ``{{ project_cards() }}``: the portfolio gallery, built by scanning
  ``docs/<portfolio_dir>/*.md`` and grouping projects by state.
- ``{{ project_meta() }}``: the metadata panel of a single project
  page, built from that page's own front matter.
- ``{{ portfolio_stats() }}``: the "Portfolio at a Glance" stat cards
  on the homepage, tallied from the same front matter.

``macros/generate_nav.py`` reuses ``collect_projects`` to regenerate the
Portfolio dropdown entries in ``zensical.toml``'s ``nav``.
"""

from __future__ import annotations

import html
import logging

import jinja2
from macro_utils import collect_pages, resolve_docs_dir, slug

log = logging.getLogger("zensical.macros.projects")

# Default directory holding the project pages, relative to the docs
# directory. Overridden by
# [project.extra.portfolio_framework].portfolio_dir in zensical.toml.
_DEFAULT_PORTFOLIO_DIR = "portfolio"

# State values, in the order their sections appear in the gallery
_STATE_ORDER = ("Active", "Completed", "Planned", "On Hold", "Canceled")

# Section heading rendered above each state group
_STATE_HEADINGS = {
    "Active": "Active Projects",
    "Completed": "Completed Projects",
    "Planned": "Planned Projects",
    "On Hold": "Projects On Hold",
    "Canceled": "Canceled Projects",
}


def _get_portfolio_dir(conf: dict) -> str:
    """Read the portfolio directory from the site config, with a fallback.

    Args:
        conf: Zensical project configuration dict.

    Returns:
        Directory name relative to ``docs/``.
    """
    return (
        conf.get("extra", {})
        .get("portfolio_framework", {})
        .get("portfolio_dir", _DEFAULT_PORTFOLIO_DIR)
    )


def _get_role_badge_prefix(conf: dict) -> str:
    """Read the role badge prefix from the site config.

    Args:
        conf: Zensical project configuration dict.

    Returns:
        Badge prefix string, e.g. ``"BNL"`` → "BNL Lead" / "BNL Partner".
        Empty string means the role value is shown alone.
    """
    return (
        conf.get("extra", {})
        .get("portfolio_framework", {})
        .get("role_badge_prefix", "")
    )


def _badge(value: str, kind: str, label: str | None = None) -> str:
    """Render a badge span.

    Args:
        value: Metadata value used to derive the modifier class.
        kind: Badge family, ``role``, ``stage``, ``state`` or ``domain``.
        label: Text to display; defaults to *value*.

    Returns:
        A ``<span>`` element carrying the badge classes.
    """
    modifier = slug(value) if kind in ("role", "stage", "state") else kind
    classes = (
        f"badge badge--stage badge--{modifier}"
        if kind == "stage" and modifier != "stage"
        else f"badge badge--{modifier}"
    )
    text = html.escape(label or value)
    return f'<span class="{classes}">{text}</span>'


def _split_list(value: str) -> list[str]:
    """Split a comma-separated metadata value into its items."""
    return [item.strip() for item in value.split(",") if item.strip()]


def _meta_badges(get, role_prefix: str = "") -> list[str]:
    """Build the role/stage/state/domain badges shared by cards and pages.

    Args:
        get: A ``.get(key)`` accessor over a project's metadata, e.g. a
            front matter dict or a macros render context.
        role_prefix: Prefix string for role badges, e.g. ``"BNL"``
            renders as "BNL Lead" / "BNL Partner". Pass ``""`` to show
            just the role value.

    Returns:
        Badge ``<span>`` elements, one per role, stage, state and domain
        item present in the metadata.
    """
    badges = []

    role = get("role")
    if role:
        label = f"{role_prefix} {role}".strip() if role_prefix else str(role)
        badges.append(_badge(str(role), "role", label))

    stage = get("stage")
    if stage:
        badges.append(_badge(str(stage), "stage"))

    state = get("state")
    if state:
        badges.append(_badge(str(state), "state"))

    domain = get("domain")
    if domain:
        badges += [_badge(item, "domain") for item in _split_list(str(domain))]

    return badges


def _build_card(meta: dict, filename: str, role_prefix: str = "") -> str:
    """Build a single project card.

    Args:
        meta: Front matter metadata of the project page.
        filename: Basename of the project Markdown file, used as the
            link target relative to the portfolio index.
        role_prefix: Badge prefix string from site config.

    Returns:
        A Markdown block wrapped in the ``project-card`` container.
    """
    title = str(meta.get("title", filename))
    title_escaped = title.replace("[", "\\[").replace("]", "\\]")
    summary = str(meta.get("summary", ""))

    lines = [
        '<div class="project-card" markdown>',
        "",
        f'<p class="card-title" markdown>[{title_escaped}]({filename})</p>',
        "",
    ]

    badges = _meta_badges(meta.get, role_prefix)
    if badges:
        lines += ["\n".join(badges), ""]

    if summary:
        lines += [summary, ""]

    lines.append("</div>")
    return "\n".join(lines)


def _stat_card(number: int, label: str) -> str:
    """Render a single stat card for the portfolio-at-a-glance summary."""
    return (
        '<div class="stat-card" markdown>\n'
        f'<span class="stat-number">{number}</span>\n'
        f'<span class="stat-label">{html.escape(label)}</span>\n'
        "</div>"
    )


def collect_projects(
    docs_dir: str, portfolio_dir: str = _DEFAULT_PORTFOLIO_DIR
) -> list[dict]:
    """Collect front matter of every project page.

    Scans the portfolio subdirectory of *docs_dir* for Markdown files,
    skipping the index and files prefixed with an underscore
    (templates, drafts).

    Args:
        docs_dir: Absolute path to the ``docs`` directory.
        portfolio_dir: Subdirectory name, relative to *docs_dir*.

    Returns:
        A list of metadata dicts, each carrying an extra ``filename``
        key, sorted by title.
    """
    pages = collect_pages(docs_dir, portfolio_dir)
    return sorted(pages, key=lambda meta: str(meta.get("title", "")).lower())


def define_env(env) -> None:
    """Register the portfolio macros with the macros environment.

    Args:
        env: Macros environment provided by the macros extension.
    """
    docs_dir = resolve_docs_dir(env.conf, __file__)
    portfolio_dir = _get_portfolio_dir(env.conf)
    role_prefix = _get_role_badge_prefix(env.conf)

    @env.macro
    def project_cards() -> str:
        """Render the portfolio gallery, grouped by project state."""
        projects = collect_projects(docs_dir, portfolio_dir)
        if not projects:
            return "*No projects are currently listed.*"

        known = {state.lower(): state for state in _STATE_ORDER}
        groups: dict[str, list[dict]] = {}
        for meta in projects:
            state = meta.get("state", "").strip()
            groups.setdefault(known.get(state.lower(), state), []).append(meta)

        order = [s for s in _STATE_ORDER if s in groups]
        order += sorted(state for state in groups if state not in order)

        blocks = []
        for state in order:
            default_heading = f"{state} Projects" if state else "Other Projects"
            heading = _STATE_HEADINGS.get(state, default_heading)
            cards = "\n\n".join(
                _build_card(meta, meta["filename"], role_prefix)
                for meta in groups[state]
            )
            blocks.append(
                f"## {heading}\n\n"
                '<div class="project-grid" markdown>\n\n'
                f"{cards}\n\n"
                "</div>"
            )

        return "\n\n".join(blocks)

    @jinja2.pass_context
    def project_meta(ctx) -> str:
        """Render the metadata badges of the current project page."""
        return "\n".join(_meta_badges(ctx.get, role_prefix))

    env.macro(project_meta, "project_meta")

    @env.macro
    def has_portfolio() -> bool:
        """Whether the portfolio directory exists and contains at least one project.

        Drives the homepage's "Portfolio at a Glance" section: it is
        omitted when the directory does not exist or has zero projects.
        """
        return bool(collect_projects(docs_dir, portfolio_dir))

    @env.macro
    def portfolio_stats() -> str:
        """Render the "Portfolio at a Glance" stat cards on the homepage."""
        projects = collect_projects(docs_dir, portfolio_dir)
        roles = [str(meta.get("role", "")).strip().lower() for meta in projects]

        cards = [
            _stat_card(len(projects), "Projects"),
            _stat_card(roles.count("lead"), f"{role_prefix} Led".strip()),
            _stat_card(
                roles.count("partner"), f"{role_prefix} Partner".strip()
            ),
        ]

        return (
            '<div class="stats-grid" markdown>\n\n'
            + "\n\n".join(cards)
            + "\n\n</div>"
        )
