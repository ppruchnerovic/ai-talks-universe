---
id: F1_mt2wx8LA
title: "GPU Observability with eBPF: From Kernel Hooks to... Qasim Sarfraz & Michael Friese, Microsoft"
slug: gpu-observability-with-ebpf-from-kernel-hooks-to-qasim
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T20:09:10Z
video_id: F1_mt2wx8LA
url: https://www.youtube.com/watch?v=F1_mt2wx8LA
youtube_url: https://www.youtube.com/watch?v=F1_mt2wx8LA
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# GPU Observability with eBPF: From Kernel Hooks to... Qasim Sarfraz & Michael Friese, Microsoft

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=F1_mt2wx8LA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

GPU Observability with eBPF: From Kernel Hooks to Kubernetes Metrics - Qasim Sarfraz & Michael Friese, Microsoft

GPUs are now a critical resource in Kubernetes clusters, yet observing what is happening on them remains a black box. eBPF, already the go-to technology for system-level observability, can be extended to observe GPU workloads, providing production grade visibility without modifying application code.

In this talk, we will show you how to get started writing eBPF programs that observe GPU activity. We will walk through how to hook into GPU interfaces, enrich data with Kubernetes context (pods, containers, namespaces), and extract meaningful metrics. Then we’ll cover how to package your eBPF programs as OCI images for easy distribution and deployment across clusters. Finally, we’ll demonstrate how to pipe GPU telemetry into Prometheus and OpenTelemetry so it integrates seamlessly with your existing observability stack. Along the way, we will share guidelines and lessons learned from building GPU observability programs, so you can avoid common pitfalls and hit the ground running.
