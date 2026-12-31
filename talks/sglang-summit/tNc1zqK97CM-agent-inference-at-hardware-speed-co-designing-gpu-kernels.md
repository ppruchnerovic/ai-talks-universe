---
id: tNc1zqK97CM
title: "Agent Inference at Hardware Speed: Co-Designing GPU Kernels and Compilers | Zhihao Jia"
slug: agent-inference-at-hardware-speed-co-designing-gpu-kernels
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhihao Jia"]
channel: "LMSYS Org Official"
duration_min: 17
published_at: 2026-12-08T17:41:19Z
video_id: tNc1zqK97CM
url: https://www.youtube.com/watch?v=tNc1zqK97CM
youtube_url: https://www.youtube.com/watch?v=tNc1zqK97CM
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Agent Inference at Hardware Speed: Co-Designing GPU Kernels and Compilers | Zhihao Jia

**Zhihao Jia**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=tNc1zqK97CM) · [Conference site](https://www.lmsys.org/)

## Description

Zhihao Jia of LithosAI describes how the Mirage Persistent Kernel compiler fuses inference operations into a megakernel. He starts with the memory-bandwidth limit for decoding on one GPU, then shows results on AMD accelerators and an implementation for Apple silicon.

Jia also examines the gap between a fast kernel that passes a test and one that is correct under concurrent execution. He introduces SentryWard for formal verification and closes with how sandbox latency affects an agent’s total running time.

Chapters
00:00 Why agents need faster inference
02:14 The Mirage Persistent Kernel
03:24 Comparing decode latency with the hardware limit
04:52 Low-latency inference on AMD
07:12 Megakernels on Apple silicon
09:20 GPU kernels written by coding agents
10:56 Correctness beyond benchmark tests
12:46 Formal verification with SentryWard
15:02 Measuring sandbox latency

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
