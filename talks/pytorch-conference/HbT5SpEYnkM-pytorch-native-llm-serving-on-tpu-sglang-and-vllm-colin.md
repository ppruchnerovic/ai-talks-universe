---
id: HbT5SpEYnkM
title: "PyTorch-Native LLM Serving on TPU: SGLang and VLLM - Colin Taylor & Angela Yi, Meta; Qi Zhou, Google"
slug: pytorch-native-llm-serving-on-tpu-sglang-and-vllm-colin
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Colin Taylor", "Angela Yi"]
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-11-12T15:43:26Z
video_id: HbT5SpEYnkM
url: https://www.youtube.com/watch?v=HbT5SpEYnkM
youtube_url: https://www.youtube.com/watch?v=HbT5SpEYnkM
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# PyTorch-Native LLM Serving on TPU: SGLang and VLLM - Colin Taylor & Angela Yi, Meta; Qi Zhou, Google

**Colin Taylor, Angela Yi**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=HbT5SpEYnkM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

PyTorch-Native LLM Serving on TPU: SGLang and VLLM - Colin Taylor & Angela Yi, Meta; Qi Zhou, Google

We're open-sourcing two platforms built on a new PyTorch native TPU backend (torch_tpu), enabling SGLang and vLLM to run on TPUs.

Rather than building a new serving stack, or porting models to JAX, we focused on making the existing SGLang and vLLM infrastructure work natively on TPU, preserving the schedulers, batching systems, OpenAI-compatible APIs, and torch.compile workflows already familiar to GPU users. Because the serving engines remain upstream, new models and features can run on TPU without requiring separate TPU-specific implementations.

In this talk, we'll cover how it works across the stacks: torch.compile lowering to TPU, Pallas attention (ragged paged attention), tensor and expert parallelism, MoE with grouped matmul, FP8 for large MoE models like Qwen3-Coder-480B, multimodal encoders, prefill/decode disaggregation, and speculative decoding. We'll also share what we learned running this in production, including compile time, device placement under tracing, KV cache layout, and cross-chip collectives.

Both platforms will be open sourced as of this talk."
