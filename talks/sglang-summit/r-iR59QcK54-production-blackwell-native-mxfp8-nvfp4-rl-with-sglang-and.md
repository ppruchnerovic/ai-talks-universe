---
id: r-iR59QcK54
title: "Production Blackwell-Native MXFP8 & NVFP4 RL with SGLang and Miles | Ziang Li | SGLang Summit 2026"
slug: production-blackwell-native-mxfp8-nvfp4-rl-with-sglang-and
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 19
published_at: 2026-12-10T22:30:18Z
video_id: r-iR59QcK54
url: https://www.youtube.com/watch?v=r-iR59QcK54
youtube_url: https://www.youtube.com/watch?v=r-iR59QcK54
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Production Blackwell-Native MXFP8 & NVFP4 RL with SGLang and Miles | Ziang Li | SGLang Summit 2026

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=r-iR59QcK54) · [Conference site](https://www.lmsys.org/)

## Description

Ziang Li of humans& explains why quantization that works for pretraining can still destabilize reinforcement learning. He compares Blackwell’s MXFP8 and NVFP4 formats, then follows numerical differences from rollout sampling into the backward pass. Experiments with scaling, rounding, and per-layer precision show how the team chose different recipes for prefill-heavy and decode-heavy workloads.

Chapters
00:00 Compute and data flow in the RL stack
04:06 Why low-precision RL differs from pretraining
04:58 MXFP8 and NVFP4 on Blackwell
07:08 Revisiting NVFP4 scaling for reinforcement learning
09:20 How 4over6 changes rounding and rollout mismatch
10:32 A weight-only recipe for decode-heavy workloads
11:28 Gradient stability and dequantized backward passes
14:08 Optimizer choice and gradient spikes
16:02 Selecting precision layer by layer
17:52 Open-source recipes in Miles

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
