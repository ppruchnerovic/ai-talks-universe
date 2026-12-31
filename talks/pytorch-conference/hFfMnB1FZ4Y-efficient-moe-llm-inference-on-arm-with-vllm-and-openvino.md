---
id: hFfMnB1FZ4Y
title: "Efficient MoE LLM Inference on Arm with vLLM and OpenVINO - Abhishek Jain & N Maajid Khan"
slug: efficient-moe-llm-inference-on-arm-with-vllm-and-openvino
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Abhishek Jain", "N Maajid Khan"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:41:31Z
video_id: hFfMnB1FZ4Y
url: https://www.youtube.com/watch?v=hFfMnB1FZ4Y
youtube_url: https://www.youtube.com/watch?v=hFfMnB1FZ4Y
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Efficient MoE LLM Inference on Arm with vLLM and OpenVINO - Abhishek Jain & N Maajid Khan

**Abhishek Jain, N Maajid Khan**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=hFfMnB1FZ4Y) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Efficient MoE LLM Inference on Arm with vLLM and OpenVINO - Abhishek Jain & N Maajid Khan

vLLM is a key PyTorch Foundation component for high-throughput LLM serving via continuous batching, prefix caching, and chunked prefill. Efficient CPU deployment is vital for scalable AI but challenged by dynamic sequences, large KV caches & matrix ops. Unlocking vLLM potential on Arm CPUs demands deep hardware-aware optimization
We optimized vLLM with the OpenVINO backend for Arm CPUs, adding SVE-optimized SDPA & Paged Attention, U8 KV-cache quantization to reduce memory bandwidth, op-fusion to minimize data movement & KleidiAI integration with optimized threading for efficient 8/4-bit inference
Building on this inference stack, we target MoE models, hindered by varied expert sizes and memory bandwidth bottlenecks. We introduce a NUMA-aware GatherMatMul operator that fuses dynamic token/expert selection(gather) with MatMul, leveraging KleidiAI for 8/4-bit execution. It consumes indexed data directly, eliminating temp buffers & scaling efficiently to dual-socket systems
Benchmarks on AWS Graviton3e show ~2x throughput on GPTOSS/Llama models. In this talk, we present the unified stack integrating runtime, graph & Arm-tuned kernel optimizations for efficient, scalable LLM/MoE serving
