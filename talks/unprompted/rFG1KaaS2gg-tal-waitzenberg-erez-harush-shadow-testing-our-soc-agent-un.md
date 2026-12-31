---
id: rFG1KaaS2gg
title: "Tal Waitzenberg & Erez Harush - Shadow Testing Our SOC Agent | [un]prompted 2, 2026"
slug: tal-waitzenberg-erez-harush-shadow-testing-our-soc-agent-un
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Tal Waitzenberg", "Erez Harush"]
channel: "unprompted"
duration_min: 23
published_at: 2026-11-24T20:02:22Z
video_id: rFG1KaaS2gg
url: https://www.youtube.com/watch?v=rFG1KaaS2gg
youtube_url: https://www.youtube.com/watch?v=rFG1KaaS2gg
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Tal Waitzenberg & Erez Harush - Shadow Testing Our SOC Agent | [un]prompted 2, 2026

**Tal Waitzenberg, Erez Harush**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=rFG1KaaS2gg) · [Conference site](https://unpromptedcon.org/)

## Description

Tal Waitzenberg, Staff Research Scientist, Wiz (Google) & Erez Harush, Head of AI Research, Wiz (Google), speak at [un]prompted 2, 2026 on: Same Threat, Two Verdicts: Shadow Testing Our SOC Agent.

Our autonomous SOC agent has handled 5,000 threats a day for a year, yet the same threat could yield two well-supported but opposite verdicts. When a metric moved, was it the change or instability?
We split the end-to-end agent: an investigation agent writes structured findings; a verdict agent reads only them and decides. This did not eliminate nondeterminism but revealed whether instability came from evidence or judgment.
A/A test runs traced most variation to our playbooks, flat lists of 10–15 questions; the agent picked a different subset each run. Recipes replaced them: staged plans of mandatory and optional steps naming the evidence to seek and the tool to use.
With baseline variance measured and reduced, shadow tests became meaningful: a silent candidate runs on the same threats as production, scored on agreement, FPR and precision against analyst ground truth and expected noise.
Attendees learn to decompose, constrain, measure, and safely ship changes to production agents.
