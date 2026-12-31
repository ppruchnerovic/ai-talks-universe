---
id: upVOpiJtGEE
title: "Primus Tuning: Hybrid Projection and Agentic Search for Distributed Training - A. Raina & P. Razaghi"
slug: primus-tuning-hybrid-projection-and-agentic-search-for
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["A. Raina", "P. Razaghi"]
channel: "PyTorch Foundation"
duration_min: 23
published_at: 2026-11-12T15:43:26Z
video_id: upVOpiJtGEE
url: https://www.youtube.com/watch?v=upVOpiJtGEE
youtube_url: https://www.youtube.com/watch?v=upVOpiJtGEE
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Primus Tuning: Hybrid Projection and Agentic Search for Distributed Training - A. Raina & P. Razaghi

**A. Raina, P. Razaghi**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=upVOpiJtGEE) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Primus Tuning: Hybrid Projection and Agentic Search for Distributed Training - Anshu Raina & Peyman Razaghi, AMD

Configuring distributed LLM training is a combinatorial nightmare: TP, PP, EP, CP, DP, micro-batch, recomputation, sharding, and overlap all interact, and one wrong byte of activation accounting separates best-in-class throughput from OOM, yet good recipes are still found by burning multi-node GPU-hours on crashes. The Primus Tuning Agent closes that loop on a single node: its hybrid projection engine measures compute, communication, and memory on as few as one GPU, then analytically reconstructs cross-node collectives, FSDP overlap, and the pipeline schedule to project throughput and peak memory at the multi-node target, with a CPU-only mode for pre-silicon planning. Scoring any candidate in seconds, it also drives a search loop where a seed planner sweeps single axes, an LLM phase proposes cross-axis combinations, and the memory projection pre-filters OOM candidates before any GPU runs. On Llama 3.1 and Mixtral 8x22B across two GPU generations, projections stay within ~10% of measured throughput, and on Mixtral 8x22B the agent beats the published 4-node BF16 reference by +27% in under 30 minutes on a single node, with no hand-written configs and no full-cluster profiling.
