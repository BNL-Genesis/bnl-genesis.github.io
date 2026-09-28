# BNL Genesis Mission Portfolio

[![Deploy Portfolio](https://github.com/BNL-Genesis/bnl-genesis.github.io/actions/workflows/deploy.yml/badge.svg)](https://github.com/BNL-Genesis/bnl-genesis.github.io/actions/workflows/deploy.yml)
[![Public Site](https://img.shields.io/badge/Public%20Site-bnl--genesis.github.io-blue)](https://bnl-genesis.github.io)

The BNL Genesis Mission Portfolio website showcases Brookhaven National Laboratory's contributions to DOE's Genesis Mission, including projects and resources in AI, HPC, and scientific computing. It is built with [Zensical](https://zensical.org) and was scaffolded with [SciPortfolio](https://github.com/BNL-CSD-Foundry/sci-portfolio-forge).

---

## Contributing Content

All portfolio projects, news/events, and documentation are authored, reviewed, and approved in the upstream repository:

- **[`BNL-Genesis/portfolio-docs`](https://github.com/BNL-Genesis/portfolio-docs)**

Please refer to the [Upstream Content Authoring Guide](https://github.com/BNL-Genesis/portfolio-docs#content-authoring-guide) for instructions on creating new pages and submitting them for the required three-stakeholder review (Admins, Management, Export Control). Changes merged in `portfolio-docs` are automatically synchronized to this repository via GitHub Actions.

> [!NOTE]
> Repository access requests are handled through [`BNL-Genesis/portfolio-support`](https://github.com/BNL-Genesis/portfolio-support/issues).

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
│       ├── images/         # Logo & favicon
│       └── stylesheets/
│           └── extra.css   # Custom theme styles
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
├── zensical.toml           # Site configuration (nav is regenerated)
├── README.md
└── LICENSE
```

---

## License

This project is licensed under the [MIT License](LICENSE).
