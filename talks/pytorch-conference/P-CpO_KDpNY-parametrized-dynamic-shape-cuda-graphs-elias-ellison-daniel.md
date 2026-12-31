---
id: P-CpO_KDpNY
title: "Parametrized Dynamic Shape CUDA Graphs - Elias Ellison & Daniel Galvez"
slug: parametrized-dynamic-shape-cuda-graphs-elias-ellison-daniel
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Elias Ellison", "Daniel Galvez"]
channel: "PyTorch Foundation"
duration_min: 27
published_at: 2026-11-12T15:41:32Z
video_id: P-CpO_KDpNY
url: https://www.youtube.com/watch?v=P-CpO_KDpNY
youtube_url: https://www.youtube.com/watch?v=P-CpO_KDpNY
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Parametrized Dynamic Shape CUDA Graphs - Elias Ellison & Daniel Galvez

**Elias Ellison, Daniel Galvez**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=P-CpO_KDpNY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Parametrized Dynamic Shape CUDA Graphs - Elias Ellison & Daniel Galvez

For many CPU overhead-sensitive workloads, CUDA Graphs are a requisite tool for eliminating CPU overhead. When these workloads involve dynamism, using CUDA Graphs can require significant restrucuring, often requiring whole-model rewrites with workarounds like padding, on-device shapes, and re-recordings across a large number of potential shapes.

We show work on support for CUDA Graphs with dynamic shapes. Building upon both parametrized CUDA Graphs, and torch.compile’s symbolic tracing and guard infrastructure, we capture and re-parametrize a single CUDA Graph across dynamic shapes. We showcase both performance wins and reduced cold start times for inference serving.
