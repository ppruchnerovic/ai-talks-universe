---
id: tYo0tUu32Ak
title: "Beyond Static Pods: Dynamic GPU Sharing and Low-Latency Model Switching for LLM ... - 夕. 王 & J. Duan"
slug: beyond-static-pods-dynamic-gpu-sharing-and-low-latency
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 34
published_at: 2026-09-24T20:34:23Z
video_id: tYo0tUu32Ak
url: https://www.youtube.com/watch?v=tYo0tUu32Ak
youtube_url: https://www.youtube.com/watch?v=tYo0tUu32Ak
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond Static Pods: Dynamic GPU Sharing and Low-Latency Model Switching for LLM ... - 夕. 王 & J. Duan

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `34 min`

[Watch the recording](https://www.youtube.com/watch?v=tYo0tUu32Ak) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Kubernetes revolutionized microservice orchestration, but Model-as-a-Service exposes a fundamental gap, where MaaS must handle thousands of heterogeneous models and extreme request variability on expensive GPU clusters while meeting strict TTFT/TPOT SLOs. At a large scale inference platform, traditional Kubernetes abstractions prove too coarse-grained: Pod-level model switching takes tens of seconds and idle GPUs remain occupied by inactive models.

We present Fast Model Actuation (FMA), an llm-d incubation project decoupling resource declaration from execution via Dual Pods. A server-requesting Pod holds GPU quota while a server-providing Pod runs inference, dynamically accessing the allocated GPU. Combined with vLLM sleep/wake for fast wake-up and a persistent Multi-Instance Launcher that creates inference subprocesses dynamically, switching drops from minutes to seconds, enabling time-division GPU sharing.

We cover the design, architecture, technical implementation and a demo.
