---
id: NWi-_5E1i4E
title: "Speculative Decoding in Production: Choosing Between EAGLE and DFlash | Nicholas Liu"
slug: speculative-decoding-in-production-choosing-between-eagle
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Nicholas Liu"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-10T22:30:27Z
video_id: NWi-_5E1i4E
url: https://www.youtube.com/watch?v=NWi-_5E1i4E
youtube_url: https://www.youtube.com/watch?v=NWi-_5E1i4E
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Speculative Decoding in Production: Choosing Between EAGLE and DFlash | Nicholas Liu

**Nicholas Liu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=NWi-_5E1i4E) · [Conference site](https://www.lmsys.org/)

## Description

A fast draft model can still slow down an inference service if verifying its guesses costs too much. Nicholas Liu of Decagon compares DFlash2’s chain of proposals with EAGLE-4’s tree, then shows how their relative performance changes with concurrency. The measurements give a way to choose a drafter for a latency-sensitive voice agent.

Chapters
00:00 Why Decagon self-hosts models for voice agents
02:40 How speculative verification accepts tokens
04:17 Memory-bound decode and compute-bound verification
06:09 DFlash2 and EAGLE-4 draft architectures
06:57 Verifying a chain versus a tree
08:15 How draft and verification costs affect speedup
09:37 Measured results across concurrency levels
10:56 Where tree verification could help DFlash2

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
