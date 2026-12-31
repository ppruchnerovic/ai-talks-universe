---
id: 4Av-ev3y_CM
title: "Serving Reflection Beam in SGLang | Kaixing Wu | SGLang Summit 2026"
slug: serving-reflection-beam-in-sglang-kaixing-wu-sglang-summit
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Kaixing Wu"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-09T18:33:15Z
video_id: 4Av-ev3y_CM
url: https://www.youtube.com/watch?v=4Av-ev3y_CM
youtube_url: https://www.youtube.com/watch?v=4Av-ev3y_CM
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Serving Reflection Beam in SGLang | Kaixing Wu | SGLang Summit 2026

**Kaixing Wu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=4Av-ev3y_CM) · [Conference site](https://www.lmsys.org/)

## Description

Beam uses a mixture of experts and two kinds of attention. Kaixing Wu of Reflection AI explains why a fixed split of KV-cache memory wastes space when request lengths vary, and shows how a shared pool changes the number of long requests the same GPUs can serve.

He compares tensor parallelism with data-parallel attention and expert parallelism at different loads, then presents an experimental mixed-precision KV cache that uses NVFP4 for the global attention layers.

Chapters
00:00 Beam’s hybrid attention and mixture of experts
00:48 Day-zero serving support in SGLang
02:06 Why a fixed KV-cache split wastes memory
03:10 Long-context capacity under load
05:00 Two ways to partition a layer
06:08 How the best option changes with load
07:22 Testing a mixed NVFP4 and FP8 KV cache
11:14 Moving per-block scales with the cache

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
