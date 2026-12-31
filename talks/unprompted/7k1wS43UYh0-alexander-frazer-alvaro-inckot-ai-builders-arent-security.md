---
id: 7k1wS43UYh0
title: "Alexander Frazer & Alvaro Inckot - AI Builders Aren’t Security Companies | [un]prompted 2, 2026"
slug: alexander-frazer-alvaro-inckot-ai-builders-arent-security
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Alexander Frazer", "Alvaro Inckot"]
channel: "unprompted"
duration_min: 24
published_at: 2026-11-24T20:05:30Z
video_id: 7k1wS43UYh0
url: https://www.youtube.com/watch?v=7k1wS43UYh0
youtube_url: https://www.youtube.com/watch?v=7k1wS43UYh0
tags: []
topics: ["Agents & orchestration", "Coding assistants & agents", "Governance, ethics & regulation", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Alexander Frazer & Alvaro Inckot - AI Builders Aren’t Security Companies | [un]prompted 2, 2026

**Alexander Frazer, Alvaro Inckot**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=7k1wS43UYh0) · [Conference site](https://unpromptedcon.org/)

## Description

Alexander Frazer, Security Engineer, Runlayer - Enterprise AI Infrastructure for MCP and Agents & Alvaro Inckot, Founding Identity Engineer, Runlayr, speak at [un]prompted 2, 2026 on: AI Client Builders are Not Security Companies (And Shouldn't Have To Be).

As agents get more autonomous, two requirements get sharp: a real record of what the agent did (observability), and a place to gate a risky action before it runs (control). Right now every client — Cursor, Claude Code, Copilot, Codex — builds its own version of both, differently, and none of it interoperates. That's a black box at exactly the moment we need transparency, and it makes security each builder's side project instead of a shared capability.
MCP is starting to address this at the tool-call layer (interceptors are in progress). Necessary, but not enough: a modern agent plans, chains many tools, and spawns sub-agents, so the observability and control points that matter span the whole agentic lifecycle, a level up from any single tool call. It's the same instinct as wanting a finite, inspectable capability tree for an agent: you can't trust what you can't see or stop.
This is forward-looking, but grounded. I'll show concretely what a lifecycle-level observability event and a control checkpoint look like, a before/after of an agent action with no record and no gate versus the same action with a standard one in place, and how it connects to prior art this room already knows: OPA/Cedar for policy, OCSF for events, and the MCP interceptor work. I'll be honest about the tradeoffs — latency, developer friction, where this is still hype — and what has to be true for a shared standard to actually happen.
The argument: client builders shouldn't have to become security companies. The same way you hand card processing to a specialist instead of rolling your own, agent platforms need shared observability and control points so security is a shared responsibility. I chair the AAIF Security & Privacy Working Group and would treat this talk as a feeder into that standards work.
Takeaways: the two control points that matter as autonomy increases, how they sit above MCP, and where the real engineering tradeoffs are.
