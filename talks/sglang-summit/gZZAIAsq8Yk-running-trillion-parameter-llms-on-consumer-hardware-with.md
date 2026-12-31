---
id: gZZAIAsq8Yk
title: "Running Trillion Parameter LLMs on Consumer Hardware with SSD | Zili Meng | SGLang Summit 2026"
slug: running-trillion-parameter-llms-on-consumer-hardware-with
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zili Meng"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-09T18:33:59Z
video_id: gZZAIAsq8Yk
url: https://www.youtube.com/watch?v=gZZAIAsq8Yk
youtube_url: https://www.youtube.com/watch?v=gZZAIAsq8Yk
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Running Trillion Parameter LLMs on Consumer Hardware with SSD | Zili Meng | SGLang Summit 2026

**Zili Meng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=gZZAIAsq8Yk) · [Conference site](https://www.lmsys.org/)

## Description

Can a consumer GPU run a mixture-of-experts model whose weights far exceed both RAM and VRAM? Zili Meng of WiCi Technologies explains how InferSSD keeps routed experts on SSD while leaving attention, shared layers, and the KV cache in memory. The challenge is getting each selected expert to the processor on time.

Meng follows a cache miss from the model file through a host buffer to the GPU, compares read policies for prefill and decode, and presents an SSD benchmark on a single RTX 5090.

Chapters
00:00 Fitting frontier models on consumer hardware
03:10 Trading VRAM capacity for SSD capacity
04:08 The bandwidth gap
05:46 How InferSSD places weights and KV data
08:50 Indexing experts directly from GGUF
10:18 Reading missing experts into the cache
11:54 Scheduling reads for prefill and decode
12:28 Benchmarking on a single RTX 5090
14:50 Scaling across more drives

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
