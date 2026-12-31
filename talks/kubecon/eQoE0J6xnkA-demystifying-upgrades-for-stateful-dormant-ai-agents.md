---
id: eQoE0J6xnkA
title: "Demystifying Upgrades for Stateful, Dormant AI Agents: Unleashing... Zhang Zhen, Alibaba Group"
slug: demystifying-upgrades-for-stateful-dormant-ai-agents
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:09:00Z
video_id: eQoE0J6xnkA
url: https://www.youtube.com/watch?v=eQoE0J6xnkA
youtube_url: https://www.youtube.com/watch?v=eQoE0J6xnkA
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Demystifying Upgrades for Stateful, Dormant AI Agents: Unleashing... Zhang Zhen, Alibaba Group

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=eQoE0J6xnkA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Demystifying Upgrades for Stateful, Dormant AI Agents: Unleashing Seamless Updates in Dynamic Sand - Zhang Zhen, Alibaba Group

AI Agents have emerged as mission-critical workloads. To balance performance and cost, these agents rely on warm-pooling for fast allocation and enter hibernate states when idle. However,  Agents struggle with state persistence, where critical agent memory and skills is often lost during restarts. Furthermore, poor backward compatibility between versions complicates migrations, and the lack of specialized workload support makes it difficult to manage the lifecycle of multiple agents.

OpenKruise Agents is an operator designed to manage the sandbox lifecycle. It employs enhanced pre- and post-upgrade hooks, in-place upgrades, and checkpoint-based recreation to ensure seamless agents upgrades. The solution addresses three critical upgrade scenarios:  warm pool refresh, in-place upgrades during warm pool allocation , and updates for allocated sandboxes. OpenKruise Agents also provides  workload capabilities tailored for session-based agents, allowing phased rollout  of a set of agents.
