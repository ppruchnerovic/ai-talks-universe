---
id: wXcCKxYbgsY
title: "Introducing NCCL Extensions: Communication Patterns for... - Sreeram Potluri & Artem Polyakov"
slug: introducing-nccl-extensions-communication-patterns-for
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Sreeram Potluri", "Artem Polyakov"]
channel: "PyTorch Foundation"
duration_min: 23
published_at: 2026-11-12T15:43:26Z
video_id: wXcCKxYbgsY
url: https://www.youtube.com/watch?v=wXcCKxYbgsY
youtube_url: https://www.youtube.com/watch?v=wXcCKxYbgsY
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Introducing NCCL Extensions: Communication Patterns for... - Sreeram Potluri & Artem Polyakov

**Sreeram Potluri, Artem Polyakov**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=wXcCKxYbgsY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Introducing NCCL Extensions: Communication Patterns for Modern AI  - Sreeram Potluri & Artem Polyakov

Sparse MoE, disaggregated inference, and RL weight rollout require communication patterns that collective libraries were never designed for. NCCL domain extensions are NCCL's answer: a family of specialized libraries built on NCCL's Device APIs --designed for customization, kernel fusion, and rapid prototyping of emerging communication patterns -- while inheriting NCCL's topology awareness and transport stack.

We debut two extensions. NCCL-EP brings MoE dispatch and combine natively into NCCL: a single, automatically tuned API spanning latency-optimized inference decode and throughput-optimized training, bringing GPU-initiated RDMA and NVLink to MoE workloads out of the box. NCCL-M2N enables zero-copy resharding between disjoint device meshes -- moving weight snapshots from trainers to inference replicas for RL rollout with no CPU staging.

We walk through the design rationale, API, and performance results. Together, these extensions signal a new direction: NCCL as a platform for the real and diverse communication demands of modern AI, not just a collective library.
