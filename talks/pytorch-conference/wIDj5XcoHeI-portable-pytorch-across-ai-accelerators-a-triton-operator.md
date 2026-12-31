---
id: wIDj5XcoHeI
title: "Portable PyTorch Across AI Accelerators: A Triton Operator Stack from Eager Mode... - Yonghua Lin"
slug: portable-pytorch-across-ai-accelerators-a-triton-operator
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yonghua Lin"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:41:29Z
video_id: wIDj5XcoHeI
url: https://www.youtube.com/watch?v=wIDj5XcoHeI
youtube_url: https://www.youtube.com/watch?v=wIDj5XcoHeI
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Portable PyTorch Across AI Accelerators: A Triton Operator Stack from Eager Mode... - Yonghua Lin

**Yonghua Lin**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=wIDj5XcoHeI) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Portable PyTorch Across AI Accelerators: A Triton Operator Stack from Eager Mode to vLLM - Yonghua Lin

In PyTorch, deploying the same model across different AI accelerators is still far from portable. Developers still face vendor libraries, missing kernels, framework patches, runtime differences, and numerical surprises.
This talk shares lessons from building FlagOS, an open-source system stack that closes this gap with a Triton-based operator, compiler, and runtime layer for PyTorch. We will explain how FlagGems implements PyTorch eager-mode operators and LLM-critical kernels in Triton, how it integrates through the PyTorch dispatcher, how the augmented Triton compiler FlagTree enables architecture-aware performance optimization, and how the same operator layer connects to vLLM through the unified multi-backend plugin vllm-plugin-fl.
FlagOS has been tested on 20+ AI chips and architectures, including NVIDIA GPUs, non-CUDA AI accelerators, and ARM CPUs. It has enabled Day-0 adaptation of frontier open models such as Qwen3.5, MiniMax-M3, MiniCPM-5, and DeepSeek-V4, with 5–40% inference performance improvement over original vendor adaptation. Our goal is to share a practical path and lessons toward a PyTorch ecosystem where new models and accelerators can meet with much less friction.
