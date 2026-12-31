---
id: toA4KKpXIkw
title: "FlexShard: Pluggable Sharding Placements for Matrix Optimizers and B... W. Feng, A. Sinha & A. Zhang"
slug: flexshard-pluggable-sharding-placements-for-matrix
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 20
published_at: 2026-11-12T15:41:28Z
video_id: toA4KKpXIkw
url: https://www.youtube.com/watch?v=toA4KKpXIkw
youtube_url: https://www.youtube.com/watch?v=toA4KKpXIkw
tags: []
topics: []
transcript: false
---

# FlexShard: Pluggable Sharding Placements for Matrix Optimizers and B... W. Feng, A. Sinha & A. Zhang

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=toA4KKpXIkw) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

FlexShard: Pluggable Sharding Placements for Matrix Optimizers and Block-wise Quantization - Wei Feng & Anshul Sinha & Ailing Zhang, Meta

FSDP1, FSDP2, and newer variants often differ mainly in sharding strategy, yet each has historically reimplemented the same runtime machinery: unshard/reshard hooks, collective scheduling, buffer management, and gradient reduction.

This talk introduces FlexShard, a prototype PyTorch abstraction that decouples parameter sharding from this runtime via a small Placement contract, where each Placement owns not just its layout but its collective lifecycle.

FlexShard provides FlatShard, row/column-wise Shard, Owned, and RaggedShard on one torch.compile-traceable runtime. Two novel use cases become possible that FSDP can't express:

(1) optimizer-aware sharding for matrix optimizers like Muon — an Owned placement keeps each matrix whole on one rank, enabling communication-free Newton-Schulz on full parameters;

(2) quantization-aligned sharding for block-wise FP8 all-gather — a tile-aligned RaggedShard quantizes before the gather, moving half the bytes. The same tile-aligned recipe can potentially be extended to FP4."
