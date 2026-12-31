---
id: fVGkxfI5eSE
title: "Gabe Bello - Building Security Review Agents | [un]prompted 2, 2026"
slug: gabe-bello-building-security-review-agents-un-prompted-2
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Gabe Bello"]
channel: "unprompted"
duration_min: 23
published_at: 2026-11-24T20:04:03Z
video_id: fVGkxfI5eSE
url: https://www.youtube.com/watch?v=fVGkxfI5eSE
youtube_url: https://www.youtube.com/watch?v=fVGkxfI5eSE
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: false
---

# Gabe Bello - Building Security Review Agents | [un]prompted 2, 2026

**Gabe Bello**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=fVGkxfI5eSE) · [Conference site](https://unpromptedcon.org/)

## Description

Gabe Bello, Enterprise Security, Twilio, speaks at [un]prompted 2, 2026 on: Building Security Review Agents: the Models are the Reliable Part.

Employees connect third-party and custom apps to Google Workspace and Slack [and more] faster than a small security team can review them. This is not an AppSec review: there is no author to interview and no build to block, just a client ID and a list of permissions describing access someone is already using. We built a review pipeline where several models assess each grant independently, a stronger model referees when they disagree, and a human decides. We wrapped that non-deterministic core in deterministic guardrails, which is exactly what you are supposed to do.
Then we audited it. The verdict we stored disagreed with the reasoning we showed the reviewer. A model quietly stopped counting toward the score. A service ran clean for twelve days and produced nothing. Almost nothing that went wrong was the model. This talk is what we found, what we fixed, and why a human is still in the loop.
