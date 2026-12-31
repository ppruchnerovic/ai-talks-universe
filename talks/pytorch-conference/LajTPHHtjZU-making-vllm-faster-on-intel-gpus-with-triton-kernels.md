---
id: LajTPHHtjZU
title: "Making vLLM Faster on Intel GPUs with Triton Kernels - Whitney Tsang & Artur Fierka"
slug: making-vllm-faster-on-intel-gpus-with-triton-kernels
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Whitney Tsang", "Artur Fierka"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:43:26Z
video_id: LajTPHHtjZU
url: https://www.youtube.com/watch?v=LajTPHHtjZU
youtube_url: https://www.youtube.com/watch?v=LajTPHHtjZU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Making vLLM Faster on Intel GPUs with Triton Kernels - Whitney Tsang & Artur Fierka

**Whitney Tsang, Artur Fierka**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=LajTPHHtjZU) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Making vLLM Faster on Intel GPUs with Triton Kernels - Whitney Tsang & Artur Fierka

vLLM is a serious inference stack for Intel GPUs, and the key open question is no longer basic enablement, but: which kernel strategies actually win on XPU? In this talk, we present our work on Triton kernels for vLLM on Intel GPUs and show where Triton can outperform SYCL on inference workloads.

We focus on the hottest serving paths: unified attention, fused MoE, batched MoE, and the benchmark infrastructure used to study kernel behavior on Intel GPUs. Rather than framing Triton as a portability layer, we treat Intel GPU architectures such as Arc as optimization targets and examine how kernel design changes when memory movement, tiling, fusion boundaries, and launch choices are tuned for XPU behavior.

The talk highlights concrete optimization themes including autotuning, tensor-descriptor-oriented kernel structure, and fusion opportunities such as QK-norm plus RoPE and RMSNorm/SiLU-gate with blockwise low-precision quantization patterns. We discuss where these choices improve end-to-end vLLM throughput and latency, where SYCL remains competitive, and what our results suggest about Triton as a high-performance kernel language for optimized inference on Intel GPUs.
