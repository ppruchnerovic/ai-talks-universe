---
id: P2YrYSpE18Q
title: "Beyond Defaults: How Baseten Builds Production-Grade Speed and Stability on Top of SGLang"
slug: beyond-defaults-how-baseten-builds-production-grade-speed
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 22
published_at: 2026-12-10T22:30:35Z
video_id: P2YrYSpE18Q
url: https://www.youtube.com/watch?v=P2YrYSpE18Q
youtube_url: https://www.youtube.com/watch?v=P2YrYSpE18Q
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond Defaults: How Baseten Builds Production-Grade Speed and Stability on Top of SGLang

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=P2YrYSpE18Q) · [Conference site](https://www.lmsys.org/)

## Description

At Baseten, one cluster had eight network interfaces and sent almost all its KV traffic through two. Another passed ordinary network checks while KV transfers failed. Pankaj Gupta traces these incidents through a disaggregated SGLang deployment and explains the changes they prompted, from GPU-aware interface selection to decode-side backpressure. He closes with shared CPU cache and the communication costs of wide expert parallelism.

Chapters
00:00 The network in a production inference service
02:50 Why Baseten separates prefill and decode
05:14 Four incidents in RDMA KV transfer
07:58 Congestion and misleading health checks
11:16 Turning incident fixes into Baseten Transfer
12:50 Host staging and GPU memory headroom
14:32 Feeding decode pressure back to prefill
16:56 Sharing a KV cache in CPU memory
18:50 Wide expert parallelism and communication costs

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
