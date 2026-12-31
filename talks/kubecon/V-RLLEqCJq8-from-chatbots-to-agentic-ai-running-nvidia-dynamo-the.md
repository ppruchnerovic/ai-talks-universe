---
id: V-RLLEqCJq8
title: "From Chatbots To Agentic AI: Running NVIDIA Dynamo the Kubernetes Way - Xianglong Lu & Bo Chu"
slug: from-chatbots-to-agentic-ai-running-nvidia-dynamo-the
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Xianglong Lu", "Bo Chu"]
channel: "PyTorch Foundation"
duration_min: 38
published_at: 2026-09-24T20:35:43Z
video_id: V-RLLEqCJq8
url: https://www.youtube.com/watch?v=V-RLLEqCJq8
youtube_url: https://www.youtube.com/watch?v=V-RLLEqCJq8
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# From Chatbots To Agentic AI: Running NVIDIA Dynamo the Kubernetes Way - Xianglong Lu & Bo Chu

**Xianglong Lu, Bo Chu**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `38 min`

[Watch the recording](https://www.youtube.com/watch?v=V-RLLEqCJq8) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Agentic AI is redefining inference on Kubernetes. Long tool-call workflows create sustained KV-cache pressure; parallel subagents need shared prefixes and consistent routing; and sessions must survive pod/GPU failures without losing context. Prefill–decode disaggregation is becoming a baseline, while multimodal pipelines push architectures toward multi-stage EPD-style decomposition and more stateful coordination.

This talk shares production lessons from running agentic inference on Kubernetes with NVIDIA Dynamo for cache-aware routing and disaggregated serving, and RoleBasedGroup (RBG) for stateful continuity, discovery, and role/unit coordination across pipeline stages. We compare deployment patterns (Dynamo-native vs RBG), what broke under cache contention and partial failures, and how we modeled routing, session continuity, recovery, and observability in Kubernetes-native ways.
