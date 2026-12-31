---
id: qcwLstrQrsI
title: "Dist-MoE: Fused Comm-Compute Kernels & Activation Packing... - Sanket Jayant Purandare & Shikai Li"
slug: dist-moe-fused-comm-compute-kernels-activation-packing
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Sanket Jayant Purandare", "Shikai Li"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:41:28Z
video_id: qcwLstrQrsI
url: https://www.youtube.com/watch?v=qcwLstrQrsI
youtube_url: https://www.youtube.com/watch?v=qcwLstrQrsI
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Dist-MoE: Fused Comm-Compute Kernels & Activation Packing... - Sanket Jayant Purandare & Shikai Li

**Sanket Jayant Purandare, Shikai Li**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=qcwLstrQrsI) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Dist-MoE: Fused Comm-Compute Kernels & Activation Packing for Speed-of-Light MoEs - Sanket Jayant Purandare & Shikai Li

Distributed MoE performance depends on more than GEMMs: exposed communication, irregular activation sizes, and memory movement. Dist-MoE addresses them as one GPU execution system. Fused CuTe DSL kernels combine communication and tensor-core compute, using persistent warp-group pipelines to overlap dispatch, grouped GEMM, SwiGLU, and combine at tile granularity. Its CUDA-graphable memory runtime packs dynamically sized MoE activations into stable-address arenas, manages scratch space, and makes device-side save-or-recompute decisions without changing graph topology. This sustains efficient execution under variable routing. The architecture spans BF16, MXFP8, and NVFP4, with layout-aware quantization, scale management, transposed weight paths, and FP32 accumulations where numerics require it. We explain the forward and backward pipelines from peer HBM to warp-level execution, the activation planner and dynamic recomputation protocol, and the PyTorch integration that preserves bitwise parity with the production kernels. Dist-MoE brings a production distributed expert engine to open source: fast, memory-efficient, configurable, and designed to scale without hiding its execution model.
