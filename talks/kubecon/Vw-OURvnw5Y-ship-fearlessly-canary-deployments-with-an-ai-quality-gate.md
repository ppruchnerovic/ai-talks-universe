---
id: Vw-OURvnw5Y
title: "Ship Fearlessly: Canary Deployments with an AI Quality Gate... Kartikeya Pharasi & Vinay Gonuguntla"
slug: ship-fearlessly-canary-deployments-with-an-ai-quality-gate
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 20
published_at: 2026-11-20T01:39:45Z
video_id: Vw-OURvnw5Y
url: https://www.youtube.com/watch?v=Vw-OURvnw5Y
youtube_url: https://www.youtube.com/watch?v=Vw-OURvnw5Y
tags: []
topics: ["Agents & orchestration", "Classic ML & data science", "Evals, observability & reliability"]
transcript: false
---

# Ship Fearlessly: Canary Deployments with an AI Quality Gate... Kartikeya Pharasi & Vinay Gonuguntla

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=Vw-OURvnw5Y) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Ship Fearlessly: Canary Deployments with an AI Quality Gate for Control Plane Releases - Kartikeya Pharasi & Vinay Gonuguntla, Intuit

Rolling out cluster management components like controllers and operators is uniquely risky. A bad release can destabilize scheduling, networking, or policy enforcement for every workload in a fleet. Yet most teams deploy with simple rolling updates and hope dashboards catch problems before users do.

We present an AI-driven canary deployment system for cluster management components. Each release progresses through stages: a single non-production cluster, a broader pre-production set, a production canary, and finally fleet-wide rollout. At each stage an autonomous AI agent fetches the release diff, queries the observability backend for anomalies, and uses an LLM to correlate code changes against error signals. The agent produces a go or no-go recommendation before the release advances. When anomalies surface, it generates a detailed correlation report, drafts PR fixes and new regression tests, and sends them for human-in-the-loop review to be included in the next release.
