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

</div>
