---
id: MODUbCmtxZY
title: "Making SGLang More Resource-Efficient: Explorations from Tencent TACO | Xibo Sun"
slug: making-sglang-more-resource-efficient-explorations-from
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Xibo Sun"]
channel: "LMSYS Org Official"
duration_min: 19
published_at: 2026-12-10T22:29:39Z
video_id: MODUbCmtxZY
url: https://www.youtube.com/watch?v=MODUbCmtxZY
youtube_url: https://www.youtube.com/watch?v=MODUbCmtxZY
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Making SGLang More Resource-Efficient: Explorations from Tencent TACO | Xibo Sun

**Xibo Sun**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=MODUbCmtxZY) · [Conference site](https://www.lmsys.org/)

## Description

Xibo Sun presents four changes Tencent TACO explored to make better use of inference memory and compute. Sharding the attention work alone can still leave a copy of the KV cache on every rank. Sun starts with that duplication, then looks at when a decode worker should take on prefill, how workers can share cached prefixes in DRAM, and what interface SGLang needs between compute and storage.

Chapters
00:00 Four resource bottlenecks in serving
01:44 Why context parallelism can still replicate KV
02:36 Fully sharded context parallelism
05:34 Matching prefill and decode capacity to traffic
06:30 Running selected prefill work on a decode worker
08:42 Protecting decode latency with feedback
10:12 FlexKV and a shared DRAM pool
13:42 Tracking KV copies across memory tiers
15:36 A common interface for engines and backends

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
