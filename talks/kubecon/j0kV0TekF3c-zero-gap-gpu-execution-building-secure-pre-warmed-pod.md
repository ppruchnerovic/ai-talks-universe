---
id: j0kV0TekF3c
title: "Zero-Gap GPU Execution: Building Secure, Pre-Warmed Pod Runtimes... Ankit Goyal & Cong Gu, LinkedIn"
slug: zero-gap-gpu-execution-building-secure-pre-warmed-pod
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 32
published_at: 2026-11-20T20:13:24Z
video_id: j0kV0TekF3c
url: https://www.youtube.com/watch?v=j0kV0TekF3c
youtube_url: https://www.youtube.com/watch?v=j0kV0TekF3c
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Zero-Gap GPU Execution: Building Secure, Pre-Warmed Pod Runtimes... Ankit Goyal & Cong Gu, LinkedIn

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `32 min`

[Watch the recording](https://www.youtube.com/watch?v=j0kV0TekF3c) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Zero-Gap GPU Execution: Building Secure, Pre-Warmed Pod Runtimes for High-Velocity AI Agents - Ankit Goyal & Cong Gu, LinkedIn

The rise of AI agents is breaking traditional ML infrastructure. While human experimentation is measured in hours, agents researching new model architectures and running hyperparameter sweeps shrink this to minutes. When running 24/7, Kubernetes pod spin-up times and GPU bottlenecks hinder agentic velocity.
In this talk, we’ll explore how to build high-velocity agentic infrastructure using Kubernetes, Volcano, and HAMi. We’ll cover techniques including:

- No-Gap GPU Execution: "Firepool", maintaining warm GPU pods for near-instant launches including zero gap job launches on GPUs.
- Secure Agentic Harness: A workflow based Sidecar pattern isolating untrusted AI logic from credentials.
- Fault-Tolerant Persistence: Mechanisms to recover state if an agent pod gets disrupted.
- Cross-Run Agent Memory: Shared context patterns injecting state across multiple agent runs.

Attendees will leave with strategies to scale 24/7 agentic K8s workloads
