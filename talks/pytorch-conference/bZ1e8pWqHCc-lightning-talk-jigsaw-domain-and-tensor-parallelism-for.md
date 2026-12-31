---
id: bZ1e8pWqHCc
title: "Lightning Talk: Jigsaw: Domain and Tensor Parallelism for High-Resolution Inp... Deifilia Kieckhefen"
slug: lightning-talk-jigsaw-domain-and-tensor-parallelism-for
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-04-20T20:22:24Z
video_id: bZ1e8pWqHCc
url: https://www.youtube.com/watch?v=bZ1e8pWqHCc
youtube_url: https://www.youtube.com/watch?v=bZ1e8pWqHCc
tags: []
topics: ["Classic ML & data science", "Training, fine-tuning & model building"]
transcript: false
---

# Lightning Talk: Jigsaw: Domain and Tensor Parallelism for High-Resolution Inp... Deifilia Kieckhefen

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=bZ1e8pWqHCc) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightning Talk: Jigsaw: Domain and Tensor Parallelism for High-Resolution Input Training - Deifilia Kieckhefen, Karlsruhe Institute of Technology

Distributed neural network training frameworks typically optimize for specific architectures while minimizing communication overhead. Transformer layers can be efficiently parallelized, but other operations such as convolutions often remain inefficient. This creates bottlenecks for complex model architectures.

Moreover, existing tensor parallelism strategies typically replicate input data across all processes, creating redundant I/O that scales poorly with input size. In applications with heavy I/O demands-weather forecasting, medical imaging, or video processing-unsharded input data creates additional data-loading bottlenecks that could benefit from parallelization.

Jigsaw is a PyTorch library that shards both model weights and input data across parallel processes. It maintains a PyTorch-like interface while parallelizing activations, convolutions, linear layers, and attention through a distributed matrix multiplication backend. We demonstrate the usability of Jigsaw across a wide range of model architectures and shows performance when scaling multi-billion-parameter models sharded across up to 8 processes and compares the scalability to DDP, FSDP, and Megatron-LM approaches.
