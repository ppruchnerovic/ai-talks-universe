---
id: Pf3Us20bfow
title: "Fine-Tuning a Vision Language Model Across Hundreds of GPUs on Kubernetes - Phelipe Fabres, AWS"
slug: fine-tuning-a-vision-language-model-across-hundreds-of-gpus
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Phelipe Fabres"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 32
published_at: 2026-11-20T20:09:10Z
video_id: Pf3Us20bfow
url: https://www.youtube.com/watch?v=Pf3Us20bfow
youtube_url: https://www.youtube.com/watch?v=Pf3Us20bfow
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: false
---

# Fine-Tuning a Vision Language Model Across Hundreds of GPUs on Kubernetes - Phelipe Fabres, AWS

**Phelipe Fabres**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `32 min`

[Watch the recording](https://www.youtube.com/watch?v=Pf3Us20bfow) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Fine-Tuning a Vision Language Model Across Hundreds of GPUs on Kubernetes - Phelipe Fabres, AWS

This session presents a production architecture orchestrating 252 GPUs across 21 multi-GPU nodes on Kubernetes to fine-tune a domain-specific Vision Language Model on 50–80 TB of multilingual document data.

We cover: (1) Topology-aware scheduling — co-locating pods on NVSwitch-connected nodes and gang-scheduling with Volcano for all-or-nothing job placement. (2) High-bandwidth networking — configuring RDMA interfaces as secondary networks via Multus CNI and tuning NCCL for optimal cross-node all-reduce. (3) Data pipeline — streaming tens of terabytes through OCR, enrichment, and tokenization using parallel Kubernetes jobs. (4) Failure recovery — checkpoint-resume strategies, health-check sidecars for silent GPU errors, and automatic restart logic.

Attendees planning GPU-intensive training on Kubernetes will leave with a practical blueprint covering scheduling, networking, storage, and failure handling patterns.
