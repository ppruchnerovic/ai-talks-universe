---
id: 25-T55UHv54
title: "DRA + Kueue + HAMi + vLLM: A Production Architecture for... Mengxuan Li & Yuchen Fama"
slug: dra-kueue-hami-vllm-a-production-architecture-for-mengxuan
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 27
published_at: 2026-11-20T01:39:41Z
video_id: 25-T55UHv54
url: https://www.youtube.com/watch?v=25-T55UHv54
youtube_url: https://www.youtube.com/watch?v=25-T55UHv54
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# DRA + Kueue + HAMi + vLLM: A Production Architecture for... Mengxuan Li & Yuchen Fama

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=25-T55UHv54) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

DRA + Kueue + HAMi + vLLM: A Production Architecture for Scheduler-Agnostic GPU Sharing - Mengxuan Li, Dynamia.ai & Yuchen Fama, Red Hat

GPU sharing in Kubernetes remains solved-in-theory, painful-in-practice. Time-slicing and MIG require pre-carved templates. HAMi and Volcano deliver dynamic slicing — but bundle their own schedulers, making adoption a non-starter in clusters already running custom scheduling stacks.
Dynamic Resource Allocation (DRA) breaks this deadlock. Scheduler-agnostic by design, it layers fine-grained runtime device partitioning on top of any scheduler. No ripping out existing infrastructure.
This talk delivers a live production reference — not a whitepaper, including:
1. A working DRA + Kueue + HAMi webhook + vLLM deployment, with llm-d handling distributed LLM inference routing on top
2. What scheduler-agnostic GPU slicing actually buys you when the workload is LLM inference at scale
3. How to overcome the obstacles when using DRA in production: such as lack of monitoring, and needs API change when allocating GPUs.
