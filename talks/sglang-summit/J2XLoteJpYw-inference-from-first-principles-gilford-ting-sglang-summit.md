---
id: J2XLoteJpYw
title: "Inference from First Principles | Gilford Ting | SGLang Summit 2026"
slug: inference-from-first-principles-gilford-ting-sglang-summit
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Gilford Ting"]
channel: "LMSYS Org Official"
duration_min: 48
published_at: 2026-12-10T22:45:46Z
video_id: J2XLoteJpYw
url: https://www.youtube.com/watch?v=J2XLoteJpYw
youtube_url: https://www.youtube.com/watch?v=J2XLoteJpYw
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Inference from First Principles | Gilford Ting | SGLang Summit 2026

**Gilford Ting**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `48 min`

[Watch the recording](https://www.youtube.com/watch?v=J2XLoteJpYw) · [Conference site](https://www.lmsys.org/)

## Description

Gilford Ting builds a first-principles model for serving coding agents. Starting with their repeated prompts, he shows how a small gap in cache hit rate can multiply the amount of prefill work. He then works through the arithmetic intensity of attention and matrix multiplication to explain when batching, prefill/decode disaggregation, and sharding across GPUs pay off.

Chapters
00:00 Why serving coding agents changes inference
05:20 Modern model architectures and workloads
08:36 Utilization, throughput, and latency
09:22 Cache hit rates in agentic coding
12:18 Building a larger KV cache
15:46 Arithmetic intensity from first principles
19:14 The math for prefill and speculative verification
21:41 Multi-head, grouped-query, and latent attention
24:44 When separating prefill and decode helps
29:14 External prompts versus self-generated tokens
34:26 Expert parallelism and MoE routing
35:48 Tensor-parallel and data-parallel attention
40:37 Balancing requests across attention workers
43:03 GPU interconnects and bandwidth
45:08 Putting the serving system together

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
