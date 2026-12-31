---
id: UsxvN6dVePM
title: "HiFloat: Democratizing Ultra-Low Precision Training and Inference in... - Yun Zhao & Haonan Zhang"
slug: hifloat-democratizing-ultra-low-precision-training-and
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yun Zhao", "Haonan Zhang"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:43:26Z
video_id: UsxvN6dVePM
url: https://www.youtube.com/watch?v=UsxvN6dVePM
youtube_url: https://www.youtube.com/watch?v=UsxvN6dVePM
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# HiFloat: Democratizing Ultra-Low Precision Training and Inference in... - Yun Zhao & Haonan Zhang

**Yun Zhao, Haonan Zhang**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=UsxvN6dVePM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

HiFloat: Democratizing Ultra-Low Precision Training and Inference in PyTorch Ecosystems - Yun Zhao & Haonan Zhang

Standard FP8 formats suffer from frequent gradient overflows and a heavy reliance on complex Delayed Scaling, leading to training instabilities in large-scale PyTorch workflows. This session introduces HiFloat8 and HiFloat4 — an innovative family of tapered precision formats natively designed to match the distribution of neural network weights and gradients. By eliminating aggressive scaling factors, HiFloat enables stable model training and aggressive quantization.
We will demonstrate how we deeply integrated HiFloat into the PyTorch ecosystem, leveraging PyTorch custom ops, Triton-based kernels, and torch.compile for seamless acceleration. Attendees will see live demonstrations of HiFloat-accelerated LLM workflows within DeepSpeed and vLLM on current-gen GPUs. We analyze real-world benchmarks showing that HiF8 achieves final loss parity with FP16 while delivering a 1.5x–1.7x GEMM speedup. Finally, we will outline the open-source PyTorch API roadmap for HiFloat, encouraging community collaboration for next-generation hardware alignment.
