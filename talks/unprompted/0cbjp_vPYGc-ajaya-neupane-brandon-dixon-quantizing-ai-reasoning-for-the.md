---
id: 0cbjp_vPYGc
title: "Ajaya Neupane & Brandon Dixon - Quantizing AI Reasoning for the Endpoint | [un]prompted 2, 2026"
slug: ajaya-neupane-brandon-dixon-quantizing-ai-reasoning-for-the
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Ajaya Neupane", "Brandon Dixon"]
channel: "unprompted"
duration_min: 28
published_at: 2026-11-24T20:05:30Z
video_id: 0cbjp_vPYGc
url: https://www.youtube.com/watch?v=0cbjp_vPYGc
youtube_url: https://www.youtube.com/watch?v=0cbjp_vPYGc
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Ajaya Neupane & Brandon Dixon - Quantizing AI Reasoning for the Endpoint | [un]prompted 2, 2026

**Ajaya Neupane, Brandon Dixon**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=0cbjp_vPYGc) · [Conference site](https://unpromptedcon.org/)

## Description

Ajaya Neupane, AI & Security, Ent AI & Brandon Dixon, CTO & Co-Founder, Ent AI, speak at [un]prompted 2, 2026 on: Half the Model Never Multiplies: Quantizing a Reasoner for the Endpoint.

A data-loss classifier that phones home has to transmit the secret in order to ask whether it is one. So ours runs on the endpoint: one quantized open-weight base, and a harness serving several agents off it. Gemma-4 E2B keeps half its parameters in a lookup table read one row per token and never multiplied, so error there is additive noise rather than error compounded through a matmul chain. Three builds carrying that table at F16, Q8_0 and Q3_K_S all score 34 of 40 and fail on the same six items; the compute path meanwhile falls 39 of 40 to 34 between Q4 and Q3. So we spend bits where they multiply: 3.2 GB uniform becomes 2.1 GB. Serving flags take memory 1,137 MiB to 125 - 9.1x, at no throughput cost. Three jobs ride those bytes, same weights, different prompt: classify sensitive data at 51 ms a call; compact raw activity into a chronological narrative; score risk against that narrative, the user's role and peer baseline. We will explain how we made it work.
