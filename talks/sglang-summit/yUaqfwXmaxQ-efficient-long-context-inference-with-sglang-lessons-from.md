---
id: yUaqfwXmaxQ
title: "Efficient Long-Context Inference with SGLang: Lessons from Xiaomi MiMo | Chen Zhang, Yingchun Lai"
slug: efficient-long-context-inference-with-sglang-lessons-from
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Chen Zhang"]
channel: "LMSYS Org Official"
duration_min: 22
published_at: 2026-12-08T17:39:07Z
video_id: yUaqfwXmaxQ
url: https://www.youtube.com/watch?v=yUaqfwXmaxQ
youtube_url: https://www.youtube.com/watch?v=yUaqfwXmaxQ
tags: []
topics: ["Inference, serving & GPU infra", "Prompting & context engineering"]
transcript: false
---

# Efficient Long-Context Inference with SGLang: Lessons from Xiaomi MiMo | Chen Zhang, Yingchun Lai

**Chen Zhang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=yUaqfwXmaxQ) · [Conference site](https://www.lmsys.org/)

## Description

Yingchun Lai and Chen Zhang explain how Xiaomi serves MiMo requests with long conversation histories. They follow KV state from sliding-window attention through local and fleet-wide caches, then show how staging it in host memory and scheduling by uncached work changes what the decode GPUs can handle.

Chapters
00:00 Long-context inference at Xiaomi MiMo
03:00 Why effective KV reuse matters
04:10 Sliding-window-aware prefix trees
07:12 Overlapping KV transfers with computation
08:30 Turning the fleet into a KV store
11:10 Managing draft and target KV windows
13:52 Avoiding early reservations on decode GPUs
17:42 Scheduling by context and uncached input
19:56 How HySparse2 shares KV

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.
