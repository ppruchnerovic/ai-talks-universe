---
id: BoD6qzq91W8
title: "Prefill Here, Decode There: Disaggregating Inference Across Datacenters and Hardware Classes"
slug: prefill-here-decode-there-disaggregating-inference-across
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 23
published_at: 2026-12-08T17:33:58Z
video_id: BoD6qzq91W8
url: https://www.youtube.com/watch?v=BoD6qzq91W8
youtube_url: https://www.youtube.com/watch?v=BoD6qzq91W8
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Prefill Here, Decode There: Disaggregating Inference Across Datacenters and Hardware Classes

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=BoD6qzq91W8) · [Conference site](https://www.lmsys.org/)

## Description

Can prefill run in one data center and decode in another? Matt Murphy works through the compute, memory and network tradeoffs. He follows a request across two clusters, showing when to bind a decode worker, whether to push or pull the KV cache, and how much cached state actually needs to cross the WAN.

Chapters
00:00 Separating prefill and decode across clusters
00:58 When capacity and demand sit in different places
03:40 How many KV bytes must cross the network?
05:52 The lifecycle of a request
09:39 Pushing versus pulling the KV cache
11:09 Sending only the blocks decode needs
14:39 Crossing the wide-area network
17:37 Compression and tail latency
19:13 Audience questions

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.
