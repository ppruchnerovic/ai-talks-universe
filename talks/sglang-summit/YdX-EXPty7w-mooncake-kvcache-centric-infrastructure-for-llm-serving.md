---
id: YdX-EXPty7w
title: "Mooncake: KVCache-Centric Infrastructure for LLM Serving | Shangming Cai | SGLang Summit 2026"
slug: mooncake-kvcache-centric-infrastructure-for-llm-serving
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Shangming Cai"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-10T22:40:05Z
video_id: YdX-EXPty7w
url: https://www.youtube.com/watch?v=YdX-EXPty7w
youtube_url: https://www.youtube.com/watch?v=YdX-EXPty7w
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Mooncake: KVCache-Centric Infrastructure for LLM Serving | Shangming Cai | SGLang Summit 2026

**Shangming Cai**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=YdX-EXPty7w) · [Conference site](https://www.lmsys.org/)

## Description

When prefill and decode run on separate machines, the serving system has to move KV-cache data quickly and decide where to keep it. Shangming Cai traces that path through Mooncake’s Transfer Engine and distributed store, then explains their roles in SGLang disaggregation and HiCache. He closes with changes in Mooncake 0.3.14, including faster transfers, a Rust store, and collectives that can recover from failed ranks.

Chapters
00:00 Mooncake and the serving platform behind Kimi
03:12 The Transfer Engine’s zero-copy API
04:48 The distributed KV-cache store
06:28 Prefill/decode transfers and the HiCache L3 tier
11:40 Faster same-host and remote transfers
13:04 Store-RS, memory pooling, and storage tiers
14:24 Elastic collectives and accelerator support

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
