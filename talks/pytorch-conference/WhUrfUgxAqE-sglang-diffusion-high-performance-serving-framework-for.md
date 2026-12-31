---
id: WhUrfUgxAqE
title: "SGLang-Diffusion: High Performance Serving Framework for Offline and... - Yihao Wang & Kevin Mi"
slug: sglang-diffusion-high-performance-serving-framework-for
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yihao Wang", "Kevin Mi"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:40:18Z
video_id: WhUrfUgxAqE
url: https://www.youtube.com/watch?v=WhUrfUgxAqE
youtube_url: https://www.youtube.com/watch?v=WhUrfUgxAqE
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics"]
transcript: false
---

# SGLang-Diffusion: High Performance Serving Framework for Offline and... - Yihao Wang & Kevin Mi

**Yihao Wang, Kevin Mi**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=WhUrfUgxAqE) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

SGLang-Diffusion: High Performance Serving Framework for Offline and Real-time Diffusion Models - Yihao Wang & Kevin Mi

SGLang-Diffusion is a high-performance serving framework for diffusion models, designed for both large-scale offline generation and latency-sensitive real-time inference. As diffusion workloads expand from image and video generation to diffusion-based world models, serving systems must handle very different constraints: maximizing GPU throughput for batch/offline jobs, while maintaining tight end-to-end latency for interactive and closed-loop environments.

This talk presents the design of SGLang-Diffusion and the PyTorch-based inference optimizations behind it, including efficient request scheduling, memory management, batching strategies, and execution-path optimizations for diffusion pipelines.

We will discuss how serving diffusion models differs from serving LLMs, why existing inference systems are often insufficient for iterative denoising workloads, and how a unified framework can support both offline generation and real-time world-model inference. The goal is to share practical lessons for building scalable, production-ready diffusion serving infrastructure.
