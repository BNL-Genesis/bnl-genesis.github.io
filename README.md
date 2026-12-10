# BNL Genesis Mission Portfolio

![Repo: Public](https://img.shields.io/badge/Repo-Public-blue?logo=github)
[![Public Site](https://img.shields.io/badge/Public%20Site-bnl--genesis.github.io-blue)](https://bnl-genesis.github.io)
[![Deploy Portfolio](https://github.com/BNL-Genesis/bnl-genesis.github.io/actions/workflows/deploy.yml/badge.svg)](https://github.com/BNL-Genesis/bnl-genesis.github.io/actions/workflows/deploy.yml)
[![Licensing: BSD-3-Clause + CC BY 4.0](https://img.shields.io/badge/Licensing-BSD--3--Clause%20%2B%20CC%20BY%204.0-orange)](LICENSING.md)

The BNL Genesis Mission Portfolio website showcases Brookhaven National Laboratory's contributions to DOE's Genesis Mission, including projects and resources in AI, HPC, and scientific computing. It is built with [Zensical](https://zensical.org) and was scaffolded with [SciPortfolio](https://github.com/BNL-CSD-Foundry/sci-portfolio-forge).

---

## Contributing Content

All portfolio projects, news/events, and documentation are authored, reviewed, and approved in the upstream repository:

- [`BNL-Genesis/portfolio-docs`](https://github.com/BNL-Genesis/portfolio-docs)

Please refer to the [Upstream Content Authoring Guide](https://github.com/BNL-Genesis/portfolio-docs/blob/main/guides/content-authoring.md) for instructions on creating new pages and submitting them for the required two-stakeholder review (Admins, Project Managers). Changes merged in `portfolio-docs` are automatically synchronized to this repository via GitHub Actions.

> [!NOTE]
> Repository access requests are handled through [`BNL-Genesis/support`](https://github.com/BNL-Genesis/support/issues).

---

## Repository Structure

```
.
├── docs/
│   ├── index.md            # Homepage
│   ├── portfolio/          # Portfolio / Projects (+ _project_template.md)
│   ├── news/               # News / Events (+ _event_template.md)
│   ├── resources/          # Resources page
│   ├── about/              # About page
│   └── assets/
│       ├── fonts/          # Self-hosted Inter & JetBrains Mono (SIL OFL 1.1)
│       ├── images/         # Logo & favicon
│       └── stylesheets/
│           └── extra.css   # Custom theme styles (incl. @font-face)
├── macros/
│   ├── main.py             # Macros plugin entry point — loads projects.py and events.py
│   ├── projects.py         # Macros: Portfolio - project cards, project metadata panels
│   ├── events.py           # Macros: News & Events - event cards, event metadata panels
│   ├── macro_utils.py      # Shared front-matter parsing helpers
│   └── generate_nav.py     # Regenerates the Portfolio/News & Events nav dropdowns
├── .githooks/
│   └── pre-commit          # Strips regenerated nav from commits
├── .github/workflows/
│   └── deploy.yml          # CI/CD workflow for GitHub Pages
├── LICENSES/               # Full license texts (BSD-3-Clause, CC-BY-4.0, OFL-1.1)
├── zensical.toml           # Site configuration (nav is regenerated)
├── README.md
├── LICENSE
├── LICENSING.md            # License scope: software vs. content
├── NOTICE                  # Copyright & U.S. Government rights
└── THIRD_PARTY_NOTICES.md  # Third-party components and attributions
```

---

## Licensing

This repository contains software and BNL Genesis Mission Portfolio content under different licensing terms.

- **Software:** [BSD 3-Clause License](LICENSES/BSD-3-Clause.txt), except where otherwise noted.
- **Portfolio content and documentation:** [Creative Commons Attribution 4.0 International License (CC BY 4.0)](LICENSES/CC-BY-4.0.txt), except where otherwise noted. Copyright remains with the respective authors, institutions, or other rightsholders, as applicable.
- **Third-party materials:** remain subject to their respective licenses and rights statements.

Individual projects may provide project-specific copyright, attribution, or licensing notices.

See [LICENSING.md](LICENSING.md) for license scope, [NOTICE](NOTICE) for applicable copyright and U.S. Government rights information, and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for third-party materials.
