---
id: umTWiqnXtjg
title: "Fake It Until You Make It: Mocking... Eduardo Arango Gutierrez, NVIDIA & John Belamaric, Google"
slug: fake-it-until-you-make-it-mocking-eduardo-arango-gutierrez
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 24
published_at: 2026-11-20T19:59:47Z
video_id: umTWiqnXtjg
url: https://www.youtube.com/watch?v=umTWiqnXtjg
youtube_url: https://www.youtube.com/watch?v=umTWiqnXtjg
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Fake It Until You Make It: Mocking... Eduardo Arango Gutierrez, NVIDIA & John Belamaric, Google

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=umTWiqnXtjg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Fake It Until You Make It: Mocking NVML to Test the Kubernetes GPU Stack on Zero GPUs - Eduardo Arango Gutierrez, NVIDIA & John Belamaric, Google

GPU hardware is scarce, expensive, and hostile to fast CI/CD. Yet every component in the NVIDIA Kubernetes GPU stack, device plugins, DRA drivers, GPU Operator, depends on NVML, the user-space C library that talks to the driver. What if you could swap it for a drop-in mock that makes nvidia-smi, and any Go binary linked against go-nvml, believe it runs on a DGX A100, on your laptop, in a kind cluster, or in a GitHub Actions runner with zero GPUs?
This talk introduces nvml-mock, an open-source, YAML-configurable mock of libnvidia-ml.so implementing 89 NVML entry points via an auto-generated CGo bridge. We walk the architecture, C shim, a singleton Go engine with handle tables and reference-counted Init/Shutdown, and YAML device profiles for A100, GB200, and custom topologies, then show the same production binary tested end-to-end against simulated multi-GPU nodes. Finally, we show how to build your own GPU-aware CI pipelines without provisioning a single GPU.
