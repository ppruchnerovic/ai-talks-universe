---
id: 1DvV2hAhRpU
title: "Ultrafast Inference on SGL | Tri Dao, Alexander Korte | SGLang Summit 2026"
slug: ultrafast-inference-on-sgl-tri-dao-alexander-korte-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Tri Dao"]
channel: "LMSYS Org Official"
duration_min: 11
published_at: 2026-12-17T22:24:55Z
video_id: 1DvV2hAhRpU
url: https://www.youtube.com/watch?v=1DvV2hAhRpU
youtube_url: https://www.youtube.com/watch?v=1DvV2hAhRpU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Ultrafast Inference on SGL | Tri Dao, Alexander Korte | SGLang Summit 2026

**Tri Dao**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=1DvV2hAhRpU) · [Conference site](https://www.lmsys.org/)

## Description

Tri Dao and Alexander Korte explain how Baseten reduced latency for DeepSeek V4.1 Flash at batch size one on GB300 GPUs. They report about 43 microseconds per layer with a chain of smaller kernels and explain why they chose that design over a single persistent kernel. They also show how they check generated kernels for numerical accuracy and keep model-specific changes in an SGLang plugin.

Chapters
00:00 DeepSeek V4.1 Flash at batch size one on GB300
01:46 Kernel fusion, overlap and speculative decoding
02:28 Profiling bottlenecks and optimizing kernels with Claude Code
03:14 Checking numerical accuracy and stability
04:02 Model-specific optimizations in an SGLang plugin
04:43 A chain of smaller kernels versus a single megakernel
06:54 Synchronization and memory on Vera Rubin
07:50 Tetris demo with DeepSeek V4.1 Flash on VR200
08:15 Serving the model in production at Baseten
09:35 Q&A on choosing the DSpark draft model

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
