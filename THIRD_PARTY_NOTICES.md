# Third-Party Notices

This repository may incorporate or depend on third-party software, templates,
media, or other materials. Those materials remain subject to their respective
licenses and notices.

## Components

### SciPortfolio (`sci-portfolio-forge`)

- Source: <https://github.com/BNL-CSD-Foundry/sci-portfolio-forge>
- License: BSD 3-Clause
- Copyright/attribution: Brookhaven Science Associates, LLC
- Use in this repository: Portfolio framework / template

### Zensical

- Source: <https://github.com/zensical/zensical>
- Version/commit: unpinned (installed in CI)
- License: MIT
- Copyright/attribution: Zensical contributors
- Use in this repository: Static site generator (used at build time, not vendored)

### Material theme (`name = "material"`)

- Source: <https://github.com/squidfunk/mkdocs-material>
- Version/commit: unpinned (provided by the installed Zensical release)
- License: MIT
- Copyright/attribution: Martin Donath
- Use in this repository: Site theme and templates (supplied at build time through Zensical, not vendored)

### Inter (font)

- Source: <https://github.com/rsms/inter>
- Version/commit: unpinned (variable font, Latin subset, obtained via Fontsource `@fontsource-variable/inter`)
- License: SIL Open Font License 1.1 — see [`LICENSES/OFL-1.1-Inter.txt`](LICENSES/OFL-1.1-Inter.txt)
- Copyright/attribution: The Inter Project Authors
- Use in this repository: Site body font (self-hosted at `docs/assets/fonts/inter-latin-wght-normal.woff2`)

### JetBrains Mono (font)

- Source: <https://github.com/JetBrains/JetBrainsMono>
- Version/commit: unpinned (variable font, Latin subset, obtained via Fontsource `@fontsource-variable/jetbrains-mono`)
- License: SIL Open Font License 1.1 — see [`LICENSES/OFL-1.1-JetBrains-Mono.txt`](LICENSES/OFL-1.1-JetBrains-Mono.txt)
- Copyright/attribution: The JetBrains Mono Project Authors
- Use in this repository: Site code font (self-hosted at `docs/assets/fonts/jetbrains-mono-latin-wght-normal.woff2`)

### Twemoji (emoji graphics)

- Source: <https://github.com/jdecked/twemoji>
- Version/commit: unpinned (provided by the installed Zensical release via `zensical.extensions.emoji.twemoji`)
- License: Graphics under CC BY 4.0; code under MIT
- Copyright/attribution: Twitter, Inc. and other contributors
- Use in this repository: Emoji and icon graphics (rendered in pages that use `:emoji:` shortcodes)

## Other third-party components

Add entries using the following format:

### Component name

- Source: `<URL>`
- Version/commit: `<version or commit>`
- License: `<SPDX identifier or license name>`
- Copyright/attribution: `<required notice>`
- Use in this repository: `<brief description>`
