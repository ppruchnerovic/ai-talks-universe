---
id: QEqqT6t8W6c
title: "Portable Paged Attention: From Triton to Helion - Burkhard Ringlein"
slug: portable-paged-attention-from-triton-to-helion-burkhard
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Burkhard Ringlein"]
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-11-12T15:43:26Z
video_id: QEqqT6t8W6c
url: https://www.youtube.com/watch?v=QEqqT6t8W6c
youtube_url: https://www.youtube.com/watch?v=QEqqT6t8W6c
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Portable Paged Attention: From Triton to Helion - Burkhard Ringlein

**Burkhard Ringlein**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=QEqqT6t8W6c) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Portable Paged Attention: From Triton to Helion - Burkhard Ringlein

Recently, the PyTorch team released Helion, a new domain-specific PyTorch-based language for developing high-performing, portable kernels. With extensive autotuning and broader backend support, Helion promises to advance performance portability beyond Triton.

To test this, we took on the challenge of writing one of AI's most performance-critical kernels in Helion: Paged Attention, the core of vLLM.

Building on our expertise creating the state-of-the-art portable Triton attention backend in vLLM, we developed the experimental Helion attention backend for vLLM.

In this talk, we will present the differences between paged attention in Triton and Helion, what changes to the algorithm of the kernel were necessary to achieve matching performance, and how Helion enables optimizations that were not possible with Triton. Then, we will share lessons we learned along the way and extensive benchmark results that show that Helion kernels can, in many scenarios, even outperform our optimized Triton kernels. Our early results indicate the experimental Helion attention backend can reduce the latency by up to 50% and improve the end-to-end throughput vs. Triton by up to 10%.
