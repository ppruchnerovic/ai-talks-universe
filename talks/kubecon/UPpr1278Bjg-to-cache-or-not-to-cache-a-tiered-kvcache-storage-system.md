---
id: UPpr1278Bjg
title: "To Cache or Not To Cache? a Tiered KVCache Storage System for Agent ... - J. Zhang, W. Cong & y. bai"
slug: to-cache-or-not-to-cache-a-tiered-kvcache-storage-system
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["J. Zhang"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-09-24T20:35:02Z
video_id: UPpr1278Bjg
url: https://www.youtube.com/watch?v=UPpr1278Bjg
youtube_url: https://www.youtube.com/watch?v=UPpr1278Bjg
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# To Cache or Not To Cache? a Tiered KVCache Storage System for Agent ... - J. Zhang, W. Cong & y. bai

**J. Zhang**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=UPpr1278Bjg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Abstract:
KVCache reuse is a critical lever for reducing inference costs, with scenarios like OpenClaw and Code Agents achieving reuse rates exceeding 90%. While existing KVCache storage systems prioritize transmission throughput, they often overlook lifecycle management—specifically eviction and tiering policies—leaving the storage potential underutilized.

In this talk, we will dive deep into Unified Cache Manager's (UCM) lifecycle management framework, highlighting how heuristic-based dynamic access and eviction policies optimize cache utilization and further drive down inference costs.

The presentation contens:
1. Workload Analysis: Data characteristics and retention patterns across OpenClaw, Code Agents, and general chat sessions.
2. Predictive Modeling: Modeling capacity requirements and retention windows across diverse scenarios, models, and hardware architectures.
3. Policy Implementation: heuristic-driven retention polices and performance gains.
