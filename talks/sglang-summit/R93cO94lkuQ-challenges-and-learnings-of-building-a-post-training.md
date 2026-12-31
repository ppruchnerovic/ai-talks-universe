---
id: R93cO94lkuQ
title: "Challenges and Learnings of Building a Post-Training Platform | Yiwei Song, Daniel Shen"
slug: challenges-and-learnings-of-building-a-post-training
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Yiwei Song"]
channel: "LMSYS Org Official"
duration_min: 18
published_at: 2026-12-10T22:29:57Z
video_id: R93cO94lkuQ
url: https://www.youtube.com/watch?v=R93cO94lkuQ
youtube_url: https://www.youtube.com/watch?v=R93cO94lkuQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Challenges and Learnings of Building a Post-Training Platform | Yiwei Song, Daniel Shen

**Yiwei Song**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=R93cO94lkuQ) · [Conference site](https://www.lmsys.org/)

## Description

Yiwei Song and Daniel Shen describe building Crusoe Mill, a managed post-training platform. A falling loss curve can hide a numerical bug, so the team compares the same run across parallel layouts and tests training in the format used for serving. They also show how context length, KV capacity, and LoRA overhead change which training and rollout configurations are worth deploying.

Chapters
00:00 Why Crusoe built a post-training platform
03:23 How Crusoe Mill splits client and platform work
04:39 Finding silent training accuracy bugs
07:19 Training for low-precision serving
09:56 Measuring trainer speed at different context lengths
11:44 Sizing the sampler’s KV cache and tuning LoRA
14:08 Keeping rollout and training busy asynchronously
15:28 Recovering jobs and sharing clusters

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
