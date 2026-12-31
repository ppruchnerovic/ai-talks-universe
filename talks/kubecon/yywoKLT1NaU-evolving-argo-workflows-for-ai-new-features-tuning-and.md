---
id: yywoKLT1NaU
title: "Evolving Argo Workflows for AI: New Features, Tuning, and Multi-Tenant Isolation - S. Tian & Y. Su"
slug: evolving-argo-workflows-for-ai-new-features-tuning-and
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["S. Tian", "Y. Su"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-09-24T20:36:39Z
video_id: yywoKLT1NaU
url: https://www.youtube.com/watch?v=yywoKLT1NaU
youtube_url: https://www.youtube.com/watch?v=yywoKLT1NaU
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Evolving Argo Workflows for AI: New Features, Tuning, and Multi-Tenant Isolation - S. Tian & Y. Su

**S. Tian, Y. Su**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=yywoKLT1NaU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Over the past year, Argo Workflows adoption in AI has surged, particularly in China. Key adopters include BYD, which runs autonomous driving pipelines on Argo, and Qwen3-Coder-Next, which models agentic coding tasks as Argo workflows in its technical report.

As engineers responsible for scaling Argo Workflows in these production environments, we share our insights from operating it as the control plane for large-scale AI pipelines.

We will cover:
• Argo Workflows in Emerging Scenarios: Mapping core capabilities and execution models to autonomous driving, LLM fine-tuning, and agentic coding.
• New Features and Tuning: Recent community enhancements for large-scale workloads, and practical controller tuning patterns for concurrency and queue management.
• Data Isolation and Secure Access: Managing multi-tenant pipelines with per-replica, object-storage-backed volumes, and workflow-aware storage policies so each branch, step, or agent accesses only its own data subset.
