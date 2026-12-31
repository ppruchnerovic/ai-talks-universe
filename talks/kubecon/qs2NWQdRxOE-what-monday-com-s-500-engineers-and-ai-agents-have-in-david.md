---
id: qs2NWQdRxOE
title: "What monday.com's 500+ Engineers and AI Agents Have in... David Gohberg & Marek Pelka, monday.com"
slug: what-monday-com-s-500-engineers-and-ai-agents-have-in-david
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 19
published_at: 2026-11-20T19:59:47Z
video_id: qs2NWQdRxOE
url: https://www.youtube.com/watch?v=qs2NWQdRxOE
youtube_url: https://www.youtube.com/watch?v=qs2NWQdRxOE
tags: []
topics: ["Agents & orchestration", "Coding assistants & agents", "Inference, serving & GPU infra"]
transcript: false
---

# What monday.com's 500+ Engineers and AI Agents Have in... David Gohberg & Marek Pelka, monday.com

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=qs2NWQdRxOE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

What monday.com's 500+ Engineers and AI Agents Have in Common - David Gohberg & Marek Pelka, monday.com

What do our 500 engineers and our AI coding agents have in common? They run on the same Kubernetes cluster.

At monday.com, our engineering org grew 30-60% year over year. Per-developer cloud environments couldn't keep up. We moved 500+ engineers to one shared staging cluster with pod-level isolation, cutting setup from 30 minutes to 10 seconds and eliminating $450/month per-developer environment costs.

Then we added AI agents. Running Cursor's self-hosted agents against the same cluster, we found that agents need exactly what developers need: real traffic, real env vars, real downstream dependencies. Not mocks. The isolation model that stopped human developers from colliding does the same for concurrent agents.

In this talk, we share the infrastructure behind both and the core insight: developer environment problems and AI agent reliability problems are the same problem.
