---
id: s8iVl8zx8dk
title: "When GPUs Become NUMA Nodes: Challenges Running Kubernetes... Kevin Klues & Balbir Singh, NVIDIA"
slug: when-gpus-become-numa-nodes-challenges-running-kubernetes
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:09:12Z
video_id: s8iVl8zx8dk
url: https://www.youtube.com/watch?v=s8iVl8zx8dk
youtube_url: https://www.youtube.com/watch?v=s8iVl8zx8dk
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# When GPUs Become NUMA Nodes: Challenges Running Kubernetes... Kevin Klues & Balbir Singh, NVIDIA

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=s8iVl8zx8dk) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

When GPUs Become NUMA Nodes: Challenges Running Kubernetes with Memory-Coherent Hardware - Kevin Klues & Balbir Singh, NVIDIA

When NVIDIA released drivers for the GB200 and GB300, it changed the way GPU memory was exposed to the system. Both GPU and CPU memory now appeared as standard NUMA nodes, unified in a single coherent address space accessible to any application. This model was extremely powerful — but it also broke Kubernetes in ways nobody anticipated: CPU-only pods silently consumed GPU memory, pod memory limits began firing on CUDA allocations, and pods that should have been queued under memory pressure scheduled and crashed instead.

Adapting Kubernetes quickly proved too complex. Instead, a new model called Coherent Driver-based Memory Management (CDMM) was introduced, returning control of GPU memory to the underlying driver and hiding it from the OS. While CDMM closed the most critical gaps in Kubernetes, some lingering issues remain.

In this talk we'll walk through the initial set of failures, the path to CDMM, and the patches still needed to run Kubernetes reliably on memory-coherent hardware.
