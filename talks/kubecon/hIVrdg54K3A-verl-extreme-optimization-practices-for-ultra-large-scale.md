---
id: hIVrdg54K3A
title: "VeRL: Extreme Optimization Practices for Ultra-Large-Scale MoE Models - Carson Wu"
slug: verl-extreme-optimization-practices-for-ultra-large-scale
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Carson Wu"]
channel: "PyTorch Foundation"
duration_min: 31
published_at: 2026-09-24T20:35:06Z
video_id: hIVrdg54K3A
url: https://www.youtube.com/watch?v=hIVrdg54K3A
youtube_url: https://www.youtube.com/watch?v=hIVrdg54K3A
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: false
---

# VeRL: Extreme Optimization Practices for Ultra-Large-Scale MoE Models - Carson Wu

**Carson Wu**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=hIVrdg54K3A) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Several leading internet companies (including ByteDance, JD.com, etc.) have built core RL training infrastructure based on veRL to support AI businesses. However, in practical deployment, rapid integration of new models, long-sequence training performance, and training stability remain key challenges.

This talk will introduce the latest technology and engineering practices of the veRL framework. You will learn:

1. We have introduced expert parallelism and sequence parallelism partitioning strategies on top of PyTorch's native FSDP solution.
2. Systematic optimizations for long-sequence training performance:
- Asynchronous RL
- Speculative inference acceleration
- Extreme performance training with low precision
3. Training stability:
Training collapse has long plagued the industry. After sustained and systematic efforts, we have finally achieved full alignment between training and inference.
