---
id: 02tyAmdoleQ
title: "Composing Inference on Kubernetes: Gateway,... Karena Angell, Red Hat & Alex Chircop, Google"
slug: composing-inference-on-kubernetes-gateway-karena-angell-red
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T20:07:25Z
video_id: 02tyAmdoleQ
url: https://www.youtube.com/watch?v=02tyAmdoleQ
youtube_url: https://www.youtube.com/watch?v=02tyAmdoleQ
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# Composing Inference on Kubernetes: Gateway,... Karena Angell, Red Hat & Alex Chircop, Google

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=02tyAmdoleQ) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Composing Inference on Kubernetes: Gateway, Schedule, Serve, Observe - Karena Angell, Red Hat & Alex Chircop, Google

Production inference on Kubernetes is still too often a closed vertical — one vendor’s gateway, one serving image, one observability silo. Operators running multi-team clusters need the opposite: composable open layers they can operate, upgrade, and replace independently.

This session discusses open inference reference model components:
- Heterogeneous accelerators — GPUs, TPUs, and DPUs on the same Kubernetes control plane (device allocation, placement, capacity)
- Scheduling and fairness for inference and batch (llm-d, Kueue)
- Gateway and routing at the cluster edge (llm-d inference gateway, Gateway API patterns)
- Pluggable serving engines — swap vLLM, TGI, or the next runtime without replatforming
- OpenTelemetry for traces and cost attribution across gateway → serve → model

Speakers walk through a reference architecture and operator tradeoffs: how to compose without lock-in, and which layer to tackle first when inference outgrows bolt-on APIs.
