---
id: oZ4OSY97Kdw
title: "Miles: Enterprise-facing Agentic RL Framework - Yueming Yuan"
slug: miles-enterprise-facing-agentic-rl-framework-yueming-yuan
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yueming Yuan"]
channel: "PyTorch Foundation"
duration_min: 23
published_at: 2026-11-12T15:41:29Z
video_id: oZ4OSY97Kdw
url: https://www.youtube.com/watch?v=oZ4OSY97Kdw
youtube_url: https://www.youtube.com/watch?v=oZ4OSY97Kdw
tags: []
topics: ["Agents & orchestration", "Training, fine-tuning & model building"]
transcript: false
---

# Miles: Enterprise-facing Agentic RL Framework - Yueming Yuan

**Yueming Yuan**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=oZ4OSY97Kdw) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Miles: Enterprise-facing Agentic RL Framework - Yueming Yuan

Miles is an enterprise-facing agentic RL framework for large-scale post-training on PyTorch. As LLM post-training moves from single-turn reward optimization to multi-turn, tool-using, production-grade agents, RL systems must support larger models, longer rollouts, heterogeneous clusters, and continuous iteration without sacrificing stability or debuggability.

This talk introduces the design of Miles and the engineering lessons behind building an RL framework for real enterprise workloads. We will cover its end-to-end training stack for SFT, LoRA SFT/RL, and agentic RL; scalable rollout generation for multi-turn tool-use environments; and integrations with PyTorch, Megatron, and Ray for distributed training. We will also discuss key system techniques such as unified low-precision training across BF16/FP8/MXFP8/INT4, stable MoE RL with rollout/routing consistency, speculative rollout acceleration, and extensible plug-points for custom models, rewards, environments, and deployment pipelines.

Together these make Miles suitable for large-scale post-training and production-level agent workloads. We will share what worked, what was hard, and where Miles is headed.
