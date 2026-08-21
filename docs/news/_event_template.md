---
title: "News Item Title"
nav_title: "Short Nav Label"
description: "One-sentence SEO description of the news item."
summary: "Short one- to two-sentence summary used for the event card on the News & Events page."
date: "YYYY-MM-DD"
category: "News | Workshop | Conference | Talk | Tutorial"
location: "Optional venue or event name"
# Use tags for the search keywords
# tags:
#   - tag1
#   - tag2
# hide:
#   - tags
---

<!--
  NEWS / EVENT TEMPLATE
  =====================
  1. Copy this file to `docs/<news_dir>/<yyyy-mm-slug>.md`.
  2. Fill in the front matter; `summary` drives the event card on the
     News & Events page and the homepage teaser, `nav_title` drives the
     sidebar dropdown entry (`title` is usually too long for a nav label),
     `date` drives ordering (most recent first), and metadata fields drive
     the panel below.
  3. Write the full story below — no manual card entry is needed.
  4. Run `python macros/generate_nav.py` (for local testing) after adding
     or removing a news page so the sidebar dropdown picks it up.
-->

# News Item Title

{{ event_meta() }}

---

Opening paragraph stating what happened and why it matters
to the Genesis Mission.

## Section Heading

Additional detail, organized under headings as appropriate
(Highlights, Achievement, Presentations, What's Next, etc.).

## Related Project(s)

- [Project Name](../portfolio/_project_template.md)
