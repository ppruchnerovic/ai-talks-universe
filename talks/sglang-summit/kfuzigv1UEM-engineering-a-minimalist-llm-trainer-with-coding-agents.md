---
id: kfuzigv1UEM
title: "Engineering a Minimalist LLM Trainer with Coding Agents | Lequn Chen | SGLang Summit 2026"
slug: engineering-a-minimalist-llm-trainer-with-coding-agents
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Lequn Chen"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-10T22:38:40Z
video_id: kfuzigv1UEM
url: https://www.youtube.com/watch?v=kfuzigv1UEM
youtube_url: https://www.youtube.com/watch?v=kfuzigv1UEM
tags: []
topics: ["Agents & orchestration", "Coding assistants & agents", "Inference, serving & GPU infra"]
transcript: false
---

# Engineering a Minimalist LLM Trainer with Coding Agents | Lequn Chen | SGLang Summit 2026

**Lequn Chen**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=kfuzigv1UEM) · [Conference site](https://www.lmsys.org/)

## Description

Lequn Chen explains why Perplexity built Lotus, a compact trainer for long-context mixture-of-experts models. He works through the cost of pipeline bubbles and padding, then shows how Lotus distributes experts and attention across GPUs. Training runs on several NVIDIA systems illustrate the design. Chen closes by showing the directory, instructions, and layered tests that let coding agents develop the trainer.

Chapters
00:00 Why build another LLM trainer?
02:40 What changed in models, workloads, and hardware
03:40 Pipeline bubbles and padding waste
06:32 Fitting expert weights across racks
08:36 Context parallelism for long sequences
10:00 Training benchmarks across context lengths and hardware
12:40 The coding-agent loop and its tests

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
