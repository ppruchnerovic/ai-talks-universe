---
id: maMQcI3pKBM
title: "What You Cannot Profile, You Cannot Optimize: Learning to Read PyTorch Traces - Suvaditya Mukherjee"
slug: what-you-cannot-profile-you-cannot-optimize-learning-to
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Suvaditya Mukherjee"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-11-12T15:41:29Z
video_id: maMQcI3pKBM
url: https://www.youtube.com/watch?v=maMQcI3pKBM
youtube_url: https://www.youtube.com/watch?v=maMQcI3pKBM
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# What You Cannot Profile, You Cannot Optimize: Learning to Read PyTorch Traces - Suvaditya Mukherjee

**Suvaditya Mukherjee**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=maMQcI3pKBM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

What You Cannot Profile, You Cannot Optimize: Learning to Read PyTorch Traces - Suvaditya Mukherjee

Almost everyone knows they should profile their PyTorch code. Almost no one enjoys it. Traces are dense walls of colored rectangles with cryptic kernel names. In this talk, we attempt to lower that on-ramp.

We start with a simple workload of a matmul + bias, and learn to read what the profiler hands back: the table and the trace. Socratically, we build durable mental models covering overhead-bound vs compute-bound, the CPU→ATen→cuBLAS→GPU dispatch chain, and why the same kernel times differently across runs.

Lastly, we climb the ladder: nn.Linear, GEMM epilogues, and a real GeGLU MLP. We watch torch.compile collapse a GeLU and a multiply into one fused Triton kernel and compare it head-to-head with a hand-tuned Liger kernel from the Hugging Face Hub.

At the end of this session, we wish to leave the audience with an important habit we emphasize throughout: guess first, then look. You'll leave with the ability to parse any trace, follow a Python call down to its CUDA kernel, and understand whether your optimization actually did anything. We expect no prerequisites beyond basic PyTorch.
