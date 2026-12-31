---
id: o0dyVFt0alY
title: "Don’t Over-Buy HBM, Tier It! (Why XPUs Need External Memory Hierarchy) | Nikita Lazarev"
slug: dont-over-buy-hbm-tier-it-why-xpus-need-external-memory
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Nikita Lazarev"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-09T18:33:52Z
video_id: o0dyVFt0alY
url: https://www.youtube.com/watch?v=o0dyVFt0alY
youtube_url: https://www.youtube.com/watch?v=o0dyVFt0alY
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Don’t Over-Buy HBM, Tier It! (Why XPUs Need External Memory Hierarchy) | Nikita Lazarev

**Nikita Lazarev**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=o0dyVFt0alY) · [Conference site](https://www.lmsys.org/)

## Description

What if a GPU kept only the hottest parts of its KV cache in high-bandwidth memory? Nikita Lazarev of Netpreme uses sparse attention and SGLang HiSparse to explore this question. He shows how a high-capacity external tier changes which tokens stay close to the GPU and which ones have to move.

His prototype comparisons separate the value of extra capacity from the value of a faster link. He also discusses the software that would make tiering practical, from GPU-initiated transfers to prefix-cache prefetching.

Chapters
00:00 Why scaling HBM is difficult
02:58 How models adapt to memory limits
04:20 Adding an external memory tier
05:32 Sparse attention and the KV cache
07:08 How SGLang HiSparse selects cached entries
08:26 Comparing capacity and bandwidth
10:22 Data movement in a tiered system
11:56 Software primitives for HBM tiering

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
