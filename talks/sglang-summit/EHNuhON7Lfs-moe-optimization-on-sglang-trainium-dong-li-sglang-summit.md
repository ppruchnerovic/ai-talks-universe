---
id: EHNuhON7Lfs
title: "MoE Optimization on SGLang-Trainium | Dong Li | SGLang Summit 2026"
slug: moe-optimization-on-sglang-trainium-dong-li-sglang-summit
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 18
published_at: 2026-12-10T22:30:54Z
video_id: EHNuhON7Lfs
url: https://www.youtube.com/watch?v=EHNuhON7Lfs
youtube_url: https://www.youtube.com/watch?v=EHNuhON7Lfs
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# MoE Optimization on SGLang-Trainium | Dong Li | SGLang Summit 2026

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=EHNuhON7Lfs) · [Conference site](https://www.lmsys.org/)

## Description

Dong Li shows how Yotta Labs adapted SGLang’s mixture-of-experts serving path to AWS Trainium. Replicating the KV cache across ranks leaves less room for requests, so the team separated attention and expert parallelism. Li traces a decode step to show where paged attention, expert selection, and fewer device programs save time, then compares measurements from Trainium2 and Trainium3.

Chapters
00:00 MoE serving on AWS Trainium
03:30 Separating attention and expert parallelism
05:24 Turning replicated KV memory into serving capacity
07:58 Paged attention and adaptive expert execution
09:42 Choosing how many experts to run
11:52 Reducing overhead in the decode step
14:56 Trainium2 and Trainium3 measurements
16:02 Next models and HiCache integration

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
