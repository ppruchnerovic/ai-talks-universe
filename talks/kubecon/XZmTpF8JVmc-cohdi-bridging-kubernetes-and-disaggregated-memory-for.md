---
id: XZmTpF8JVmc
title: "CoHDI: Bridging Kubernetes and Disaggregated Memory for Memory... Naoki Oguchi & Hidetsugu Sugiyama"
slug: cohdi-bridging-kubernetes-and-disaggregated-memory-for
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 22
published_at: 2026-11-25T00:48:08Z
video_id: XZmTpF8JVmc
url: https://www.youtube.com/watch?v=XZmTpF8JVmc
youtube_url: https://www.youtube.com/watch?v=XZmTpF8JVmc
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# CoHDI: Bridging Kubernetes and Disaggregated Memory for Memory... Naoki Oguchi & Hidetsugu Sugiyama

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=XZmTpF8JVmc) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

CoHDI: Bridging Kubernetes and Disaggregated Memory for Memory-Aware LLM Inference - Naoki Oguchi, Fsas Technologies Inc. & Hidetsugu Sugiyama, Red Hat

LLM inference is becoming memory-centric, where capacity, bandwidth, and data movement dominate performance and cost. Techniques such as continuous batching and prefill/decode disaggregation (e.g., vLLM, LLM-d) improve efficiency within a node, but introduce a new challenge: managing large-scale KV cache across distributed nodes.
At the same time, disaggregated memory technologies like CXL enable memory to scale beyond node boundaries, creating an opportunity to extend Kubernetes with memory-aware orchestration while preserving its model.
We present CoHDI, a CNCF sandbox project that bridges Kubernetes and disaggregated infrastructure. CoHDI provides abstractions for memory-aware resource management across GPU HBM, DRAM, and CXL, and acts as a mediation layer with runtimes like vLLM to enable coordinated placement of compute and KV cache.
Using a vLLM prototype, we demonstrate early results showing the impact of tiered KV placement on concurrency, latency, and GPU utilization.
