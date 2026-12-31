---
id: cNtMKT-Ww1c
title: "The Nemotron Ecosystem: Building the Third Generation — Nano,... - Shashank Verma & Yi-Fu Wu US"
slug: the-nemotron-ecosystem-building-the-third-generation-nano
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 27
published_at: 2026-11-12T15:40:18Z
video_id: cNtMKT-Ww1c
url: https://www.youtube.com/watch?v=cNtMKT-Ww1c
youtube_url: https://www.youtube.com/watch?v=cNtMKT-Ww1c
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# The Nemotron Ecosystem: Building the Third Generation — Nano,... - Shashank Verma & Yi-Fu Wu US

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=cNtMKT-Ww1c) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

The Nemotron Ecosystem: Building the Third Generation — Nano, Super, and Ultra - Shashank Verma & Yi-Fu Wu US

The Nemotron ecosystem is NVIDIA's open-first model family and the tooling that builds it. This talk covers gen 3: Nano (31.6B-A3.6B), Super (120.6B-A12.7B), and Ultra (550B-A55B) — hybrid Mamba-Transformer MoE models spanning two orders of magnitude. Open-first means the full stack ships: weights, pre/post-training data, tech reports, reproducible recipes, and tooling — so you can rebuild, not just download. End-to-end pipelines: github.com/NVIDIA-NeMo/Nemotron.
We walk the architectures and what emerged at scale: a hybrid Mamba-Transformer MoE backbone (25T tokens, 1M context), Super's LatentMoE + multi-token prediction for hardware-aware sparse scaling, and Ultra's path to 550B with NVFP4 on Blackwell.
Then every pipeline phase and the NeMo component behind it — NeMo-Curator, DataDesigner, Megatron-Bridge/AutoModel, NeMo RL/Gym, NeMo Evaluator — one PyTorch-native flow with full artifact lineage. We show how the models diverge: Nano's single-pass multi-env GRPO+DPO, Super's six-stage RL across 21 environments (SWE-RL in sandboxes, async GRPO), Ultra's multi-teacher on-policy distillation. We close with agentic tooling for customization.
