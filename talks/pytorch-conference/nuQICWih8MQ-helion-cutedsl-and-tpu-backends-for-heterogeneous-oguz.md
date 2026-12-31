---
id: nuQICWih8MQ
title: "Helion: CuteDSL and TPU Backends for Heterogeneous... - Oguz Ulgen, Dunfan Lu & Jason Ansel"
slug: helion-cutedsl-and-tpu-backends-for-heterogeneous-oguz
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Oguz Ulgen"]
channel: "PyTorch Foundation"
duration_min: 27
published_at: 2026-11-12T15:41:32Z
video_id: nuQICWih8MQ
url: https://www.youtube.com/watch?v=nuQICWih8MQ
youtube_url: https://www.youtube.com/watch?v=nuQICWih8MQ
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Helion: CuteDSL and TPU Backends for Heterogeneous... - Oguz Ulgen, Dunfan Lu & Jason Ansel

**Oguz Ulgen**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=nuQICWih8MQ) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Helion: CuteDSL and TPU Backends for Heterogeneous Hardware, and Why It Suits Agents - Oguz Ulgen, Dunfan Lu & Jason Ansel

Helion is a Python DSL that raises kernel authoring above languages like CUDA and Triton: you describe a kernel at a high level, and a compiler and autotuner generate the device code. This talk introduces two new compiler backends.

The motivation is hardware heterogeneity and performance. Accelerators are diverging, and reaching state-of-the-art performance on each one normally means hand-writing kernels in that vendor's low-level language. The new backends lower a Helion kernel through CuteDSL for recent NVIDIA GPUs and through Pallas for TPUs. The same source targets different hardware without giving up that performance or rewriting per vendor.

The second half covers code generation by LLM agents. Because Helion sits above the languages it compiles to, a kernel takes fewer tokens to express and offers less surface area for mistakes, and the autotuner handles the performance tuning that agents do poorly. We cover where this holds up and where it doesn't.
