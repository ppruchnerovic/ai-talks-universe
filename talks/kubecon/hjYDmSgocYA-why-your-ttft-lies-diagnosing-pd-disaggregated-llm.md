---
id: hjYDmSgocYA
title: "Why Your TTFT Lies: Diagnosing PD-Disaggregated LLM Inference With Minimal Cross... - N. Li & K. Liu"
slug: why-your-ttft-lies-diagnosing-pd-disaggregated-llm
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["N. Li", "K. Liu"]
channel: "PyTorch Foundation"
duration_min: 31
published_at: 2026-09-24T20:34:20Z
video_id: hjYDmSgocYA
url: https://www.youtube.com/watch?v=hjYDmSgocYA
youtube_url: https://www.youtube.com/watch?v=hjYDmSgocYA
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Why Your TTFT Lies: Diagnosing PD-Disaggregated LLM Inference With Minimal Cross... - N. Li & K. Liu

**N. Li, K. Liu**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=hjYDmSgocYA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Why is inference slow? You have metrics from frameworks/engines/GPUs, but they don't tell you what's wrong. Prefill queueing? Decode memory‑bound? KV transfer latency? GPU/network bottleneck?
With PD‑disaggregated architecture, the problem worsens: different stages behave completely differently, yet observability can't distinguish them.
Root cause: Production LLM inference is a multi‑stage system (Gateway, engines, GPUs, network) — but metrics are siloed. PD‑disaggregation amplifies this: each stage has its own performance behavior, yet monitoring can't tell them apart.

We present a unified observability method for PD‑disaggregated systems. Using a few high-impact metrics, we build a direct mapping: metrics → root cause → tuning action:
- PD‑aware view linking gateway, engine internals (KV Cache, batching, scheduler), infra, GPU & network metrics.
- upgrade from *dashboard watching* to interpretable diagnosis → actionable tuning (P:D ratio, batch size, KV policy, RDMA/topology).
