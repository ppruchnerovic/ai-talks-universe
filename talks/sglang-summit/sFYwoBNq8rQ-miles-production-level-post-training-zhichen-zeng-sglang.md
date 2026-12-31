---
id: sFYwoBNq8rQ
title: "Miles: Production-Level Post-Training | Zhichen Zeng | SGLang Summit 2026"
slug: miles-production-level-post-training-zhichen-zeng-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhichen Zeng"]
channel: "LMSYS Org Official"
duration_min: 19
published_at: 2026-12-10T22:29:21Z
video_id: sFYwoBNq8rQ
url: https://www.youtube.com/watch?v=sFYwoBNq8rQ
youtube_url: https://www.youtube.com/watch?v=sFYwoBNq8rQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Miles: Production-Level Post-Training | Zhichen Zeng | SGLang Summit 2026

**Zhichen Zeng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=sFYwoBNq8rQ) · [Conference site](https://www.lmsys.org/)

## Description

Zhichen Zeng follows one reinforcement learning run through Miles, from an agent’s first request to the next model-weight update. He shows how session affinity reuses KV cache across turns and how rollout workers can scale and recover separately from training. Examples with different chips, LoRA adapters, and image and video rewards illustrate where training and rollout can disagree and how Miles handles it.

Chapters
00:00 The Miles reinforcement learning loop
02:06 Choosing an environment or bringing an agent harness
04:46 Reusing cached history across agent turns
06:06 Synchronizing weights and managing worker groups
08:38 Decoupling asynchronous rollouts from training
09:46 Model, training backend, and hardware support
12:06 Recovering from failure and correcting numerical mismatch
17:02 Multi-LoRA and multimodal workloads

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
