---
id: tFx26-u9q1E
title: "Efficient Pretraining of LLMs in NVFP4 - Anjulie Agrusa US, Ryan Spring US & Bruce Zitelli"
slug: efficient-pretraining-of-llms-in-nvfp4-anjulie-agrusa-us
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-11-12T15:43:28Z
video_id: tFx26-u9q1E
url: https://www.youtube.com/watch?v=tFx26-u9q1E
youtube_url: https://www.youtube.com/watch?v=tFx26-u9q1E
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Efficient Pretraining of LLMs in NVFP4 - Anjulie Agrusa US, Ryan Spring US & Bruce Zitelli

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=tFx26-u9q1E) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Efficient Pretraining of LLMs in NVFP4 - Anjulie Agrusa US, Ryan Spring US & Bruce Zitelli

Training frontier LLMs is expensive: both model scale and token horizon drive costs. Peak throughput on GB200 and GB300 is 2x and 3x higher, respectively, between FP4 and FP8 GEMMs. Pretraining with weights, activations, and gradients in NVFP4 accelerates all three GEMMs in the forward and backward passes. Large-scale stable and accurate pretraining in NVFP4 has been demonstrated across dense and Mixture-of-Experts workloads, yet quality gaps persist between models trained in NVFP4 and BF16, particularly at small and medium model sizes. Recent work from the NVFP4 research community has focused on reducing quantization error, including methods that address backward pass bias without the increased error associated with stochastic rounding. We leverage such techniques and present an improvement to the NVFP4 pretraining recipe that significantly closes the quality gap to BF16 across multiple LLM workloads. We are upstreaming these recipes into the PyTorch ecosystem through TorchAO and TorchTitan: dense linear NVFP4 training is available in TorchAO today. The talk covers recipe design, kernel choices, and the API surface needed to bring NVFP4 training into native PyTorch workflows.
