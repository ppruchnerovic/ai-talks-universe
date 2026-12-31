---
id: kK7mK4eDV6g
title: "Recent Advances in HiCache | Zhiqiang Xie | SGLang Summit 2026"
slug: recent-advances-in-hicache-zhiqiang-xie-sglang-summit-2026
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhiqiang Xie"]
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-08T17:41:29Z
video_id: kK7mK4eDV6g
url: https://www.youtube.com/watch?v=kK7mK4eDV6g
youtube_url: https://www.youtube.com/watch?v=kK7mK4eDV6g
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Recent Advances in HiCache | Zhiqiang Xie | SGLang Summit 2026

**Zhiqiang Xie**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=kK7mK4eDV6g) · [Conference site](https://www.lmsys.org/)

## Description

SGLang’s HiCache can reuse KV data across GPU memory, host memory, and storage. But when host memory is scarce, a second copy of data already on the GPU leaves very little room for useful entries. Meta’s Zhiqiang Xie explains a buffer mode that uses the host to stage transfers while storage holds the cache.

Xie compares hit rates under churn, explains why reads and writes have different priorities, and shows how the same hierarchy supports distributed serving and sparse attention.

Chapters
00:00 Why agent workloads change KV-cache demand
02:46 How HiCache indexes three memory tiers
03:58 When host memory stops being a large cache
06:16 Buffer mode and staging
07:14 Prioritizing reads over writes
09:38 Supporting different KV layouts
10:44 Comparing cache hits under churn
11:24 Distributed serving and prefix reuse
12:10 HiSparse and sparse attention

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
