---
id: NamqBA4rAJY
title: "PerfModel: A Validation-Driven Performance Model for Triton Kernels - Xiaohu Guo"
slug: perfmodel-a-validation-driven-performance-model-for-triton
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Xiaohu Guo"]
channel: "PyTorch Foundation"
duration_min: 27
published_at: 2026-11-12T15:40:19Z
video_id: NamqBA4rAJY
url: https://www.youtube.com/watch?v=NamqBA4rAJY
youtube_url: https://www.youtube.com/watch?v=NamqBA4rAJY
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# PerfModel: A Validation-Driven Performance Model for Triton Kernels - Xiaohu Guo

**Xiaohu Guo**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=NamqBA4rAJY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

PerfModel: A Validation-Driven Performance Model for Triton Kernels - Xiaohu Guo

Triton GEMM autotuning on AMD GPUs can require evaluating thousands of kernel configurations per problem shape. While effective, exhaustive benchmarking introduces significant compilation and tuning overhead for production AI workloads with diverse GEMM shapes.

We present PerfModel, an analytical performance model that predicts high-performance Triton GEMM configurations before JIT compilation. PerfModel models key architectural execution constraints and combines them with roofline and occupancy analysis to rank candidate configurations and predict kernel throughput.

A key contribution is the validation methodology used to build and maintain the model. Predictions are compared against exhaustive tuning results, generated AMDGCN code, and rocprofv3 hardware-counter traces. Each discrepancy drives model refinement through a prediction–validation–correction workflow.

Across production AI GEMM workloads in fp16 and fp8, with mxfp4 in progress, PerfModel-selected configurations consistently match or exceed Triton's autotuner. We discuss lessons learned from occupancy effects, cache-capacity limits, and multi-XCD execution.
