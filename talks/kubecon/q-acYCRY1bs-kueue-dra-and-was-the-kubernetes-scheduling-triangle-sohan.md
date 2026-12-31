---
id: q-acYCRY1bs
title: "Kueue, DRA, and WAS: The Kubernetes Scheduling Triangle - Sohan Kunkerkar & Michał Woźniak"
slug: kueue-dra-and-was-the-kubernetes-scheduling-triangle-sohan
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 26
published_at: 2026-11-20T01:39:49Z
video_id: q-acYCRY1bs
url: https://www.youtube.com/watch?v=q-acYCRY1bs
youtube_url: https://www.youtube.com/watch?v=q-acYCRY1bs
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Kueue, DRA, and WAS: The Kubernetes Scheduling Triangle - Sohan Kunkerkar & Michał Woźniak

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=q-acYCRY1bs) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Kueue, DRA, and WAS: The Kubernetes Scheduling Triangle - Sohan Kunkerkar, Red Hat & Michał Woźniak, Google

Modern AI workloads expose two gaps in Kubernetes scheduling. First, accelerators are no longer simple device counts: a MIG 1g.10gb slice and a 7g.80gb partition may count as “1 GPU” despite using vastly different capacity. Second, AI jobs need gang scheduling and topology-aware placement. kube-scheduler addresses these through Dynamic Resource Allocation (DRA) for accelerator modeling and Workload-Aware Scheduling (WAS) for workload-level placement. But clusters need quota and queuing, which Kueue provides.

We present Kueue’s integration with DRA, using Partitionable Devices to charge quota in units like GPU memory, not device count. MIG profiles sharing one quota pool can be charged by actual use.

Finally, we introduce scheduler-library, exposing kube-scheduler logic as compile-time building blocks for orchestrators like Kueue and Cluster Autoscaler. For Kueue, it combines scheduler-native accuracy with fast scheduling and preemption simulations for multi-tenant quota management.
