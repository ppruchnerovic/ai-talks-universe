---
id: 46ddQs1qvaM
title: "From HiCache to Agentic KV Infrastructure | Wei Zhang | SGLang Summit 2026"
slug: from-hicache-to-agentic-kv-infrastructure-wei-zhang-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Wei Zhang"]
channel: "LMSYS Org Official"
duration_min: 18
published_at: 2026-12-08T17:39:39Z
video_id: 46ddQs1qvaM
url: https://www.youtube.com/watch?v=46ddQs1qvaM
youtube_url: https://www.youtube.com/watch?v=46ddQs1qvaM
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# From HiCache to Agentic KV Infrastructure | Wei Zhang | SGLang Summit 2026

**Wei Zhang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=46ddQs1qvaM) · [Conference site](https://www.lmsys.org/)

## Description

Wei Zhang explains how SGLang decides whether a cached prefix is worth restoring as requests move across memory tiers and serving workers. He walks through HiCache, HiSparse and the unified radix cache, then shows how Alibaba connects them to Tair KVCache and tests serving policies for Bailian.

Full agenda title: From HiCache to Agentic KV Infrastructure: Evolving SGLang’s Hierarchical Memory and Unified Caching at Production Scale

Chapters
00:00 KV cache as inference infrastructure
03:16 Five stages of SGLang KV caching
05:30 One reuse path across three tiers
07:26 How HiSparse frees decode memory
09:06 Separating prefix identity from reuse
10:46 Restoring KV in parallel and disaggregated serving
12:08 HiCache and Tair KVCache at Alibaba
14:14 Testing production policies with HiSim
15:38 Next steps for agentic KV

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.
