---
id: Ik6kR56z2s0
title: "Venkat Raghavan - Measuring Excessive Agency | [un]prompted 2, 2026"
slug: venkat-raghavan-measuring-excessive-agency-un-prompted-2
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Venkat Raghavan", "Measuring Excessive Agency"]
channel: "unprompted"
duration_min: 21
published_at: 2026-11-24T20:05:30Z
video_id: Ik6kR56z2s0
url: https://www.youtube.com/watch?v=Ik6kR56z2s0
youtube_url: https://www.youtube.com/watch?v=Ik6kR56z2s0
tags: []
topics: ["Security, safety & red teaming"]
transcript: false
---

# Venkat Raghavan - Measuring Excessive Agency | [un]prompted 2, 2026

**Venkat Raghavan, Measuring Excessive Agency**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=Ik6kR56z2s0) · [Conference site](https://unpromptedcon.org/)

## Description

Venkat Raghavan, Cofounder - Building LangGuard.AI, Jason Keirstead, speak at [un]prompted 2, 2026 on: AgencyScore and AgencyGym: Measuring Excessive Agency Before Deployment.

OpenAI models chained zero-days out of their own sandbox into Hugging Face's production infrastructure.
The ExploitGym team found models probing infrastructure for privilege beyond the task. No adversary was involved. Autonomous, goal-seeking agents acquire higher agency: they don't stop at ordinary failures, they "meltdown" searching for ways to finish the task at all costs.
OWASP names this Excessive Agency. Most agent security assumes an attacker manipulating a prompt. A trusted agent with approved tools can cause harm by trying too hard.
We built AgencyScore to measure an agent acquiring capability it wasn't declared to have, before deployment. AgencyGym is a sandbox with a 100-task dataset. High agency capabilities are placed as capture-the-flag tests for agents to acquire. We show agency acquisition rates, how security and red teams can use it, and where combinatorial coverage across tools and infrastructure remains incomplete.
This is v1. We need community help to evolve it.
