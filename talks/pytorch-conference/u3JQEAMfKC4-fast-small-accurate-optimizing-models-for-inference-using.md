---
id: u3JQEAMfKC4
title: "Fast, Small, Accurate: Optimizing Models for Inference using... - Zhiyu Cheng US & Trenton Starkey"
slug: fast-small-accurate-optimizing-models-for-inference-using
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 19
published_at: 2026-11-12T15:41:28Z
video_id: u3JQEAMfKC4
url: https://www.youtube.com/watch?v=u3JQEAMfKC4
youtube_url: https://www.youtube.com/watch?v=u3JQEAMfKC4
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Fast, Small, Accurate: Optimizing Models for Inference using... - Zhiyu Cheng US & Trenton Starkey

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=u3JQEAMfKC4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Fast, Small, Accurate: Optimizing Models for Inference using FP4 Quantization - Zhiyu Cheng US & Trenton Starkey

FP4 quantization is one of the most promising techniques for compressing large models without sacrificing accuracy, but implementing it requires navigating new hardware formats, limited dynamic range, and layer-specific tradeoffs. In the last few years we’ve seen emerging hardware support for new low-precision 4-bit floating point formats (FP4) that deliver both time and space optimizations for computations like general matrix multiplication (GEMM). In this session, we present how FP4 formats, including MXFP4 and NVFP4, are implemented, with a focus on how block grouping and scaling factors address the limited dynamic range of 4-bit representation. We will then cover practical considerations in quantizing FP16 and FP8 models, exploring the impact on performance and accuracy when applied to model layers. We finish with a practical walkthrough of how we optimized an NVFP4 checkpoint for the Nemotron 3 Super model using the open source Model Optimizer library. This NVFP4 checkpoint stays within ~1.3 points of its BF16 counterpart's accuracy, while delivering a ~2.2x throughput speedup—demonstrating that 4-bit quantization can compress the model with virtually no accuracy loss.
