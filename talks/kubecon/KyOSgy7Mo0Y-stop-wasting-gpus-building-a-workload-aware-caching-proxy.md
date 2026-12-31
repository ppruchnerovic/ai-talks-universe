---
id: KyOSgy7Mo0Y
title: "Stop Wasting GPUs: Building a Workload-Aware Caching Proxy for Agentic AI Workflows - Chetan Sharma"
slug: stop-wasting-gpus-building-a-workload-aware-caching-proxy
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Chetan Sharma"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 15
published_at: 2026-11-20T01:43:31Z
video_id: KyOSgy7Mo0Y
url: https://www.youtube.com/watch?v=KyOSgy7Mo0Y
youtube_url: https://www.youtube.com/watch?v=KyOSgy7Mo0Y
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "RAG, retrieval & knowledge"]
transcript: false
---

# Stop Wasting GPUs: Building a Workload-Aware Caching Proxy for Agentic AI Workflows - Chetan Sharma

**Chetan Sharma**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=KyOSgy7Mo0Y) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Stop Wasting GPUs: Building a Workload-Aware Caching Proxy for Agentic AI Workflows - Chetan Sharma, Google

AI workflows on Kubernetes increasingly resemble complex DAGs of agents, tools, and model calls. Each step produces intermediate artifacts, such as OCR, embeddings, tensors, and retrieval context, that are expensive to recompute. Yet, most caches rely on simple policies like LRU. These evict high-cost artifacts while preserving cheap ones, causing avoidable GPU cycles, latency spikes, and cluster autoscaling.

This session presents a Kubernetes-native caching proxy for these workflows. Running alongside workload pods, it observes topology and reuse patterns to make eviction decisions based on re-computation cost, downstream impact, and invocation frequency. Attendees will see the architecture, algorithm, and deployment patterns for Argo Workflows-style DAGs. The talk closes with algorithmic benchmarks from the underlying research, showing up to 51% lower pipeline latency compared to standard LRU, alongside significant reductions in GPU usage and unnecessary autoscaling.
