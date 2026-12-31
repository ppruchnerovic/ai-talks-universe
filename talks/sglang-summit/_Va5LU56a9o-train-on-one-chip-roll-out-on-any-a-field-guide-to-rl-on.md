---
id: _Va5LU56a9o
title: "Train on One Chip, Roll Out on Any: A Field Guide to RL on Heterogeneous Hardware | Yağız Çalık"
slug: train-on-one-chip-roll-out-on-any-a-field-guide-to-rl-on
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 12
published_at: 2026-12-10T22:29:03Z
video_id: _Va5LU56a9o
url: https://www.youtube.com/watch?v=_Va5LU56a9o
youtube_url: https://www.youtube.com/watch?v=_Va5LU56a9o
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Train on One Chip, Roll Out on Any: A Field Guide to RL on Heterogeneous Hardware | Yağız Çalık

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=_Va5LU56a9o) · [Conference site](https://www.lmsys.org/)

## Description

Can NVIDIA and AMD GPUs generate rollouts for the same training run? Yağız Çalık tests this with Miles and SGLang. He separates the cost of synchronizing a LoRA adapter from the cost of producing enough trajectories to keep the trainer busy. The mixed-fleet results explain why sending equal numbers of requests to engines with unequal capacity can leave a queue running overnight.

Chapters
00:00 One trainer with different rollout hardware
02:48 The agreement between the trainer and rollout engine
04:16 What LoRA changes about weight transfers
05:38 Comparing network and hardware configurations
07:20 When one rollout node falls behind
08:02 A run across four chip types and two vendors
09:14 Routing by capacity across unequal engines
10:14 Next steps for speed-aware routing

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
