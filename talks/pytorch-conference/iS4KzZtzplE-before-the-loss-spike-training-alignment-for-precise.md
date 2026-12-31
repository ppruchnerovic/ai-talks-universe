---
id: iS4KzZtzplE
title: "Before the Loss Spike: Training Alignment for Precise PyTorch Debugging at Scale - Ziming Zhou"
slug: before-the-loss-spike-training-alignment-for-precise
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ziming Zhou"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:41:28Z
video_id: iS4KzZtzplE
url: https://www.youtube.com/watch?v=iS4KzZtzplE
youtube_url: https://www.youtube.com/watch?v=iS4KzZtzplE
tags: []
topics: ["Governance, ethics & regulation", "Training, fine-tuning & model building"]
transcript: false
---

# Before the Loss Spike: Training Alignment for Precise PyTorch Debugging at Scale - Ziming Zhou

**Ziming Zhou**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=iS4KzZtzplE) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Before the Loss Spike: Training Alignment for Precise PyTorch Debugging at Scale - Ziming Zhou

Large-scale PyTorch training often fails in the most frustrating way: a tiny bug corrupts a few values, nothing obviously breaks, and only much later the run starts to drift. Loss curves tell you something changed. They rarely tell you where it first went wrong.

In practice, engineers often debug by comparing a suspect run against a known-good reference: the same checkpoint, the same seed, or a version before a stack change. But loss curves and gradient norms are still too coarse to pinpoint.

This talk introduces training alignment: a way to systematically compare two supposedly equivalent training runs and recover the longest prefix where they still compute the same tensors. The first mismatch becomes a precise debugging pivot. In OpGuard, we realize this with bitwise alignment at semantic operator boundaries, turning debugging from guesswork into finding the first wrong tensor.

I’ll show how this works in real production PyTorch systems with fused kernels, distributed collectives, async streams, graph capture, etc. With lightweight tensor fingerprints and schedule-tolerant trace alignment, we can localize semantic drift far more precisely than loss or gradient monitoring.
