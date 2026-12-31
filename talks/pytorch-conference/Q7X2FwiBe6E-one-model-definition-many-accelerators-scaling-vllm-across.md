---
id: Q7X2FwiBe6E
title: "One Model Definition, Many Accelerators: Scaling vLLM Across... - Thomas Parnell & Richard Zou"
slug: one-model-definition-many-accelerators-scaling-vllm-across
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Thomas Parnell", "Richard Zou"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-11-12T15:41:31Z
video_id: Q7X2FwiBe6E
url: https://www.youtube.com/watch?v=Q7X2FwiBe6E
youtube_url: https://www.youtube.com/watch?v=Q7X2FwiBe6E
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# One Model Definition, Many Accelerators: Scaling vLLM Across... - Thomas Parnell & Richard Zou

**Thomas Parnell, Richard Zou**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=Q7X2FwiBe6E) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

One Model Definition, Many Accelerators: Scaling vLLM Across Hardware Without Forks - Thomas Parnell & Richard Zou

Open‑source inference projects like vLLM sit at a critical crossroads. On one hand, there is intense pressure to deliver state‑of‑the‑art performance for a small set of mission‑critical “head” models on rapidly scaling GPU infrastructure. On the other, a long tail of models and a diverse hardware ecosystem depend on continued support.

Balancing these demands is challenging. The abstractions that once enabled portability across models and hardware are being reworked—or removed—to unlock peak performance for frontier workloads. At the same time, users of tail models and alternative accelerators still expect support without slowing innovation.

In this talk, we present hardware‑agnostic model definitions for vLLM: a design approach that decouples model logic from hardware execution paths, enabling the same model definition to run efficiently across accelerators without forking or per‑platform maintenance.

Our approach relies on three pillars: (1) compatibility with torch.compile, (2) well‑defined extensibility hooks, and (3) strict isolation from hardware‑specific paths. We will show how this design supports Intel Gaudi/HPU and IBM Spyre without hardware‑specific modeling code.
