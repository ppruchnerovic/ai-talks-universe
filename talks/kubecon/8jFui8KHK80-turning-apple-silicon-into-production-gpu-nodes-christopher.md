---
id: 8jFui8KHK80
title: "Turning Apple Silicon into Production GPU Nodes... Christopher Maher, Ashley Furniture Industries"
slug: turning-apple-silicon-into-production-gpu-nodes-christopher
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:13:15Z
video_id: 8jFui8KHK80
url: https://www.youtube.com/watch?v=8jFui8KHK80
youtube_url: https://www.youtube.com/watch?v=8jFui8KHK80
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Turning Apple Silicon into Production GPU Nodes... Christopher Maher, Ashley Furniture Industries

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=8jFui8KHK80) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Turning Apple Silicon into Production GPU Nodes for LLM Inference on Kubernetes - Christopher Maher, Ashley Furniture Industries

Organizations in regulated industries need AI inference on infrastructure they control, but NVIDIA GPUs are expensive and scarce. Apple Silicon devices with large unified memory pools sit underutilized.

This talk shows how we extended Kubernetes to schedule AI inference across heterogeneous GPU hardware, including Apple Silicon via Metal, using pluggable runtime backends. We cover a controller-runtime operator managing model lifecycle, multi-GPU layer sharding, and health probing across runtimes like llama.cpp for text generation and Moshi for speech-to-speech.

Attendees learn patterns for reconciling inference workloads with CRDs, pre-flight memory validation for GPU nodes, Prometheus metrics via PodMonitors, and multi-runtime inference behind an OpenAI-compatible API. We share benchmarks comparing NVIDIA CUDA and Apple Silicon Metal and the operational tradeoffs of each.

A practitioner talk from an enterprise platform engineering team deploying on-prem AI inference at scale.
