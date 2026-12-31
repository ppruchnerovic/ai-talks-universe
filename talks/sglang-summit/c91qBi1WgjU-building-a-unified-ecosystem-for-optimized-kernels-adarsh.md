---
id: c91qBi1WgjU
title: "Building a Unified Ecosystem for Optimized Kernels | Adarsh Shirawalmath | SGLang Summit 2026"
slug: building-a-unified-ecosystem-for-optimized-kernels-adarsh
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Adarsh Shirawalmath"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-09T18:34:19Z
video_id: c91qBi1WgjU
url: https://www.youtube.com/watch?v=c91qBi1WgjU
youtube_url: https://www.youtube.com/watch?v=c91qBi1WgjU
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Building a Unified Ecosystem for Optimized Kernels | Adarsh Shirawalmath | SGLang Summit 2026

**Adarsh Shirawalmath**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=c91qBi1WgjU) · [Conference site](https://www.lmsys.org/)

## Description

A kernel can run beautifully on one GPU and still be painful to ship. Adarsh Shirawalmath of Hugging Face shows how his team builds kernels for different accelerators and PyTorch versions, tests them, and makes them available on the Hub.

He follows two integrations. SGLang can load an alternative build of FlashAttention-3, while Miles can select kernels for an RL training run. He compares the Hub build with the native wheel and the PyTorch fallback, and shows how to package dependencies for an offline cluster.

Chapters
00:00 Hugging Face kernels for SGLang and Miles
02:48 Build tools and accelerator compatibility
04:14 Inside the Nix-based kernel builder
05:48 Managing PyTorch versions and testing kernels
06:46 Loading a Hub kernel
08:26 FlashAttention-3 in SGLang
10:38 Selecting kernels for Miles
12:34 Training results and offline clusters

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
