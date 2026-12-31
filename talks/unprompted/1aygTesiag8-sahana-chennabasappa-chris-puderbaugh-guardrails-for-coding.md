---
id: 1aygTesiag8
title: "Sahana Chennabasappa & Chris Puderbaugh - Guardrails for Coding Agents | [un]prompted 2, 2026"
slug: sahana-chennabasappa-chris-puderbaugh-guardrails-for-coding
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Sahana Chennabasappa", "Chris Puderbaugh"]
channel: "unprompted"
duration_min: 23
published_at: 2026-11-24T20:05:30Z
video_id: 1aygTesiag8
url: https://www.youtube.com/watch?v=1aygTesiag8
youtube_url: https://www.youtube.com/watch?v=1aygTesiag8
tags: []
topics: ["Agents & orchestration", "Coding assistants & agents", "Security, safety & red teaming"]
transcript: false
---

# Sahana Chennabasappa & Chris Puderbaugh - Guardrails for Coding Agents | [un]prompted 2, 2026

**Sahana Chennabasappa, Chris Puderbaugh**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=1aygTesiag8) · [Conference site](https://unpromptedcon.org/)

## Description

Sahana Chennabasappa, Security Engineer, Meta & Chris Puderbaugh, Security Engineer - Agent Security & Access, Meta, speak at [un]prompted 2, 2026 on: Permission Fatigue Is a Security Bug: Dynamic Guardrails for Coding Agents.

Agents don't need novel attacks to create novel risk:they collapse the distance between untrusted input and privileged action, giving ordinary techniques reach and scale. Per-action approval made it worse: people approved reflexively or disabled checks. Past a volume threshold, friction is not a security control; it is a control failure.
We replaced static gates with a runtime separating three concerns most agent security models fuse. Signals: a sidecar records untrusted reads into a store where taint accumulates and cannot be cleared. Policy: rules live outside the agent, bounded by an agent role in a signed X509 attribute. Decision: a cheapest-first cascade of static rules, stateful checks, LLM classifier returns allow, ask, or deny. Access tightens mid-session as taint accrues;
At 100% guardrail rollout, friction fell 80% retaining security. What failed: allowlists right per population and wrong per workflow, provenance filtering too coarse to block, subagent propagation still open.
