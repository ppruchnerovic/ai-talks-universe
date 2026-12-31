---
id: DJRNdz424BY
title: "Optimizing CPU LLM Inference in PyTorch: Lessons From VLLM - Crefeda Rodrigues & Fadi Arafeh"
slug: optimizing-cpu-llm-inference-in-pytorch-lessons-from-vllm
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Crefeda Rodrigues", "Fadi Arafeh"]
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-04-20T20:21:41Z
video_id: DJRNdz424BY
url: https://www.youtube.com/watch?v=DJRNdz424BY
youtube_url: https://www.youtube.com/watch?v=DJRNdz424BY
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Optimizing CPU LLM Inference in PyTorch: Lessons From VLLM - Crefeda Rodrigues & Fadi Arafeh

**Crefeda Rodrigues, Fadi Arafeh**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=DJRNdz424BY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Optimizing CPU LLM Inference in PyTorch: Lessons From VLLM - Crefeda Rodrigues, Arm Limited & Fadi Arafeh, Arm

vLLM has emerged as a reference inference stack in the PyTorch ecosystem for high-throughput large language model serving. CPUs continue to play an important role in LLM inference, supporting cost-sensitive deployments, hybrid CPU/GPU serving, and batch or off-peak workloads on general-purpose infrastructure.

In this talk, we examine CPU-based LLM inference through the lens of PyTorch internals, using vLLM as a case study. We describe how vLLM interacts with PyTorch’s operator stack, including tensor layout management, backend dispatch, and threading behaviour, and highlight common sources of overhead such as repeated weight repacking and poor threading behaviour.

We present runtime and kernel-level optimizations that reduce overhead including CPU paged-attention kernel tuning with vectorized softmax, specialized Q–K and P–V GEMM kernels aligned with vLLM’s scheduler, an ISA-aware BF16 attention, pre-packed weight layouts for quantized matmul, SIMD vectorization using PyTorch’s at::vec::Vectorized primitives, and NUMA-aware scheduling for scalable parallel inference.

Finally, we conclude with lessons learned from building and upstreaming a high-performance CPU inference engine.
