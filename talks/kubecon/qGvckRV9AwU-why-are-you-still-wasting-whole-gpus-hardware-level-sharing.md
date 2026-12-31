---
id: qGvckRV9AwU
title: "Why Are You Still Wasting Whole GPUs? Hardware-Level Sharing, Scheduled with... Engin Diri, Pulumi"
slug: why-are-you-still-wasting-whole-gpus-hardware-level-sharing
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T20:13:27Z
video_id: qGvckRV9AwU
url: https://www.youtube.com/watch?v=qGvckRV9AwU
youtube_url: https://www.youtube.com/watch?v=qGvckRV9AwU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Why Are You Still Wasting Whole GPUs? Hardware-Level Sharing, Scheduled with... Engin Diri, Pulumi

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=qGvckRV9AwU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Why Are You Still Wasting Whole GPUs? Hardware-Level Sharing, Scheduled with DRA - Engin Diri, Pulumi

Everyone's excited about frontier models as a service. But what if you need to run and serve them yourself, for latency, cost, or control? You end up paying for a whole GPU so one pod can use a fraction of it. The Kubernetes scheduler never knew better: one pod, one whole GPU, end of story.

Two things just changed that. Dynamic Resource Allocation went GA in Kubernetes 1.34, the biggest shift in device scheduling since 2017. The scheduler can finally see what a GPU offers, not just count cards. And NVIDIA's Multi-Instance GPU splits one card into isolated partitions. Combined, you get real, hardware-level sharing. No time-slicing hacks, actual isolation.

So we built the stack from zero: cluster, GPU operator, DRA driver, MIG partitioning, ML workloads on one GPU. It's open source, ready to lift onto your platform. I'll walk the architecture and run a live demo. You'll leave knowing when DRA + MIG beats time-slicing, how to roll it out safely, and where the gotchas hide.
