---
id: TvG9iBXNqI8
title: "Beyond Collectives: Building Fused... - Ke Wen, Natalia Gimelshein & Kapil Sharma"
slug: beyond-collectives-building-fused-ke-wen-natalia-gimelshein
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ke Wen"]
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-11-12T15:41:31Z
video_id: TvG9iBXNqI8
url: https://www.youtube.com/watch?v=TvG9iBXNqI8
youtube_url: https://www.youtube.com/watch?v=TvG9iBXNqI8
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Beyond Collectives: Building Fused... - Ke Wen, Natalia Gimelshein & Kapil Sharma

**Ke Wen**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=TvG9iBXNqI8) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Beyond Collectives: Building Fused Compute-Communication Kernels with PyTorch Symmetric Memory - Ke Wen, Natalia Gimelshein & Kapil Sharma

Collective ops gave PyTorch portable distributed training, but they draw a hard line between compute and communication: a collective is a black box compute waits on. PyTorch Symmetric Memory erases that line, giving every rank a direct window into its peers' GPU memory so communication becomes something a kernel does inline. A practical tour across five themes:

- Compute–communication fusion: pushing partial results to a peer from inside a kernel, hiding communication behind compute.
- Flexible patterns: one-sided puts/gets and torch.distributed.TokenSwitch, supporting expert-parallel MoE with autograd for free.
- DSL support: binding low-level NCCL device primitives into a CUDA DSL (cute-DSL).
- Profiling & CUDA Graph: new device-side APIs that make fused communication observable, plus CUDA Graph capture for production loops.
- Community adoption: where Symmetric Memory is landing today.

Attendees leave understanding the programming model and when fusing communication beats a collective. Assumes PyTorch distributed basics; deep CUDA not required.
