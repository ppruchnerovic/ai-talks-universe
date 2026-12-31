---
id: 9i9C5VQAf5I
title: "Designing SGLang for Many Accelerators | Alex Nails | SGLang Summit 2026"
slug: designing-sglang-for-many-accelerators-alex-nails-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Alex Nails"]
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-10T22:31:24Z
video_id: 9i9C5VQAf5I
url: https://www.youtube.com/watch?v=9i9C5VQAf5I
youtube_url: https://www.youtube.com/watch?v=9i9C5VQAf5I
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Designing SGLang for Many Accelerators | Alex Nails | SGLang Summit 2026

**Alex Nails**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=9i9C5VQAf5I) · [Conference site](https://www.lmsys.org/)

## Description

Which parts of SGLang have to change when a new accelerator arrives? Alex Nails draws the boundary between the serving loop that devices share and the hardware-specific code for memory, kernels, and execution. Examples from AMD and NVIDIA show two ways to run a decoder layer with fewer launches, and how a plugin can carry that work without maintaining a fork.

Chapters
00:00 Bringing new silicon to SGLang
01:48 Three levels of hardware integration
03:40 What the platform interface owns
05:04 Bringing up a device for prefill or decode
06:19 Registering kernels and choosing a compiler
07:45 Megakernels on AMD and NVIDIA
09:51 Replacing a fork with plugin hooks
10:56 What the hardware plugins still need

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
