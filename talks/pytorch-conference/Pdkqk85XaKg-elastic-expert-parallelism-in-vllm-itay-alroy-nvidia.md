---
id: Pdkqk85XaKg
title: "Elastic Expert Parallelism in VLLM - Itay Alroy, NVIDIA"
slug: elastic-expert-parallelism-in-vllm-itay-alroy-nvidia
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Itay Alroy"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-11-12T15:43:26Z
video_id: Pdkqk85XaKg
url: https://www.youtube.com/watch?v=Pdkqk85XaKg
youtube_url: https://www.youtube.com/watch?v=Pdkqk85XaKg
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Elastic Expert Parallelism in VLLM - Itay Alroy, NVIDIA

**Itay Alroy**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=Pdkqk85XaKg) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Elastic Expert Parallelism in VLLM - Itay Alroy, NVIDIA

Expert parallelism (EP) is fundamental to efficient serving for Mixture-of-Experts (MoE) models. WideEP, where EP spans many workers, expands KV cache capacity and enables high concurrency and long-context workloads. Until recently, EP in vLLM was static: once a deployment started, it could not scale up to handle higher load or scale down to reduce GPU usage without a restart. Elastic Expert Parallelism addresses this by letting vLLM add or remove workers at runtime and redistribute experts across the updated worker set with minimal interruption to serving.

This session will present the design of Elastic EP in vLLM: architecture, key implementation details, open challenges, and future roadmap. It will examine what must happen when EP size changes: communication topologies must be reconfigured, CUDA graphs recaptured, expert placement rebalanced through the EP Load Balancer (EPLB), and weights transferred to new GPUs. The talk will also describe how reconfiguration is coordinated with model forward execution, how Elastic EP lays the groundwork for fault-tolerant MoE deployments, and how NIXL EP enables grow/shrink under live traffic, fault detection, reporting, and recovery."
