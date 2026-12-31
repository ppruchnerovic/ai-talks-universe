---
id: 3O1MewPx8oA
title: "One Workload to Rule Them All: Workload Aware Scheduling for... Andrey Velichkevich, Apple"
slug: one-workload-to-rule-them-all-workload-aware-scheduling-for
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 34
published_at: 2026-11-20T20:06:05Z
video_id: 3O1MewPx8oA
url: https://www.youtube.com/watch?v=3O1MewPx8oA
youtube_url: https://www.youtube.com/watch?v=3O1MewPx8oA
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# One Workload to Rule Them All: Workload Aware Scheduling for... Andrey Velichkevich, Apple

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `34 min`

[Watch the recording](https://www.youtube.com/watch?v=3O1MewPx8oA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

One Workload to Rule Them All: Workload Aware Scheduling for Distributed AI Training on Kubernetes - Andrey Velichkevich, Apple

Distributed AI training fails fast: if a single GPU pod in a multi-node job cannot schedule, accelerators sit idle or the workload fails with collective-op timeouts. To compensate, the ecosystem evolved many external schedulers, including Kueue, Volcano, and KAI, each forcing controllers to pick a side.

Kubernetes 1.36 changes this. The new Workload and PodGroup APIs (KEP-4671) introduce scheduler-native primitives for gang-scheduling, topology-aware placement, and coordinated use of high-bandwidth interconnects such as IMEX. TrainJob, JobSet, and LeaderWorkerSet are converging on these APIs.

This session covers Kubeflow Trainer’s adoption (KEP-3015): why TrainJob owns Workload composition and how its plugin architecture enables advanced scheduling features. Attendees will see a demo of multi-node fine-tuning on modern accelerators, how the Workload API unifies a fragmented ecosystem, and how to adopt it in their own controllers.
