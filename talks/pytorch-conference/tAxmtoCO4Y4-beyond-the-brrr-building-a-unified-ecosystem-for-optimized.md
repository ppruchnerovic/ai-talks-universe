---
id: tAxmtoCO4Y4
title: "Beyond the Brrr: Building a Unified Ecosystem for Optimized Kernels - Ben Burtenshaw"
slug: beyond-the-brrr-building-a-unified-ecosystem-for-optimized
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ben Burtenshaw"]
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-11-12T15:41:31Z
video_id: tAxmtoCO4Y4
url: https://www.youtube.com/watch?v=tAxmtoCO4Y4
youtube_url: https://www.youtube.com/watch?v=tAxmtoCO4Y4
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond the Brrr: Building a Unified Ecosystem for Optimized Kernels - Ben Burtenshaw

**Ben Burtenshaw**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=tAxmtoCO4Y4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Beyond the Brrr: Building a Unified Ecosystem for Optimized Kernels - Ben Burtenshaw

Modern deep learning models are hitting a performance wall. While GPUs offer teraflops of compute, generic operators often utilize only 20-30% of available performance. Custom kernels—the low-level functions executing operations like matrix multiplication—can unlock this potential, but traditionally require managing CUDA toolchains, device-specific code, and complex build systems.

This talk bridges low-level optimization with high-level Python productivity. We'll explore why kernel optimization matters for real workloads, dissect the friction points that make custom kernels difficult to maintain, and introduce Hugging Face's new Kernels library—a solution that makes discovering and using optimized kernels as simple as loading model checkpoints.

Attendees will learn to identify performance bottlenecks in their models, swap generic operations for optimized kernels without writing CUDA, and leverage the Transformers integration that's already delivering 2-5x speedups in production. We'll demonstrate practical examples and discuss the architectural patterns that enable seamless hardware portability.
