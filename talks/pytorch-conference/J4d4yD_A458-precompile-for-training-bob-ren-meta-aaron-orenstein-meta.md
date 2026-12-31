---
id: J4d4yD_A458
title: "Precompile for Training - Bob Ren, Meta & Aaron Orenstein, Meta, Inc"
slug: precompile-for-training-bob-ren-meta-aaron-orenstein-meta
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Bob Ren"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:41:28Z
video_id: J4d4yD_A458
url: https://www.youtube.com/watch?v=J4d4yD_A458
youtube_url: https://www.youtube.com/watch?v=J4d4yD_A458
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Precompile for Training - Bob Ren, Meta & Aaron Orenstein, Meta, Inc

**Bob Ren**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=J4d4yD_A458) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Precompile for Training - Bob Ren, Meta & Aaron Orenstein, Meta, Inc

Distributed training systems today often compile the same model independently on every GPU rank. At small scale this is mostly an inconvenience. At large scale it becomes a major operational cost: thousands of GPUs can remain idle while identical compilation work is repeated across the cluster.

Beyond startup overhead, per-rank compilation introduces deeper systems challenges:

* Different ranks can make slightly different compiler decisions even when executing the same SPMD program, leading to NCCL hangs and job failures.
* Large training jobs waste substantial cluster capacity performing redundant compilation work across thousands of GPUs at runtime.
* Independent autotuning can choose different kernels on different ranks, creating numerical inconsistencies and making debugging and reproducibility much harder.

This talk introduces Precompile for Training, a new abstraction for compiling distributed SPMD programs once and reusing the resulting artifact across all ranks. If every rank shares the same compiled graph artifact, compilation can move ahead of GPU allocation while guaranteeing identical execution and kernel selection across the cluster."
