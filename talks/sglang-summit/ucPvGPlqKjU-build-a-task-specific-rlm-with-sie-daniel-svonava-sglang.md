---
id: ucPvGPlqKjU
title: "Build a Task-Specific RLM with SIE | Daniel Svonava | SGLang Summit 2026"
slug: build-a-task-specific-rlm-with-sie-daniel-svonava-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Daniel Svonava"]
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-09T18:32:21Z
video_id: ucPvGPlqKjU
url: https://www.youtube.com/watch?v=ucPvGPlqKjU
youtube_url: https://www.youtube.com/watch?v=ucPvGPlqKjU
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# Build a Task-Specific RLM with SIE | Daniel Svonava | SGLang Summit 2026

**Daniel Svonava**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=ucPvGPlqKjU) · [Conference site](https://www.lmsys.org/)

## Description

Which event caused an agent to fail hundreds of steps later? Daniel Svonava of Superlinked tests a recursive language model on LongRCA, a collection of failed agent traces with labeled causes. His system keeps the complete trace in a Python environment so the model can search it, inspect individual events, and call another model when needed.

He compares root-cause accuracy across approaches, measures how batching independent traces changes GPU cost, and shows how SIE serves the models locally or in Kubernetes.

Chapters
00:00 Finding the cause of a failed agent run
01:12 Inside a 343-event trace
02:44 Evaluating against LongRCA
04:32 Reading a trace in a persistent Python environment
06:02 Token budgets and output contracts
06:58 Following the evidence back to event 6
08:26 Batching traces and measuring GPU cost
09:58 Serving models with SIE

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
