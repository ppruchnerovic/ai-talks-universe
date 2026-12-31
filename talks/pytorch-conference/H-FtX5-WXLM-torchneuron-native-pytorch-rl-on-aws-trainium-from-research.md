---
id: H-FtX5-WXLM
title: "TorchNeuron: Native PyTorch RL on AWS Trainium - From Research to... - Yahav Biran & Alex Nails"
slug: torchneuron-native-pytorch-rl-on-aws-trainium-from-research
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yahav Biran", "Alex Nails"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:41:28Z
video_id: H-FtX5-WXLM
url: https://www.youtube.com/watch?v=H-FtX5-WXLM
youtube_url: https://www.youtube.com/watch?v=H-FtX5-WXLM
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# TorchNeuron: Native PyTorch RL on AWS Trainium - From Research to... - Yahav Biran & Alex Nails

**Yahav Biran, Alex Nails**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=H-FtX5-WXLM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

TorchNeuron: Native PyTorch RL on AWS Trainium - From Research to Production Without Compromise - Yahav Biran & Alex Nails

TorchNeuron is an open-source native PyTorch backend for AWS Trainium preserving the complete PyTorch experience through PrivateUse1 — researchers run unmodified code by changing .to('cuda') to .to('neuron').

Attendees will learn how TorchNeuron delivers:
- Native distributed training and inference with FSDP, DDP, and custom TP+SP parallelism via standard torch.distributed
- Colocated TorchTitan integration — a TorchTitan learner trains eagerly and debuggably while SGLang serves a compiled engine on the same weights
- Heterogeneous disaggregated Miles integration — an SGLang TorchNeuron worker generates rollouts while a Miles trainer takes steps on NVIDIA
- Per-step weight sync — 29.5 GB HBM-to-HBM over EFA/RDMA each step, refit into a live engine without recompilation, and the trade-offs in each topology
- Custom NKI kernels — flash self-attention with on-chip memory management via Higher Order Primitives

We demonstrate GRPO post-training on the DAPO Math task for Qwen3, in both the colocated TorchTitan and disaggregated Miles configurations.
