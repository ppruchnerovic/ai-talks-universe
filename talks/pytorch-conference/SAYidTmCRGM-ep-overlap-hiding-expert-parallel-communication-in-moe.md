---
id: SAYidTmCRGM
title: "EP-Overlap: Hiding Expert-Parallel Communication in MoE... - Sanket Jayant Purandare & Syed Ahmed"
slug: ep-overlap-hiding-expert-parallel-communication-in-moe
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Sanket Jayant Purandare", "Syed Ahmed"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:40:18Z
video_id: SAYidTmCRGM
url: https://www.youtube.com/watch?v=SAYidTmCRGM
youtube_url: https://www.youtube.com/watch?v=SAYidTmCRGM
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# EP-Overlap: Hiding Expert-Parallel Communication in MoE... - Sanket Jayant Purandare & Syed Ahmed

**Sanket Jayant Purandare, Syed Ahmed**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=SAYidTmCRGM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

EP-Overlap: Hiding Expert-Parallel Communication in MoE Training - Sanket Jayant Purandare & Syed Ahmed

MoE training stalls 35-60% of every step on expert-parallel all-to-all comms, and MoE's dynamically sized activations force worst-case activation memory at every layer: O(worst_case x L).

EP-Overlap hides EP comm latency by splitting each MoE layer into independent slices and overlapping one slice's token exchange with any available compute (experts, activation recompute, weight-gradient math), forward-with-forward and backward-with-backward. Under PP it also overlaps forward with backward across microbatches, where no splitting is needed. It works under FSDP and PP across all PP phases with any schedule, not just DualPipe, running as graph passes in TorchTitan's GraphTrainer, composing with GraphPP, needing no model changes, and matching eager numerics bitwise.

The same machinery hides a second cost: page stashing, which compacts a layer's worst-case activations into a page stash, cutting activation memory to O(worst_case + actual bytes used). Its stash traffic is hidden the same way, making the savings near-free.

On DeepSeek-V3 we hide 76-86% of EP comm, giving ~1.3x throughput and +4% absolute MFU, a lower bound that sync-free routing (Hybrid-EP) and CUDA Graphs should push higher.
