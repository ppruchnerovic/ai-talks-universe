---
id: XsYKE1Vs03g
title: "From Routing Weights to Tail Latency: Simulating... Dipanwita Guhathakurta & Mert Toslali"
slug: from-routing-weights-to-tail-latency-simulating-dipanwita
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T01:39:45Z
video_id: XsYKE1Vs03g
url: https://www.youtube.com/watch?v=XsYKE1Vs03g
youtube_url: https://www.youtube.com/watch?v=XsYKE1Vs03g
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# From Routing Weights to Tail Latency: Simulating... Dipanwita Guhathakurta & Mert Toslali

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=XsYKE1Vs03g) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From Routing Weights to Tail Latency: Simulating Kubernetes-Native LLM Inference Without GPUs - Dipanwita Guhathakurta & Mert Toslali, IBM Research

How does a single routing weight change impact a 16-instance Kubernetes LLM cluster? It triggers a cascade through prefill/decode disaggregation, KV-cache eviction, and autoscaler loops, causing erratic tail latency spikes. Teams are forced to burn massive GPU budgets on test clusters just to safely tune a single production scheduling parameter.

Discrete-event simulation offers a systematic escape from this hardware bottleneck. By translating pipelines, KV-cache states, and routing logic into deterministic events, performance can be evaluated instantly. Validated across 50 configurations with a 10% median latency error, this approach mimics live hardware without a single GPU.

We break down how to map complex Kubernetes orchestration dynamics into lightning-fast execution events. Attendees leave with an understanding of how to leverage a high-fidelity, open-source simulation framework to accelerate critical workloads like complex policy exploration and automated capacity planning.
