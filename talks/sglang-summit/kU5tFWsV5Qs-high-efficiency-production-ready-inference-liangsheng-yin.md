---
id: kU5tFWsV5Qs
title: "High-Efficiency, Production-Ready Inference | Liangsheng Yin | SGLang Summit 2026"
slug: high-efficiency-production-ready-inference-liangsheng-yin
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Liangsheng Yin"]
channel: "LMSYS Org Official"
duration_min: 17
published_at: 2026-12-04T05:26:26Z
video_id: kU5tFWsV5Qs
url: https://www.youtube.com/watch?v=kU5tFWsV5Qs
youtube_url: https://www.youtube.com/watch?v=kU5tFWsV5Qs
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# High-Efficiency, Production-Ready Inference | Liangsheng Yin | SGLang Summit 2026

**Liangsheng Yin**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=kU5tFWsV5Qs) · [Conference site](https://www.lmsys.org/)

## Description

When two requests share the same prompt, what can an inference engine reuse? Liangsheng Yin of RadixArk traces that question from the original RadixAttention prefix cache to SGLang 1.0’s unified radix tree, which coordinates full attention, sliding-window attention, and recurrent state in hybrid models.

Yin shows how SGLang prepares the next batch while the GPU runs the current one, why breakable CUDA graphs help with prefill, and how speculative decoding verifies multiple candidate tokens in a single pass. He closes with how HiCache and HiSparse manage long contexts and how an opt-in unified memory pool lets hybrid models use space that would otherwise sit idle.

Chapters
00:00 From repeated prompts to RadixAttention
01:43 Scaling out with HiCache, speculative decoding, and disaggregation
03:52 What comes together in SGLang 1.0
04:56 Overlapping CPU scheduling, GPU work, and cache transfers
06:47 CUDA graphs for decode and breakable graphs for prefill
08:38 Rust hot paths in the radix tree and frontend
09:53 Sharing prefixes across hybrid attention layers
12:35 Speculative decoding with EAGLE, DFlash, and confidence scores
14:43 Disaggregated serving and parallelism
15:20 HiCache and HiSparse for long contexts
15:41 Unified Memory for hybrid models

Recorded on Day 1 of SGLang Summit 2026, November 12, in the RadixAttention Room at Fort Mason in San Francisco.

Slides

Summit agenda
