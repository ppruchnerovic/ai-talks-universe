---
id: 3rouhm0g3uo
title: "Beyond Model Sharding: Atomic Scheduling and Disaggregated LLM Serving With ... - K. Yan & C. Zicong"
slug: beyond-model-sharding-atomic-scheduling-and-disaggregated
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["K. Yan", "C. Zicong"]
channel: "PyTorch Foundation"
duration_min: 39
published_at: 2026-09-24T20:36:36Z
video_id: 3rouhm0g3uo
url: https://www.youtube.com/watch?v=3rouhm0g3uo
youtube_url: https://www.youtube.com/watch?v=3rouhm0g3uo
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond Model Sharding: Atomic Scheduling and Disaggregated LLM Serving With ... - K. Yan & C. Zicong

**K. Yan, C. Zicong**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `39 min`

[Watch the recording](https://www.youtube.com/watch?v=3rouhm0g3uo) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

LLM serving on Kubernetes is moving beyond model sharding. In production, one inference replica may be a coordinated group of pods across nodes, GPUs, and network topology. If only part of the group is scheduled, accelerators can be reserved without serving traffic. With disaggregated prefill and decode, rollout, scaling, and placement mismatches can also hurt latency and GPU utilization.
LeaderWorkerSet provides a Kubernetes-native API for managing a group of pods as one workload unit for multi-host inference. This talk focuses on two recent areas of LWS evolution: gang scheduling and DisaggregatedSet. We will show how PodGroup integration with Volcano, scheduler-plugins, and YuniKorn schedules leader and worker pods together, and how DisaggregatedSet coordinates multiple LWS resources for prefill and decode.
Attendees will learn when Deployment is no longer enough, when LWS is the right abstraction, and when multiple LWS resources should be managed as one logical service.
