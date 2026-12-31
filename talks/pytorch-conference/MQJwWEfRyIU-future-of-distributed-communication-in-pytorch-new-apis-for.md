---
id: MQJwWEfRyIU
title: "Future of Distributed Communication in PyTorch: New APIs for Fault... - Tristan Rice & Kapil Sharma"
slug: future-of-distributed-communication-in-pytorch-new-apis-for
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Tristan Rice", "Kapil Sharma"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:41:29Z
video_id: MQJwWEfRyIU
url: https://www.youtube.com/watch?v=MQJwWEfRyIU
youtube_url: https://www.youtube.com/watch?v=MQJwWEfRyIU
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Future of Distributed Communication in PyTorch: New APIs for Fault... - Tristan Rice & Kapil Sharma

**Tristan Rice, Kapil Sharma**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=MQJwWEfRyIU) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Future of Distributed Communication in PyTorch: New APIs for Fault Tolerance, RDMA and Extensibility - Tristan Rice & Kapil Sharma

As training scales to hundreds of thousands of GPUs across heterogeneous hardware, PyTorch's distributed communication layer needs new capabilities: fault tolerance without job restarts, direct memory access across nodes, observable collectives, and plug-and-play backend registration.

This talk walks through the new APIs hands-on:

* Fault Tolerance — torch.distributed.reconfigure() enables live process group reconfiguration after rank failures, keeping jobs running.
* Window APIs — One-sided RDMA put/get for zero-copy communication for workloads such as RL.
* Composable Hooks — Customizable logic and logging for all collectives, collective tracing, NaN detection, and more across all backends.
* Backend Extensibility — New backends ship as pip-installable wheels via entry_points, acting as first-class citizens without patching PyTorch.
* Clean Interfaces — Improved backend APIs lowering the barrier for advanced users and hardware vendors.

We've incubated these features in TorchComms and are now upstreaming them directly into torch.distributed so every user benefits with zero migration cost.
