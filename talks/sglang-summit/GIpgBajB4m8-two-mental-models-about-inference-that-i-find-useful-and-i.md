---
id: GIpgBajB4m8
title: "Two Mental Models About Inference that I Find Useful and I Hope You Do Too | Horace He"
slug: two-mental-models-about-inference-that-i-find-useful-and-i
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Horace He"]
channel: "LMSYS Org Official"
duration_min: 17
published_at: 2026-12-10T22:28:48Z
video_id: GIpgBajB4m8
url: https://www.youtube.com/watch?v=GIpgBajB4m8
youtube_url: https://www.youtube.com/watch?v=GIpgBajB4m8
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Two Mental Models About Inference that I Find Useful and I Hope You Do Too | Horace He

**Horace He**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=GIpgBajB4m8) · [Conference site](https://www.lmsys.org/)

## Description

When should prefill and decode run on separate engines? How wide should expert parallelism be? Horace He of Thinking Machines Lab works through both questions with small examples. In the first, he counts where four engines spend their time. In the second, he looks at how much GPU memory holds model weights versus KV cache to estimate when adding more ranks stops helping throughput.

Chapters
00:00 Simplifying inference decisions
03:16 When to separate prefill and decode
04:34 Accounting for time across four engines
08:20 How the answer changes for ultra-fast serving
10:40 What happens when prefill and decode share a batch
13:48 Choosing the width of expert parallelism
15:46 Estimating the payoff from GPU memory use

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
