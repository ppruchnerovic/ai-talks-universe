---
id: PL6fYnmgU98
title: "📚 Building Portable Large Models on Heterogeneous AI Accelerators Wit... - M. Lyu, H. Zhang & Y. Lyu"
slug: building-portable-large-models-on-heterogeneous-ai
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["M. Lyu"]
channel: "PyTorch Foundation"
duration_min: 67
published_at: 2026-09-24T20:35:43Z
video_id: PL6fYnmgU98
url: https://www.youtube.com/watch?v=PL6fYnmgU98
youtube_url: https://www.youtube.com/watch?v=PL6fYnmgU98
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# 📚 Building Portable Large Models on Heterogeneous AI Accelerators Wit... - M. Lyu, H. Zhang & Y. Lyu

**M. Lyu**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `67 min`

[Watch the recording](https://www.youtube.com/watch?v=PL6fYnmgU98) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Porting large models across diverse accelerators and running them efficiently remains difficult. Developers can download LLMs and multimodal models such as Qwen, MiniMax, and DeepSeek, yet the runtime path below PyTorch, vLLM, or SGLang is still fragmented across vendor libraries, compiler stacks, communication backends, and framework patches.
This tutorial introduces how to port large models onto various AI accelerators by using the FlagOS open-source stack. we will walk through the path from PyTorch operators to training and inference with vLLM and SGLang.
Audiences will learn how Triton enables portable kernel programming, how FlagGems provide PyTorch operator coverage, how unified plugins of FlagOS for vLLM, Megatron, VeRL etc. support training and inference on different AI accelerators, and KernelGen help auto-coding for different accelerators. This tutorial shows how developers can bring open models to more hardware, with less porting effort and stronger community collaboration.
