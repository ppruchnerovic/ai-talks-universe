---
id: XbvA-VV0SPo
title: "VLLM KV Cache Management: From Cache Reuse To Agent Scenario Optimization - Mengqing Cao & 玺源 王"
slug: vllm-kv-cache-management-from-cache-reuse-to-agent-scenario
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 34
published_at: 2026-09-24T20:35:02Z
video_id: XbvA-VV0SPo
url: https://www.youtube.com/watch?v=XbvA-VV0SPo
youtube_url: https://www.youtube.com/watch?v=XbvA-VV0SPo
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# VLLM KV Cache Management: From Cache Reuse To Agent Scenario Optimization - Mengqing Cao & 玺源 王

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `34 min`

[Watch the recording](https://www.youtube.com/watch?v=XbvA-VV0SPo) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

As LLM Agents proliferate, the conflict between surging KV Cache and limited VRAM in multi-turn dialogues and tool-chaining has become a key bottleneck. This session shares proven vLLM practices to support longer contexts and higher concurrency under resource constraints.
To address this, vLLM leverages two core mechanisms: Prefix Caching for block-hash-based reuse of common task data (prompts, RAG, history), and KV Offloading to maximize utilization via a three-tier fallback system (LRU, CPU offloading, and ARC policies).
We also explore future roadmap: semantic-aware KV compression based on attention scores, priority-based scheduling for Agent task dependencies, and cross-session prefix sharing. Attendees will understand vLLM’s KV Cache trade-offs, master metrics like Prefix Cache Hit Rate, and preview the evolution of cache optimization for Agent-driven workloads.
