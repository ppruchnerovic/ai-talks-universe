---
id: xteTyvYX4G0
title: "FSDP2 vs DeepSpeed ZeRO, Measured: Where Distributed Training Memory and Throughput... - S. Tanaka"
slug: fsdp2-vs-deepspeed-zero-measured-where-distributed-training
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["S. Tanaka"]
channel: "PyTorch Foundation"
duration_min: 18
published_at: 2026-12-14T00:14:58Z
video_id: xteTyvYX4G0
url: https://www.youtube.com/watch?v=xteTyvYX4G0
youtube_url: https://www.youtube.com/watch?v=xteTyvYX4G0
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# FSDP2 vs DeepSpeed ZeRO, Measured: Where Distributed Training Memory and Throughput... - S. Tanaka

**S. Tanaka**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=xteTyvYX4G0) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

FSDP2 vs DeepSpeed ZeRO, Measured: Where Distributed Training Memory and Throughput Actually Go - Sho Tanaka, ML/AI Engineer

Sovereign AI starts with a practical question: can you train and adapt models on infrastructure you control? This talk answers the systems half of that question — with measurements.

We added PyTorch-native FSDP2 (fully_shard) to an open benchmark harness alongside DeepSpeed ZeRO stages 0-3 and ran both under identical conditions — same 3B model, same data — on A100x4 (NVLink) and L4x4 (PCIe) Kubernetes clusters.

Three results reshape the usual advice:
- ZeRO-0 OOMs a 3B model on 40 GB GPUs; stage 1 runs it in 22 GB. Sharding is not an optimization — it is the entry ticket.
- FSDP2 delivers 1.8x the throughput of equivalent ZeRO-3 (14.9k vs 8.2k tokens/s) at lower peak memory (13.3 vs 18.2 GB).
- The interconnect decides what sharding costs: FSDP2 resharding spends 28% of GPU time inside NCCL on NVLink — 51% on PCIe.

We will also cover what the tables hide: NCCL watchdog timeouts that look like preemptions, memory fragmentation cured by one environment variable, and why ZeRO-3 beats ZeRO-2 on 24 GB GPUs but not on 40 GB.

You will leave knowing which strategy fits your model size, memory budget, and interconnect — and how to verify it with an open Apache-2.0 harness.
