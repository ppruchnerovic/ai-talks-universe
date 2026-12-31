---
id: 68m9PQsSvyE
title: "Seeing Inside LLM Inference: Observability and Cost... Nili Guy, IBM & Guangya Liu, JPMorgan Chase"
slug: seeing-inside-llm-inference-observability-and-cost-nili-guy
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 16
published_at: 2026-11-20T19:59:43Z
video_id: 68m9PQsSvyE
url: https://www.youtube.com/watch?v=68m9PQsSvyE
youtube_url: https://www.youtube.com/watch?v=68m9PQsSvyE
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# Seeing Inside LLM Inference: Observability and Cost... Nili Guy, IBM & Guangya Liu, JPMorgan Chase

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=68m9PQsSvyE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Seeing Inside LLM Inference: Observability and Cost Visibility for llm-d on Kubernetes - Nili Guy, IBM & Guangya Liu, JPMorgan Chase

Production LLM inference on Kubernetes is distributed by design: requests flow through gateways, the llm-d Router (EPP), KV-cache indexers, vLLM workers, and Prefill/Decode sidecars. Traditional metrics miss token-level latency, cache locality, and routing decisions — and the same blind spots hide where your GPU budget actually goes. This session covers both sides of visibility. First, llm-d Observability: a component-level audit of metrics, traces, logs, dashboards, and alerts — what already works (EPP and vLLM OTel, Prometheus scrapers, inference-sim for GPU-free CI) and the critical gaps (cross-component trace linkage, missing dashboards, opaque P/D KV transfers). Then, cost: OpenCost's first-of-a-kind inference cost tracking turns those same metrics into per-model, per-token economics — allocation vs. usage cost, split input/output pricing, and KV cache hit rate as a tunable lever. Attendees leave with patterns to observe and right-size any Kubernetes-native GenAI platform.
