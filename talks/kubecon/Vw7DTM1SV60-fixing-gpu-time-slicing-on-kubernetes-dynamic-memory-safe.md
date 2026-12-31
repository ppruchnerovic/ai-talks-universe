---
id: Vw7DTM1SV60
title: "Fixing GPU Time-Slicing on Kubernetes: Dynamic, Memory-Safe Sharing for AI... Julien Semaan, Kubex"
slug: fixing-gpu-time-slicing-on-kubernetes-dynamic-memory-safe
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 21
published_at: 2026-11-20T19:59:00Z
video_id: Vw7DTM1SV60
url: https://www.youtube.com/watch?v=Vw7DTM1SV60
youtube_url: https://www.youtube.com/watch?v=Vw7DTM1SV60
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Fixing GPU Time-Slicing on Kubernetes: Dynamic, Memory-Safe Sharing for AI... Julien Semaan, Kubex

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=Vw7DTM1SV60) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Fixing GPU Time-Slicing on Kubernetes: Dynamic, Memory-Safe Sharing for AI Inference - Julien Semaan, Kubex

Time-slicing is often the only viable way to share GPUs on commodity hardware or in cloud environments where MIG and MPS are unavailable. In practice, Kubernetes time-slicing relies on static configuration and does not constrain GPU memory, leading to noisy neighbors, unpredictable performance, and OOM failures in inference workloads.

This session shows how to close that gap by combining memory-aware controls with smarter pod placement. Using KAI for GPU-aware scheduling and HAMi for per-workload memory limit enforcement, we demonstrate how to prevent memory overcommit, stabilize performance, and safely share GPUs across inference workloads. Under the hood, Kyverno mutates pod specs to inject KAI and HAMi configuration on inference pods that should share GPUs.

This talk shows how to get safe, OOM-free GPU sharing on standard Kubernetes clusters without hardware upgrades. Just dynamic scheduling and enforced memory limits that work with the GPUs you already have.
