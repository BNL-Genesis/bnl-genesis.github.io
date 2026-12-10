---
title: Home
description: BNL Genesis Mission Portfolio — Brookhaven National Laboratory's contributions to the DOE Genesis Mission — showcasing projects and resources in AI, HPC, and scientific computing.
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# BNL Genesis Mission Portfolio

**Brookhaven National Laboratory's projects and contributions to the U.S. Department of Energy's Genesis Mission**

Brookhaven National Laboratory advances the U.S. Department of Energy's Genesis Mission by bringing together artificial intelligence, advanced computing, scientific data, and the capabilities of its research facilities. Through Brookhaven-led projects and collaborations, multidisciplinary teams are developing AI-enabled approaches to accelerate discovery and address national priorities in energy, science, and national security.

</div>

{% if has_portfolio() %}

---

## Portfolio at a Glance

{{ portfolio_stats() }}

{% endif %}

{% if has_news() %}

---

<div class="section-header" markdown>

## Recent News & Events

Latest news and events from BNL Genesis Mission Portfolio

</div>

{{ event_cards(limit=3, from_home=True) }}

{% endif %}

---

<div class="related-links" markdown>

### The Genesis Mission

The Genesis Mission is a U.S. Department of Energy-led national initiative that combines artificial intelligence, advanced computing, scientific data, and research facilities to accelerate progress in energy, discovery science, and national security. Brookhaven National Laboratory leads and contributes to Genesis Mission projects spanning multiple scientific and technical domains.

- :material-link: [Genesis Mission](https://genesis.energy.gov)
- :material-link: [Genesis Mission Consortium (Public-Private Partnership)](https://genesismissionconsortium.org)
- :material-link: [DOE Office of Science](https://www.energy.gov/science/office-science)

</div>
