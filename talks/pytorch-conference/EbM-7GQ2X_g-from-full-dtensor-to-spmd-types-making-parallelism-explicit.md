---
id: EbM-7GQ2X_g
title: "From Full DTensor to spmd_types: Making Parallelism Explicit... - Chien-Chin Huang & Pian Pawakapan"
slug: from-full-dtensor-to-spmd-types-making-parallelism-explicit
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:43:50Z
video_id: EbM-7GQ2X_g
url: https://www.youtube.com/watch?v=EbM-7GQ2X_g
youtube_url: https://www.youtube.com/watch?v=EbM-7GQ2X_g
tags: []
topics: []
transcript: false
---

# From Full DTensor to spmd_types: Making Parallelism Explicit... - Chien-Chin Huang & Pian Pawakapan

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=EbM-7GQ2X_g) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

From Full DTensor to spmd_types: Making Parallelism Explicit in TorchTitan - Chien-Chin Huang & Pian Pawakapan

Writing parallelism code is hard. TorchTitan adopted DTensor to ease the pain, but not everywhere: a tensor might be a plain local tensor or a DTensor sharded on some axes, and code could not tell which. Worse, the sharding layout and pending gradient reductions were implicit, so bugs followed.

We wanted full SPMD: every tensor has one clear distributed meaning, from a per-model sharding config and one parallelize() call.

Our first version made every tensor a DTensor on all axes, with local_map for the gaps. This removed the ambiguity, but DTensor inserts collectives implicitly that power users want to control, needs side-channels for gradient sharding, and adds dispatch overhead.

The final solution we are adopting is spmd_types, a lightweight type system with zero runtime overhead. Collectives are explicit, returning control to power users. Backward follows from forward, so gradient sharding and communication are predictable. It has two modes: global SPMD, where sharding is part of the type and checked across ranks, and local SPMD, where we drop to per-rank compute when the global view fails and the type gives the backward. We share the design, integration, and what we learned.
