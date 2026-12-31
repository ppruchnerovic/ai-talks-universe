---
id: FcJKLVFvjMY
title: "TorchTPU: Running PyTorch Natively on Google TPUs - Claudio Basile"
slug: torchtpu-running-pytorch-natively-on-google-tpus-claudio
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Claudio Basile"]
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-11-12T15:40:18Z
video_id: FcJKLVFvjMY
url: https://www.youtube.com/watch?v=FcJKLVFvjMY
youtube_url: https://www.youtube.com/watch?v=FcJKLVFvjMY
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# TorchTPU: Running PyTorch Natively on Google TPUs - Claudio Basile

**Claudio Basile**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=FcJKLVFvjMY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

TorchTPU: Running PyTorch Natively on Google TPUs - Claudio Basile

TPUs are the cornerstone of Google’s AI leadership and a high-performance compute pillar for Google Cloud Platform (GCP) users, yet until now their access has been limited to JAX. Enter TorchTPU, which bridges this gap, offering a high-performance, native PyTorch backend to bring TPU benefits to the PyTorch community without compromising usability.
TorchTPU foundation is an Eager-first stack supporting PyTorch idioms natively. It utilizes an ATen-to-StableHLO lowering path and "DeferAndFuse" execution to maximize hardware utilization via automated op fusion. For massive-scale workloads, our XLA stack enables compute-communication overlap through SparseCore, while bounded dynamism eliminates recompilation overhead from dynamic shapes. This architecture integrates seamlessly with standard frameworks like vLLM for serving and TorchTitan for training.
Proven through production-scale engagements with private preview partners, TorchTPU delivers a competitive advantage across training and inference. These field-validated successes underscore the stack’s readiness for the broader ecosystem as we transition to an open-source model with an upcoming public GitHub repository release.
