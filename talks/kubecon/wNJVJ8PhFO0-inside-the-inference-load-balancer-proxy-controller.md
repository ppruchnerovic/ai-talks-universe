---
id: wNJVJ8PhFO0
title: "Inside the Inference Load Balancer: Proxy/Controller Patterns for... Qianru Lao & Lu Zhang, OpenAI"
slug: inside-the-inference-load-balancer-proxy-controller
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:04:35Z
video_id: wNJVJ8PhFO0
url: https://www.youtube.com/watch?v=wNJVJ8PhFO0
youtube_url: https://www.youtube.com/watch?v=wNJVJ8PhFO0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Inside the Inference Load Balancer: Proxy/Controller Patterns for... Qianru Lao & Lu Zhang, OpenAI

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=wNJVJ8PhFO0) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Inside the Inference Load Balancer: Proxy/Controller Patterns for LLM Serving on Kubernetes - Qianru Lao & Lu Zhang, OpenAI

LLM inference routing is a cloud-native systems problem: traffic must be steered across Kubernetes clusters, accelerator-backed serving engines, capacity limits, and geography cost while keeping the request path fast and observable.

This session presents a generalized Inference Load Balancer (ILB) proxy/controller architecture for production model serving. A low-latency proxy applies routing weights and request-path signals, while a Kubernetes-operated controller computes and distributes source-cluster-to-engine weights from recent demand, engine capacity/performance profiles, replica state, and geography cost.

We will cover the proxy/controller split, policy distribution, multi-cluster operation, load shedding, policy observability, and debugging patterns for adaptive inference routing. Attendees will leave with reusable Kubernetes patterns, not OpenAI-specific internals, product claims, or non-public metrics.
