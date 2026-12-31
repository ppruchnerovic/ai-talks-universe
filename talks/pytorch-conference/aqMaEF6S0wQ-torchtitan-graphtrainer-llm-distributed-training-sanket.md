---
id: aqMaEF6S0wQ
title: "TorchTitan GraphTrainer: LLM Distributed Training... - Sanket Jayant Purandare & Sherlock Huang"
slug: torchtitan-graphtrainer-llm-distributed-training-sanket
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Sanket Jayant Purandare", "Sherlock Huang"]
channel: "PyTorch Foundation"
duration_min: 46
published_at: 2026-11-12T15:43:26Z
video_id: aqMaEF6S0wQ
url: https://www.youtube.com/watch?v=aqMaEF6S0wQ
youtube_url: https://www.youtube.com/watch?v=aqMaEF6S0wQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# TorchTitan GraphTrainer: LLM Distributed Training... - Sanket Jayant Purandare & Sherlock Huang

**Sanket Jayant Purandare, Sherlock Huang**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `46 min`

[Watch the recording](https://www.youtube.com/watch?v=aqMaEF6S0wQ) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

TorchTitan GraphTrainer: LLM Distributed Training with PyTorch's Compiler Toolkit - Sanket Jayant Purandare & Sherlock Huang

LLM training in PyTorch relies on eager mode or selective torch.compile, with tangled interactions between hooks, autograd, and compilation that resist customization, and on distributed plans hand-picked layer by layer from FSDP, TP, SP, and EP recipes.

GraphTrainer uses a minimal dispatcher-based tracer to capture the full training step (forward, loss, backward) as an FX graph. With compute and communication both explicit, it enables per-tensor activation checkpointing and offloading, fine-grained comp/comm overlap, CUDA Graphs, bitwise-preserving regional Inductor compilation, rank-agnostic precompilation, and graph-based pipeline parallelism, for dense and MoE models on heterogeneous accelerators.

Parallelism comes in two modes over this shared graph substrate. Manual uses TorchTitan-native strategies. Auto uses AutoParallel: given only a device mesh, memory budget, and sample batch, it solves for a strategy directly on the graph via ILP and fast approximations, handles non-SPMD ops like MoE routing through local_map, and auto-fuses collectives. On LLaMA-3 8B (128 H100s) it matches SimpleFSDP+TP latency at 12% less memory, finding strategies nobody writes by hand.
