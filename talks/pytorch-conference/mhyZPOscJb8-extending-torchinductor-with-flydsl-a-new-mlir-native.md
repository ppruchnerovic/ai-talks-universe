---
id: mhyZPOscJb8
title: "Extending TorchInductor with FlyDSL: A New MLIR-Native Backend for... - Liz Li & Cao Jiahui"
slug: extending-torchinductor-with-flydsl-a-new-mlir-native
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Liz Li", "Cao Jiahui"]
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-11-12T15:41:28Z
video_id: mhyZPOscJb8
url: https://www.youtube.com/watch?v=mhyZPOscJb8
youtube_url: https://www.youtube.com/watch?v=mhyZPOscJb8
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Extending TorchInductor with FlyDSL: A New MLIR-Native Backend for... - Liz Li & Cao Jiahui

**Liz Li, Cao Jiahui**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=mhyZPOscJb8) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Extending TorchInductor with FlyDSL: A New MLIR-Native Backend for High-Performance GEMMs - Liz Li & Cao Jiahui

TorchInductor is PyTorch's primary compiler backend, generating optimized kernels through graph lowering, autotuning, and backend-specific code generation. Recent efforts have expanded TorchInductor beyond Triton, demonstrating the value of a flexible multi-backend architecture.

In this talk, we present the integration of FlyDSL, AMD's Python-native and MLIR-based GPU kernel DSL, into TorchInductor's GEMM compilation pipeline. We describe how FlyDSL connects to TorchInductor's autotuning framework, covering workload analysis, candidate generation, compilation, benchmarking, caching, and runtime backend selection.

We discuss the design decisions that enable FlyDSL to coexist with existing TorchInductor backends while preserving the torch.compile user experience, along with challenges in kernel specialization, compilation latency, autotuning scalability, and backend fallback.

Finally, we present performance results for transformer training and inference on AMD Instinct GPUs, comparing Triton and FlyDSL implementations. Attendees will gain practical insights into FlyDSL kernel design, how new compiler backends can be integrated into the PyTorch stack.
