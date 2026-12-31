---
id: gAnlfFZ2M-M
title: "Hope Is Not a Rollout Strategy: Balancing (AI) Quality, Cost, and Risk... Todd Baert, Dynatrace"
slug: hope-is-not-a-rollout-strategy-balancing-ai-quality-cost
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 27
published_at: 2026-11-20T19:59:56Z
video_id: gAnlfFZ2M-M
url: https://www.youtube.com/watch?v=gAnlfFZ2M-M
youtube_url: https://www.youtube.com/watch?v=gAnlfFZ2M-M
tags: []
topics: ["Classic ML & data science", "Enterprise adoption & strategy", "Evals, observability & reliability", "Security, safety & red teaming"]
transcript: false
---

# Hope Is Not a Rollout Strategy: Balancing (AI) Quality, Cost, and Risk... Todd Baert, Dynatrace

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=gAnlfFZ2M-M) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Hope Is Not a Rollout Strategy: Balancing (AI) Quality, Cost, and Risk Through Experimentation - Todd Baert, Dynatrace

A team ships an AI-powered support feature on a Friday. By Monday, token spend is eight times the forecast, a quality regression is annoying a swath of customers, a prompt injection slipped past the output guardrails and the comms team is dealing with a viral screenshot of the response.

Shipping AI features responsibly is an experimentation problem. The cloud native community already has the primitives (flags, cohorts, telemetry, experiments, kill-switches), and AI workloads need them more than a CRUD service. Non-determinism means the same input can produce different outputs, so a green pre-prod eval is evidence of nothing; real traffic, real prompts, and real adversaries are the only meaningful test data. When a one-line prompt change can 10x a tenant's bill, progressive rollout and kill-switches cease to be optional.

Todd covers the three axes (quality, cost, risk) and a reference loop using OpenFeature, flagd, and OpenTelemetry attendees can build next sprint.
