---
id: Q3A_1CvZQOM
title: "VLLM-Helion: SOTA LLM Performance by Advanced Autotuning and Fine-grained Dispatching - Sean Chen"
slug: vllm-helion-sota-llm-performance-by-advanced-autotuning-and
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Sean Chen"]
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-09-24T20:34:20Z
video_id: Q3A_1CvZQOM
url: https://www.youtube.com/watch?v=Q3A_1CvZQOM
youtube_url: https://www.youtube.com/watch?v=Q3A_1CvZQOM
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# VLLM-Helion: SOTA LLM Performance by Advanced Autotuning and Fine-grained Dispatching - Sean Chen

**Sean Chen**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=Q3A_1CvZQOM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

High-performance LLM inference demands kernels that are not only algorithmically optimal but also precisely tuned to the hardware and workload at hand. We present vLLM's integration with Helion, PyTorch's Python-embedded kernel authoring DSL.

vLLM-Helion is built around two key ideas: (1) an advanced offline autotuning infrastructure that searches the configuration space across a comprehensive set of input shapes representative of real production workloads, and ships the results as pre-tuned platform-specific configs, eliminating runtime tuning overhead entirely; and (2) a fine-grained runtime dispatching mechanism that selects the optimal pre-tuned configuration based on actual input dimensions at each kernel invocation, rather than relying on a single "one-size-fits-all" config per platform.

Together, these techniques enable vLLM to achieve state-of-the-art kernel performance on many supported hardwares.
