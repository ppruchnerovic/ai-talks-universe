---
id: QcUmahBp9lE
title: "Matt Suiche - Weightless: Abliteration Without the Weights | [un]prompted 2, 2026"
slug: matt-suiche-weightless-abliteration-without-the-weights-un
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Matt Suiche"]
channel: "unprompted"
duration_min: 25
published_at: 2026-11-24T20:06:35Z
video_id: QcUmahBp9lE
url: https://www.youtube.com/watch?v=QcUmahBp9lE
youtube_url: https://www.youtube.com/watch?v=QcUmahBp9lE
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Matt Suiche - Weightless: Abliteration Without the Weights | [un]prompted 2, 2026

**Matt Suiche**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=QcUmahBp9lE) · [Conference site](https://unpromptedcon.org/)

## Description

Matt Suiche, Tolmo, speaks at [un]prompted 2, 2026 on: Weightless: Abliteration Without the Weights.

Abliterating an open-weight model normally means editing and redistributing tens or hundreds of gigabytes of weights.
Weightless takes a different approach: extract the behavioral direction and apply it at inference time, leaving the base checkpoint byte-identical. I’ll show how projective activation steering can suppress refusal using compact GLP artifacts (for example, a 478 KB vector for DeepSeek V4 Flash) and how the same intervention can be expressed as a rank-1 LoRA on compatible dense architectures. The underlying runtime method is not limited to dense models: it also applies to mixture-of-experts architectures such as GLM, where activation-space intervention is the more natural deployment mechanism.
We’ll cover real measurements across DeepSeek, Qwen, and GLM models on DGX Spark, including refusal reduction, capability and benign-behavior gates, quantization behavior, deployment constraints, and the cases where steering breaks.
