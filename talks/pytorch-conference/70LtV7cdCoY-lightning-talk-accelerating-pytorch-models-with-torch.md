---
id: 70LtV7cdCoY
title: "Lightning Talk: Accelerating PyTorch Models With Torch.compile's C++ Wrapper Mode - Bin Bao, Meta"
slug: lightning-talk-accelerating-pytorch-models-with-torch
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Bin Bao"]
channel: "PyTorch Foundation"
duration_min: 14
published_at: 2026-04-20T20:21:00Z
video_id: 70LtV7cdCoY
url: https://www.youtube.com/watch?v=70LtV7cdCoY
youtube_url: https://www.youtube.com/watch?v=70LtV7cdCoY
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: false
---

# Lightning Talk: Accelerating PyTorch Models With Torch.compile's C++ Wrapper Mode - Bin Bao, Meta

**Bin Bao**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=70LtV7cdCoY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightning Talk: Accelerating PyTorch Models With Torch.compile's C++ Wrapper Mode - Bin Bao, Meta

This lightning talk introduces torch.compile's C++ wrapper mode, a powerful feature that reduces CPU overhead and significantly improves model performance. As modern GPUs become increasingly powerful and compiler optimizations make GPU kernels run faster, CPU overhead has become more visible as the bottleneck. By generating optimized C++ code instead of Python, cpp-wrapper mode directly tackles this challenge.

While CUDAGraphs can also reduce CPU overhead, it is not always applicable—especially with highly dynamic input shapes. In these scenarios, cpp-wrapper mode provides a robust alternative with significant performance gains. Benchmark results from the OSS Huggingface suite demonstrate that cpp-wrapper mode delivers a 39% speedup over default torch.compile.

Attendees will learn when and how to leverage cpp-wrapper mode to overcome CPU-bound limitations and understand how this feature fits into PyTorch's performance optimization landscape, enabling them to build faster machine learning applications.
