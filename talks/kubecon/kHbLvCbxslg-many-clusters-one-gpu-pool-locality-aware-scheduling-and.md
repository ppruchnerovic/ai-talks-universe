---
id: kHbLvCbxslg
title: "Many Clusters, One GPU Pool: Locality-Aware Scheduling and Data... Yiqing Wang & Adam Buran, Roblox"
slug: many-clusters-one-gpu-pool-locality-aware-scheduling-and
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:05:53Z
video_id: kHbLvCbxslg
url: https://www.youtube.com/watch?v=kHbLvCbxslg
youtube_url: https://www.youtube.com/watch?v=kHbLvCbxslg
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Many Clusters, One GPU Pool: Locality-Aware Scheduling and Data... Yiqing Wang & Adam Buran, Roblox

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=kHbLvCbxslg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Many Clusters, One GPU Pool: Locality-Aware Scheduling and Data Delivery With Kueue and Dragonfly - Yiqing Wang & Adam Buran, Roblox

Training large ML models on multi-cluster, multi-region GPU fleets is hard: GPUs sit idle on one cluster while jobs queue on another, quotas lack a global view, and datasets are repeatedly re-downloaded across regions. This end-user session shows how Roblox turns a heterogeneous fleet into one shared GPU pool using only CNCF projects. Kueue and MultiKueue provide a single submission point with cross-cluster RayJob dispatch, tiered per-team quotas (guaranteed, borrowing, opportunistic), priority preemption, and data-locality-aware routing with automatic fallback. Dragonfly, a CNCF graduated P2P system, caches datasets and checkpoints in-cluster, turning cross-region downloads into local peer reads. Together, they optimize where jobs run, who gets capacity, and how data arrives. Attendees leave with a reproducible blueprint, real operational failure modes, and lessons learned.
