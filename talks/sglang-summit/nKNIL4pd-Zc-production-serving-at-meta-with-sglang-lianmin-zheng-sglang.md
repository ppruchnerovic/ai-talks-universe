---
id: nKNIL4pd-Zc
title: "Production Serving at Meta with SGLang | Lianmin Zheng | SGLang Summit 2026"
slug: production-serving-at-meta-with-sglang-lianmin-zheng-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Lianmin Zheng"]
channel: "LMSYS Org Official"
duration_min: 20
published_at: 2026-12-03T21:15:19Z
video_id: nKNIL4pd-Zc
url: https://www.youtube.com/watch?v=nKNIL4pd-Zc
youtube_url: https://www.youtube.com/watch?v=nKNIL4pd-Zc
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Production Serving at Meta with SGLang | Lianmin Zheng | SGLang Summit 2026

**Lianmin Zheng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=nKNIL4pd-Zc) · [Conference site](https://www.lmsys.org/)

## Description

Lianmin Zheng explains how Meta adapted SGLang for production serving across Muse and Meta’s family of apps. He walks through runtime checks for KV-cache isolation, invalid activations and weight corruption, followed by performance work on megakernels and Rust components.

The talk shows how reusing CUDA graphs and loading weights from peer engines speed up startup, why Meta uses HiCache’s buffer mode, and how routing, network transfers and storage fit into the serving stack. He also covers bringing production-tested improvements back to open source.

Chapters
00:00 Meta’s production serving stack
02:57 Why Meta chose SGLang
04:52 Request isolation and KV-cache correctness
07:40 Checking activations and model weights
10:32 Megakernels for throughput and latency
12:18 Moving CPU bottlenecks to Rust
13:52 Fast startup with CUDA graphs and peer weights
15:47 HiCache buffer mode
17:11 Routing, network and storage integration
18:30 Bringing production improvements to open source

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
