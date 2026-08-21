# BNL Genesis Mission Portfolio

[![Deploy Portfolio](https://github.com/BNL-Genesis/bnl-genesis.github.io/actions/workflows/deploy.yml/badge.svg)](https://github.com/BNL-Genesis/bnl-genesis.github.io/actions/workflows/deploy.yml)
[![Public Site](https://img.shields.io/badge/Public%20Site-bnl--genesis.github.io-blue)](https://bnl-genesis.github.io)

The BNL Genesis Mission Portfolio website showcases Brookhaven National Laboratory's contributions to DOE's Genesis Mission — projects and resources in AI, HPC, and scientific computing. It is built with [Zensical](https://zensical.org) and was scaffolded with [SciPortfolio](https://github.com/BNL-CSD-Foundry/sci-portfolio-forge).

---

## Contributing Content

All portfolio projects, news/events, and documentation are authored, reviewed, and approved in the upstream repository:

- **[`BNL-Genesis/portfolio-docs`](https://github.com/BNL-Genesis/portfolio-docs)**

Please refer to the [Upstream Content Authoring Guide](https://github.com/BNL-Genesis/portfolio-docs#content-authoring-guide) for instructions on creating new pages and submitting them for the required three-stakeholder review (Admins, Management, Export Control). Changes merged in `portfolio-docs` are automatically synchronized to this repository via GitHub Actions.

> [!NOTE]
> Repository access requests are handled through [`BNL-Genesis/portfolio-support`](https://github.com/BNL-Genesis/portfolio-support/issues).

---

## Local Development

This project is a static website. Follow the steps below to preview and build the site locally.

### Prerequisites

- Python 3.10+ (required for Zensical)
- pip

### Setup

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install Zensical
pip install zensical
```

Enable the repo's git hooks once per clone. This keeps regenerated nav
blocks (see below) from being committed by accident — the deploy workflow
always regenerates them fresh, so a stale or locally-previewed version in
`zensical.toml` is never needed in git history:

```bash
git config core.hooksPath .githooks
```

Zensical has no build hook to regenerate the Portfolio/News & Events nav
dropdowns from front matter, so run `generate_nav.py` first (the deploy
workflow does this automatically in CI):

```bash
python macros/generate_nav.py
```

### Preview

```bash
zensical serve
```

Open [http://localhost:8000](http://localhost:8000) in your browser.
The site will auto-reload when you make changes, but nav changes still
require re-running `generate_nav.py` above.

### Build

```bash
zensical build --clean
```

The static site is generated in the `site/` directory.

---

## Deployment

The site is automatically deployed to GitHub Pages via GitHub Actions when
changes are pushed to the `main` branch. The workflow is defined in
`.github/workflows/deploy.yml`.

### GitHub Pages Setup

1. Go to **Settings → Pages** in the GitHub repository
2. Set **Source** to **GitHub Actions**

See [GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

---

## Repository Structure

```
.
├── zensical.toml           # Site configuration (nav is regenerated, see macros/generate_nav.py)
├── .githooks/
│   └── pre-commit          # Strips regenerated nav blocks from staged zensical.toml commits
├── .github/workflows/
│   └── deploy.yml          # CI/CD workflow for GitHub Pages
├── docs/
│   ├── index.md            # Homepage
│   ├── portfolio/          # Portfolio / Projects (+ _project_template.md)
│   ├── news/               # News / Events (+ _event_template.md)
│   ├── resources/          # Resources page
│   ├── about/              # About page
│   └── assets/
│       ├── images/         # Logo & favicon
│       └── stylesheets/
│           └── extra.css   # Custom theme styles
├── macros/
│   ├── main.py             # Macros plugin entry point — loads projects.py and events.py
│   ├── projects.py         # Macros: Portfolio - project cards, project metadata panels
│   ├── events.py           # Macros: News & Events - event cards, event metadata panels
│   ├── macro_utils.py      # Shared front-matter parsing helpers
│   └── generate_nav.py     # Regenerates the Portfolio/News & Events nav dropdowns
├── README.md
└── LICENSE
```

---

## Technology

- **Static Site Generator:** [Zensical](https://zensical.org) (successor to Material for MkDocs)
- **Hosting:** GitHub Pages
- **CI/CD:** GitHub Actions

---

## License

This project is licensed under the [MIT License](LICENSE).
