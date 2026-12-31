---
id: Qh2HfWCfmhY
title: "Accelerating PyTorch on Apple silicon - Irakli Salia & Nikita Shulga, Hugging Face"
slug: accelerating-pytorch-on-apple-silicon-irakli-salia-nikita
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["Irakli Salia", "Nikita Shulga"]
channel: "PyTorch Foundation"
duration_min: 18
published_at: 2026-12-14T00:14:37Z
video_id: Qh2HfWCfmhY
url: https://www.youtube.com/watch?v=Qh2HfWCfmhY
youtube_url: https://www.youtube.com/watch?v=Qh2HfWCfmhY
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Accelerating PyTorch on Apple silicon - Irakli Salia & Nikita Shulga, Hugging Face

**Irakli Salia, Nikita Shulga**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=Qh2HfWCfmhY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Accelerating PyTorch on Apple silicon - Irakli Salia, Open Source Machine Learning Engineer, Hugging Face & Nikita Shulga, Member of Technical Staff, TML

At the start of 2026, running models on PyTorch's MPS backend would mean working around unsupported operations, performance bottlenecks and memory growth even for small models. Since then, MPS has become much more mature platform to run the regular models on locally.

This talk goes through the progress on the backend such as, fused attention for prefill/decode workloads, Flex Attention, native Metal kernels for linear algebra operations, convolutions, porting MPS Graph to Metal kernels and memory allocator changes which fixes unexpected memory growth. I'll connect these changes to real model workloads from Hugging Face across language, image and video models, showing how improvements across the backend add up to better user experience.

We'll look at where MPS stands today, where are it's limitations compared to MLX and what are the upcoming changes we can expect for the backend in the near future.
