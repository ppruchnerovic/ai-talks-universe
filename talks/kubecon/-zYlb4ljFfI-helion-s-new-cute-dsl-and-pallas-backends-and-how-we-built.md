---
id: -zYlb4ljFfI
title: "Helion's New CuTe DSL and Pallas Backends and How We Built Them Via Agents - Dunfan Lu & Jason Ansel"
slug: helion-s-new-cute-dsl-and-pallas-backends-and-how-we-built
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Dunfan Lu", "Jason Ansel"]
channel: "PyTorch Foundation"
duration_min: 41
published_at: 2026-09-24T20:34:59Z
video_id: -zYlb4ljFfI
url: https://www.youtube.com/watch?v=-zYlb4ljFfI
youtube_url: https://www.youtube.com/watch?v=-zYlb4ljFfI
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Helion's New CuTe DSL and Pallas Backends and How We Built Them Via Agents - Dunfan Lu & Jason Ansel

**Dunfan Lu, Jason Ansel**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `41 min`

[Watch the recording](https://www.youtube.com/watch?v=-zYlb4ljFfI) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Helion is a Python DSL that raises kernel authoring above languages like CUDA and Triton: you describe a kernel at a high level, and a compiler and autotuner generate the device code. This talk introduces two new compiler backends.

The motivation is hardware heterogeneity and performance. Accelerators are diverging, and reaching state-of-the-art performance on each one normally means hand-writing kernels in that vendor's low-level language. The new backends lower a Helion kernel through CuteDSL for recent NVIDIA GPUs and through Pallas for TPUs. The same source targets different hardware without giving up that performance or rewriting per vendor.

The second half covers code generation by LLM agents. Because Helion sits above the languages it compiles to, a kernel takes fewer tokens to express and offers less surface area for mistakes, and the autotuner handles the performance tuning that agents do poorly. We cover where this holds up and where it doesn't.
