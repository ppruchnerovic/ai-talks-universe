---
id: bw928cFShK4
title: "Niki Aimable Niyikiza - Capability-Based Authorization for AI Agents | [un]prompted 2026"
slug: niki-aimable-niyikiza-capability-based-authorization-for-ai
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2026"
year: 2026
speakers: ["Niki Aimable Niyikiza"]
channel: "unprompted"
duration_min: 29
published_at: 2026-03-25T13:20:25Z
video_id: bw928cFShK4
url: https://www.youtube.com/watch?v=bw928cFShK4
youtube_url: https://www.youtube.com/watch?v=bw928cFShK4
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: false
---

# Niki Aimable Niyikiza - Capability-Based Authorization for AI Agents | [un]prompted 2026

**Niki Aimable Niyikiza**

`[un]prompted` · `[un]prompted 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=bw928cFShK4) · [Conference site](https://unpromptedcon.org/)

## Description

Niki Aimable Niyikiza, Senior Security Engineer & AI Security Researcher, Snap, speaks at [un]prompted 2026 on: Capability-Based Authorization for AI Agents: Warrants That Survive Prompt Injection.

Prompt injection filters and coarse IAM roles consistently fail in multi-agent setups.
I'll show a working alternative: treating agent authority as ephemeral, cryptographic warrants that attenuate on delegation (inspired by Macaroons/UCAN), task-scoped, holder-bound, and verified offline by tools in microseconds. Even a fully compromised agent can't escalate or exfiltrate beyond its bounds.
Live demos in LangChain/LangGraph multi-agent workflows, benchmarks against adaptive injection/escalation attacks, and an honest look at remaining gaps (e.g., constraints that require runtime context).
Audience Takeaways:
1) Why identity-based authorization fails for AI agents.
2) How capability tokens bound blast radius without blocking legitimate use.
3) Practical patterns for delegation in multi-agent systems.
