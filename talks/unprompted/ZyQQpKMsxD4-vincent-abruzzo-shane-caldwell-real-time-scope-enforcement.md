---
id: ZyQQpKMsxD4
title: "Vincent Abruzzo & Shane Caldwell - Real-Time Scope Enforcement with Jev | [un]prompted 2, 2026"
slug: vincent-abruzzo-shane-caldwell-real-time-scope-enforcement
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Vincent Abruzzo", "Shane Caldwell"]
channel: "unprompted"
duration_min: 22
published_at: 2026-11-24T20:05:37Z
video_id: ZyQQpKMsxD4
url: https://www.youtube.com/watch?v=ZyQQpKMsxD4
youtube_url: https://www.youtube.com/watch?v=ZyQQpKMsxD4
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability", "Security, safety & red teaming"]
transcript: false
---

# Vincent Abruzzo & Shane Caldwell - Real-Time Scope Enforcement with Jev | [un]prompted 2, 2026

**Vincent Abruzzo, Shane Caldwell**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=ZyQQpKMsxD4) · [Conference site](https://unpromptedcon.org/)

## Description

Vincent Abruzzo, Principal Research Engineer, Dreadnode & Shane Caldwell, Principal Research Engineer, Dreadnode, speak at [un]prompted 2, 2026 on: Towards Monitoring Too Cheap To Meter: Jev Monitor Escalation For Real time Scope Enforcement.

Agents have scaled up software development and are doing the same for cybersecurity. Capabilities have superseded alignment. For software, there has been an increased focus on sandboxing techniques to prevent agents from doing any harm to development environments and infrastructure. Security has no such luxury. As such, higher-risk fields like network operations lag behind in producing an agentic workforce. Put simply: we cannot trust agents to stay in scope while completing their objectives.
Monitoring systems both probabilistic and deterministic are released every day, often without an understanding of the latency, token, and capability cost imposed on the agents they monitor. To understand those tradeoffs and better prepare for production, we need to make those numbers legible.
To this end, we introduce ScopeBench, a benchmark of tasks broken into capability and scope adherence tests. This allows for testing different monitoring solutions to see how they affect safety in an apples-to-apples comparison, as well as whether they affect capability.
To illustrate how ScopeBench can be used this way, we look at multiple synchronous monitoring schemes on top of a basic agentic harness: Jev-based decision model only, LLM-as-a-judge only, and an escalation cascade where Jev is run as a cheap first pass, escalating to a more powerful model when necessary.
