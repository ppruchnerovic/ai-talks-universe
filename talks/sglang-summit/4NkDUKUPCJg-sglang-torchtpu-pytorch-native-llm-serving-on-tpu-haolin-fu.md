---
id: 4NkDUKUPCJg
title: "SGLang-TorchTPU: PyTorch-Native LLM Serving on TPU | Haolin Fu | SGLang Summit 2026"
slug: sglang-torchtpu-pytorch-native-llm-serving-on-tpu-haolin-fu
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Haolin Fu"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-10T22:30:45Z
video_id: 4NkDUKUPCJg
url: https://www.youtube.com/watch?v=4NkDUKUPCJg
youtube_url: https://www.youtube.com/watch?v=4NkDUKUPCJg
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# SGLang-TorchTPU: PyTorch-Native LLM Serving on TPU | Haolin Fu | SGLang Summit 2026

**Haolin Fu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=4NkDUKUPCJg) · [Conference site](https://www.lmsys.org/)

## Description

What changes when a PyTorch model served by SGLang runs on a TPU? Haolin Fu follows the request from the scheduler to the TPU kernels, then looks at moving KV pages between prefill and decode workers and verifying speculative tokens on device. A benchmark on TPU7x leads into two kernel-level examples of keeping data transfers and attention computation busy at the same time.

Chapters
00:00 PyTorch-native serving on TPU
01:26 Inside a TPU7x chip
02:54 Where the TPU backend meets upstream SGLang
05:58 Pulling KV pages from prefill to decode
08:12 Speculative decoding on device
10:32 Serving Muse Spark Open on TPU7x
12:06 Pipelining KV writes and attention
14:39 Launching a model and adding an attention backend

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
