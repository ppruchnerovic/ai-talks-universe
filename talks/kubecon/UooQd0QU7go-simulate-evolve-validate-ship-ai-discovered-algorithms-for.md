---
id: UooQd0QU7go
title: "Simulate, Evolve, Validate, Ship: AI-Discovered Algorithms for LLM... Jing Chen & Mert Toslali, IBM"
slug: simulate-evolve-validate-ship-ai-discovered-algorithms-for
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T20:03:12Z
video_id: UooQd0QU7go
url: https://www.youtube.com/watch?v=UooQd0QU7go
youtube_url: https://www.youtube.com/watch?v=UooQd0QU7go
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Simulate, Evolve, Validate, Ship: AI-Discovered Algorithms for LLM... Jing Chen & Mert Toslali, IBM

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=UooQd0QU7go) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Simulate, Evolve, Validate, Ship: AI-Discovered Algorithms for LLM Serving Stacks - Jing Chen & Mert Toslali, IBM

Improving LLM serving platforms like llm-d, a CNCF Sandbox project for Kubernetes-native distributed LLM inference, requires testing choices across routing, admission control, flow management, and scheduling. But GPU-cluster experiments take days and cost thousands of dollars, leaving promising strategies unexplored.

We present an AI-assisted evolution loop for inference serving: simulate, evolve, validate, ship. It uses a CPU-based simulator to evaluate serving policies against SLO-oriented objectives, searches over variants offline, validates candidates on real GPU clusters, and translates winners into production-ready llm-d code.

We ground this talk in three llm-d contributions: a probabilistic admission controller that reduced p90 TTFT by 97% under load, a flow-control mechanism, and a prefill-decode disaggregation strategy. Attendees learn to turn exploratory ideas into testable hypotheses, evaluate SLO behavior before spending GPU time, and apply this to any LLM serving stack
