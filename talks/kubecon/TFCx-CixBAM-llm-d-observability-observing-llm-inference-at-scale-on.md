---
id: TFCx-CixBAM
title: "llm-d Observability: Observing LLM Inference at Scale on Kubernetes - Guangya Liu & Nicole Xin"
slug: llm-d-observability-observing-llm-inference-at-scale-on
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: ["Guangya Liu", "Nicole Xin"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T01:39:45Z
video_id: TFCx-CixBAM
url: https://www.youtube.com/watch?v=TFCx-CixBAM
youtube_url: https://www.youtube.com/watch?v=TFCx-CixBAM
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# llm-d Observability: Observing LLM Inference at Scale on Kubernetes - Guangya Liu & Nicole Xin

**Guangya Liu, Nicole Xin**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=TFCx-CixBAM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

llm-d Observability: Observing LLM Inference at Scale on Kubernetes - Guangya Liu, JPMorgan Chase & Nicole Xin, Google

Production LLM inference on Kubernetes is distributed by design: requests flow through gateways, llm-d Router (EPP), KV-cache indexers, vLLM workers, and Prefill/Decode sidecars. Traditional metrics miss token-level latency, cache locality, and routing decisions, and that gap quietly erodes the 3x throughput gains from cache-aware scheduling.
This talk shares llm-d's (CNCF Sandbox) Observability: a component-level audit of metrics, traces, logs, dashboards, and alerts across the stack.

We show what is already working (EPP and vLLM OTel, Prometheus scrapers, inference-sim for GPU-free CI) and the critical gap: cross-component trace linkage, zero pre-built dashboards, and opaque P/D KV transfers.

Attendees will leave with practical patterns: W3C TraceContext propagation, OTel Collector configs, tiered KV-cache observability, WVA autoscaling visibility, and a prioritized community roadmap for future release. Applicable beyond llm-d to any Kubernetes-native GenAI serving platform.
