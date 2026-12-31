---
id: O6BZXu2nPZc
title: "SpecForge: Training the Drafts Your Server Will Actually Serve | Mao Cheng | SGLang Summit 2026"
slug: specforge-training-the-drafts-your-server-will-actually
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Mao Cheng"]
channel: "LMSYS Org Official"
duration_min: 17
published_at: 2026-12-10T22:38:50Z
video_id: O6BZXu2nPZc
url: https://www.youtube.com/watch?v=O6BZXu2nPZc
youtube_url: https://www.youtube.com/watch?v=O6BZXu2nPZc
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# SpecForge: Training the Drafts Your Server Will Actually Serve | Mao Cheng | SGLang Summit 2026

**Mao Cheng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=O6BZXu2nPZc) · [Conference site](https://www.lmsys.org/)

## Description

An inexpensive draft model only speeds up inference if the serving engine accepts what it predicts. Mao Cheng explains how SpecForge uses the production target engine to train speculative drafts on the tokens and hidden states they will encounter at serving time. He shows how Mooncake moves tensors, how a separate control plane keeps the trainer fed, and how different draft methods fit the same runtime.

Chapters
00:00 What makes a speculative draft useful?
01:40 Three obstacles to training a draft model
03:12 Using the serving engine as the training target
05:08 Separating tensors from scheduling metadata
07:32 Moving tensors with Mooncake and batching optimizer work
10:04 Measuring trainer throughput
11:32 Choosing a draft method, architecture, and objective
15:08 Training the next draft from serving traces

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
