---
id: F30b072MKVg
title: "Bridging the Hardware Gap With Code Harnesses on the Hugging Face Kernels Hub - Ben Burtenshaw"
slug: bridging-the-hardware-gap-with-code-harnesses-on-the
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Ben Burtenshaw"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-04-20T20:21:00Z
video_id: F30b072MKVg
url: https://www.youtube.com/watch?v=F30b072MKVg
youtube_url: https://www.youtube.com/watch?v=F30b072MKVg
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Bridging the Hardware Gap With Code Harnesses on the Hugging Face Kernels Hub - Ben Burtenshaw

**Ben Burtenshaw**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=F30b072MKVg) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Bridging the Hardware Gap With Code Harnesses on the Hugging Face Kernels Hub - Ben Burtenshaw, Hugging Face

What: We share experiments and tooling to standardise kernel writing for agentic coding.

We present an end-to-end experiment benchmarking 6 harnesses across 10 models on CUDA and Metal kernel writing. We compare agent cost, kernel latency, VRAM usage, and end inference performance, and show how the Kernels Hub enables distribution at scale.

We demo two tools:

Kernels Hub: Infrastructure for writing, maintaining, and distributing reproducible kernels in the PyTorch ecosystem.

HF Skills: A library for defining and evaluating agent skills for ML tasks like kernel writing.

Why: Beyond agentic hype, kernel writing is a fundamental problem requiring robust evaluation to scale the community. High-performance kernels demand rare expertise in memory coalescing, warp-level primitives, and hardware-specific optimization. In practice, builders optimize for the highest market-share hardware, leaving a massive matrix of model×hardware combinations unserved, For example: edge inference with ExecuTorch, local LLMs on Metal via vLLM, classic ML at scale on Intel. This talk is technical, intended for kernel writers and PyTorch builders who want to use agents robustly.
