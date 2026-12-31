---
id: sDuQBMwa1bY
title: "From Python to Rust: Reengineering SGLang Server | Rain Jiang | SGLang Summit 2026"
slug: from-python-to-rust-reengineering-sglang-server-rain-jiang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Rain Jiang"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-10T22:31:03Z
video_id: sDuQBMwa1bY
url: https://www.youtube.com/watch?v=sDuQBMwa1bY
youtube_url: https://www.youtube.com/watch?v=sDuQBMwa1bY
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# From Python to Rust: Reengineering SGLang Server | Rain Jiang | SGLang Summit 2026

**Rain Jiang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=sDuQBMwa1bY) · [Conference site](https://www.lmsys.org/)

## Description

Rain Jiang traces the boundary between SGLang’s Rust request-processing frontend and its Python scheduler and GPU workers. Short requests expose overhead that kernel benchmarks can miss. Jiang then follows traffic through the global router and shows how router placement and batch size affect a rack-scale GLM serving benchmark.

Chapters
00:00 Reengineering SGLang’s serving frontend
02:14 What moves to Rust and what stays in Python
02:52 Embedding the Rust server in the scheduler process
05:14 Load balancing across data-parallel ranks
06:48 How concurrency exposes frontend overhead
09:12 Routing text at the gateway and tokens inside the pool
10:28 Rack-scale benchmarks on GB300 NVL72
11:56 Placing routers near decode workers

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
