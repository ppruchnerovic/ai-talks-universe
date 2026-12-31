---
id: hkHxIhqjUdE
title: "Training Through Failures: How Meta Keeps 100k-GPU Jobs Alive With Open-Sou... - T. Rice & A. Afzali"
slug: training-through-failures-how-meta-keeps-100k-gpu-jobs
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["T. Rice", "A. Afzali"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-09-24T20:35:07Z
video_id: hkHxIhqjUdE
url: https://www.youtube.com/watch?v=hkHxIhqjUdE
youtube_url: https://www.youtube.com/watch?v=hkHxIhqjUdE
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Training Through Failures: How Meta Keeps 100k-GPU Jobs Alive With Open-Sou... - T. Rice & A. Afzali

**T. Rice, A. Afzali**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=hkHxIhqjUdE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

GPU failures at scale are not exceptions — they are scheduled events. At Meta, training jobs spanning tens of thousands of GPUs encounter hardware faults daily, yet training continues without missing a step. In this talk, we discuss open-source tools that make this possible.

We introduce the fault tolerance APIs in torchcomms, covering NCCL, MCCL and Gloo backends. MCCL is Meta's production fault tolerance collective communication library and we will deep dive into its design and fault tolerance capabilities. We also show how torchcomms uses NCCL's new primitives — ncclShrink, ncclGrow, and ncclCommRevoke — to gracefully shrink or grow communicator membership  without deadlocking the cluster.

We'll cover novel checkpointing approaches — including checkpoint-to-peer-memory and checkpoint-to-local-disk — using torchstore as one example of how fast RDMA transfers between GPU peers can replace slow distributed filesystem writes and enable live recovery.
