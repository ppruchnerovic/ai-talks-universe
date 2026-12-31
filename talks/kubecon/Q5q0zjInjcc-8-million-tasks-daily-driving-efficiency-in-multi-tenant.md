---
id: Q5q0zjInjcc
title: "8 Million Tasks Daily: Driving Efficiency in Multi-Tenant Data Platforms at Ho... - J. Sun & S. Tian"
slug: 8-million-tasks-daily-driving-efficiency-in-multi-tenant
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["J. Sun", "S. Tian"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-09-24T20:35:43Z
video_id: Q5q0zjInjcc
url: https://www.youtube.com/watch?v=Q5q0zjInjcc
youtube_url: https://www.youtube.com/watch?v=Q5q0zjInjcc
tags: []
topics: ["Data engineering & MLOps", "Multimodal, vision, speech & robotics"]
transcript: false
---

# 8 Million Tasks Daily: Driving Efficiency in Multi-Tenant Data Platforms at Ho... - J. Sun & S. Tian

**J. Sun, S. Tian**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=Q5q0zjInjcc) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

As autonomous driving shifts to end-to-end models, Horizon Robotics faces unprecedented scale. Thousands of concurrent, sub-minute workflows pushed infrastructure to its limits, where traditional orchestration and "Informer Choke" caused severe instability and resource waste.
We re-architected our platform to handle 8 million daily tasks, saving 1,000+ CPU nodes. We will dive into:
1. Orchestration Re-engineering: Replacing per-workflow agents with a centralized Argo Workflows Agent Service. This "Agentless" approach cut infrastructure costs by 2.4M CNY/month and saved 1,000+ CPU nodes.
2. Scheduling & State Optimization: Overcoming Informer bottlenecks by refactoring metadata, reducing VolcanoJob size by 30%, and slashing sync latency from 4 minutes to 10 seconds.
3. Stability & Multi-Tenancy: Leveraging Kueue and Volcano to implement elastic quotas and resolve preemption conflicts, ensuring system stability in large-scale multi-tenant environments.
