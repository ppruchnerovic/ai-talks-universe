---
id: Ttl7sUaLw6g
title: "Turning Fragmented GPU Clusters Into One Elastic Compute Pool - ChongKang Tan, Ant Group"
slug: turning-fragmented-gpu-clusters-into-one-elastic-compute
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 33
published_at: 2026-09-24T20:35:02Z
video_id: Ttl7sUaLw6g
url: https://www.youtube.com/watch?v=Ttl7sUaLw6g
youtube_url: https://www.youtube.com/watch?v=Ttl7sUaLw6g
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Turning Fragmented GPU Clusters Into One Elastic Compute Pool - ChongKang Tan, Ant Group

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `33 min`

[Watch the recording](https://www.youtube.com/watch?v=Ttl7sUaLw6g) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

As AI infrastructure evolves, fragmented GPU clusters and bursty AI workloads make large-scale multi-cluster operations increasingly difficult.
In this talk, we share how we built an Elastic Compute Pool that federates fragmented GPU capacity across clusters into a unified global scheduling domain.
While Kubernetes Dynamic Resource Allocation (DRA) and Kueue provide a strong foundation for AI scheduling, we found critical gaps in applying them to global-scale GPU pools—particularly around application-level topology awareness, failover-aware placement, and cross-cluster resource modeling.
We will dive into how we extended DRA to address these limitations and how we unified the orchestration of training and inference workloads across hundred-thousand-GPU-scale infrastructure.
Attendees will learn the architectural tradeoffs, scheduler and resource management extensions, and operational lessons required to make Kubernetes federation practical for AI-native compute platforms.
