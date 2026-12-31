---
id: gCfA5zGBIYI
title: "Cache-Aware Inference with SGLang Router | Kangyan Zhou, RadixArk | SGLang Summit 2026"
slug: cache-aware-inference-with-sglang-router-kangyan-zhou
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Kangyan Zhou"]
channel: "LMSYS Org Official"
duration_min: 12
published_at: 2026-12-03T04:43:44Z
video_id: gCfA5zGBIYI
url: https://www.youtube.com/watch?v=gCfA5zGBIYI
youtube_url: https://www.youtube.com/watch?v=gCfA5zGBIYI
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Cache-Aware Inference with SGLang Router | Kangyan Zhou, RadixArk | SGLang Summit 2026

**Kangyan Zhou**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=gCfA5zGBIYI) · [Conference site](https://www.lmsys.org/)

## Description

An agent sends its conversation history with every turn. If the next turn lands on an engine that already has that history in its KV cache, the engine only needs to process the new tokens. But how long is it worth waiting for that engine when another one is idle? In this RadixAttention Room breakout session, RadixArk’s Kangyan Zhou explains how SGLang Router weighs prefix-cache hits against queue length.

Zhou traces a request through rendering, tokenization, cache lookup, and dispatch. He shows how a difference in the way the router and engine tokenize the same request can spoil a cache hit, and how a shared preprocessing library keeps them in sync. He closes with the roadmap for reinforcement learning rollouts in Miles, including how to handle engines that are updating their model weights.

Chapters
00:00 Introducing SGLang Router
00:48 How routing affects cache hits and time to first token
02:25 Tracing a request from chat template to engine
04:11 How engines report cached context to the router
05:43 When the router and engine produce different tokens
06:58 Inside the shared SGLang Renderer
08:01 What changes when routing RL rollouts?
09:10 The proposed Miles rollout and weight-sync loop
10:50 What ships today and what comes next

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
