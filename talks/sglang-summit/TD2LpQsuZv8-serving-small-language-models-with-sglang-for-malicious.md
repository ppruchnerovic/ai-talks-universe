---
id: TD2LpQsuZv8
title: "Serving Small Language Models with SGLang for Malicious Traffic Detection"
slug: serving-small-language-models-with-sglang-for-malicious
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-09T18:30:35Z
video_id: TD2LpQsuZv8
url: https://www.youtube.com/watch?v=TD2LpQsuZv8
youtube_url: https://www.youtube.com/watch?v=TD2LpQsuZv8
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Serving Small Language Models with SGLang for Malicious Traffic Detection

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=TD2LpQsuZv8) · [Conference site](https://www.lmsys.org/)

## Description

Zhemin Su and Matthew Schulz of Palo Alto Networks explain why their traffic classifier returns a single token and why tail latency matters more than a long generation benchmark for that workload. They trace requests through a regional inference gateway to SGLang workers on Kubernetes.

The team compares serving configurations for a quantized model on one GPU, using p99 end-to-end latency and throughput to judge how many requests it can handle concurrently.

Chapters
00:00 A small model for traffic classification
01:14 Why a single decision needs a latency target
03:32 Real-time and asynchronous inference
05:56 Regional Kubernetes deployments
07:50 Designing a single-token benchmark
10:48 Comparing serving configurations
12:50 Measuring tail latency and throughput

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
