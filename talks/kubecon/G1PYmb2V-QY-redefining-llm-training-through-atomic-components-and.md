---
id: G1PYmb2V-QY
title: "Redefining LLM Training Through Atomic Components and Serverless TaaS - Tan Pei Xiang"
slug: redefining-llm-training-through-atomic-components-and
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Tan Pei Xiang"]
channel: "PyTorch Foundation"
duration_min: 39
published_at: 2026-09-24T20:35:39Z
video_id: G1PYmb2V-QY
url: https://www.youtube.com/watch?v=G1PYmb2V-QY
youtube_url: https://www.youtube.com/watch?v=G1PYmb2V-QY
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: false
---

# Redefining LLM Training Through Atomic Components and Serverless TaaS - Tan Pei Xiang

**Tan Pei Xiang**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `39 min`

[Watch the recording](https://www.youtube.com/watch?v=G1PYmb2V-QY) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

RL (e.g., GRPO) is vital for LLM reasoning, yet current tools are either too rigid or engineering-heavy. Twinkle, co-developed by ModelScope and China Merchants Bank, offers a breakthrough via:
- Atomic Design: Orchestrate RL loops in ~150 lines. Swap modules (Reward/Loss) like Lego without touching the core.
- C-S Architecture: Decouples algorithm semantics from GPU orchestration (torchrun/Ray/HTTP).
- Serverless TaaS: Multi-tenant LoRA pools enable 8+ concurrent tasks on one base model, maximizing resource utility.
As a superset of the Tinker API, Twinkle supports FSDP2 and Megatron backends. It solves the flexibility-scale trade-off, enabling true "Training-as-a-Service." We will explore its architecture, rapid GRPO/DPO integration, and financial sector case studies, concluding with the shift toward "micro-service training" for Agent RL.
