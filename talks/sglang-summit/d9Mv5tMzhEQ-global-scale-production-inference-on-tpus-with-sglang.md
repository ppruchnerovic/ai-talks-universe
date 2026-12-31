---
id: d9Mv5tMzhEQ
title: "Global Scale Production Inference on TPUs with SGLang-TorchTPU | Qi Zhou, Wangyuan Zhang"
slug: global-scale-production-inference-on-tpus-with-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Qi Zhou"]
channel: "LMSYS Org Official"
duration_min: 30
published_at: 2026-12-10T22:38:33Z
video_id: d9Mv5tMzhEQ
url: https://www.youtube.com/watch?v=d9Mv5tMzhEQ
youtube_url: https://www.youtube.com/watch?v=d9Mv5tMzhEQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Global Scale Production Inference on TPUs with SGLang-TorchTPU | Qi Zhou, Wangyuan Zhang

**Qi Zhou**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=d9Mv5tMzhEQ) · [Conference site](https://www.lmsys.org/)

## Description

Qi Zhou and Wangyuan Zhang explain how Google runs SGLang inference on TPUs and what they learned deploying disaggregated prefill and decode with Meta. They trace the path from a PyTorch model through TorchTPU to KV-cache transfer, then walk through production problems such as static-shape compilation, rank synchronization, cold starts, and transfers that race with cache offloading.

Chapters
00:00 Google’s TPU inference stack
03:40 Inside a TPU and an Ironwood superpod
06:16 TPU backends for PyTorch and JAX
10:24 How SGLang schedules work on TorchTPU
13:08 Moving KV data between prefill and decode
14:52 A deployment with Meta and lessons in static shapes
19:20 Rank synchronization, startup, and health checks
23:40 Overlapping transfers and caching prefixes on decode
25:56 Transfer races and failure testing

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
