---
id: -0vo77JkaJU
title: "Day Zero on Vera Rubin: SGLang, Miles and FlashInfer | Jingfan Sun, Yang Xu | SGLang Summit 2026"
slug: day-zero-on-vera-rubin-sglang-miles-and-flashinfer-jingfan
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Jingfan Sun"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-10T22:31:42Z
video_id: -0vo77JkaJU
url: https://www.youtube.com/watch?v=-0vo77JkaJU
youtube_url: https://www.youtube.com/watch?v=-0vo77JkaJU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Day Zero on Vera Rubin: SGLang, Miles and FlashInfer | Jingfan Sun, Yang Xu | SGLang Summit 2026

**Jingfan Sun**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=-0vo77JkaJU) · [Conference site](https://www.lmsys.org/)

## Description

Jingfan Sun and Yang Xu explain how FlashInfer kernels changed for NVIDIA’s Vera Rubin architecture. Three examples cover different limits on performance: a matrix multiply during prefill, expert weights streamed from HBM during decode, and a recurrent operation split across two locality domains. They close with a different constraint for reinforcement learning: keeping rollout and training numerically consistent.

Chapters
00:00 Bringing FlashInfer to Vera Rubin
00:58 Which capabilities landed in each release
03:39 MXFP8 matrix multiplication for prefill
06:01 Streaming expert weights during decode
07:15 GDN decode across locality domains
09:45 Two approaches to stable reinforcement learning
10:49 Bitwise consistency across rollout and training
12:48 Validating kernels in Miles

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
