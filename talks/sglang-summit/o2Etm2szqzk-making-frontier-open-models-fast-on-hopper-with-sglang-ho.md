---
id: o2Etm2szqzk
title: "Making Frontier Open Models Fast on Hopper with SGLang | Ho-Ren (Jack) Chuang | SGLang Summit 2026"
slug: making-frontier-open-models-fast-on-hopper-with-sglang-ho
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-10T22:31:12Z
video_id: o2Etm2szqzk
url: https://www.youtube.com/watch?v=o2Etm2szqzk
youtube_url: https://www.youtube.com/watch?v=o2Etm2szqzk
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Making Frontier Open Models Fast on Hopper with SGLang | Ho-Ren (Jack) Chuang | SGLang Summit 2026

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=o2Etm2szqzk) · [Conference site](https://www.lmsys.org/)

## Description

For teams already serving on Hopper, a new model often arrives with its fastest kernels tuned for a newer GPU. Ho-Ren (Jack) Chuang explains how ByteDance approached that gap in SGLang. He follows a request through separate prefill and decode pools, shows where cached prefixes avoid work, and describes how elastic expert parallelism helps a serving fleet keep running after a GPU failure.

Chapters
00:00 Serving open models on Hopper
01:35 Why Hopper remains in service
03:09 Where new-model support falls behind
05:04 Splitting prefill and decode
07:31 Reusing cached prefixes
10:15 Speeding up the prefill work that remains
12:15 Reducing bandwidth pressure during decode
13:44 Keeping service available after a GPU fails

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
