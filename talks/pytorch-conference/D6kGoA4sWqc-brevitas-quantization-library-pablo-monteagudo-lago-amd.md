---
id: D6kGoA4sWqc
title: "Brevitas Quantization Library - Pablo Monteagudo Lago, AMD"
slug: brevitas-quantization-library-pablo-monteagudo-lago-amd
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Brevitas Quantization Library", "Pablo Monteagudo Lago"]
channel: "PyTorch Foundation"
duration_min: 30
published_at: 2026-04-20T20:22:20Z
video_id: D6kGoA4sWqc
url: https://www.youtube.com/watch?v=D6kGoA4sWqc
youtube_url: https://www.youtube.com/watch?v=D6kGoA4sWqc
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Brevitas Quantization Library - Pablo Monteagudo Lago, AMD

**Brevitas Quantization Library, Pablo Monteagudo Lago**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=D6kGoA4sWqc) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Brevitas Quantization Library - Pablo Monteagudo Lago, AMD

Brevitas is an open‑source PyTorch library from AMD designed to support the research of state‑of‑the‑art quantization methods, including Qronos (ICLR 2026) and MixQuant (arXiv). Built for flexibility and composability, it offers modular components for exploring reduced‑precision data paths and accuracy‑preserving techniques.

As generative models scale, post‑training quantization (PTQ) has become the preferred strategy for maintaining quality without retraining, yet PTQ methods are often applied in isolation due to fragmented tooling. Brevitas provides a unified environment for modern PTQ algorithms—including Qronos, SpinQuant and AutoRound—enabling practitioners to combine complementary techniques effectively.

Brevitas leverages the latest PyTorch features, like Dynamo for tracing and selectively modifying compute graphs—for example, by inserting rotation ops to mitigate outliers. It integrates with frameworks like transformers and supports export flows including vLLM and GGUF, ensuring a smooth transition from experimentation to deployment.

This talk shows how to use Brevitas for an end‑to‑end quantization flow, showcasing how its flexibility enables new research directions.
