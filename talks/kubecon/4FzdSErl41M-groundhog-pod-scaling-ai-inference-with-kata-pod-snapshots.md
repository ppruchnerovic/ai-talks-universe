---
id: 4FzdSErl41M
title: "Groundhog Pod: Scaling AI Inference with Kata Pod Snapshots - David Justice & Roaa Sakr, Microsoft"
slug: groundhog-pod-scaling-ai-inference-with-kata-pod-snapshots
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["David Justice", "Roaa Sakr"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:04:24Z
video_id: 4FzdSErl41M
url: https://www.youtube.com/watch?v=4FzdSErl41M
youtube_url: https://www.youtube.com/watch?v=4FzdSErl41M
tags: []
topics: ["Enterprise adoption & strategy", "Inference, serving & GPU infra"]
transcript: false
---

# Groundhog Pod: Scaling AI Inference with Kata Pod Snapshots - David Justice & Roaa Sakr, Microsoft

**David Justice, Roaa Sakr**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=4FzdSErl41M) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Groundhog Pod: Scaling AI Inference with Kata Pod Snapshots - David Justice & Roaa Sakr, Microsoft

When a Kubernetes cluster needs another inference replica, the clock starts. Image pull, model download, CUDA initialization, tensor loading. For large models, that takes minutes. The alternative, pre-warming GPU pods, trades latency for cost. Neither scales.

This session presents a better path. The speakers show how they extended Kata Containers and Cloud Hypervisor to snapshot an entire pod VM, including GPU state, after model initialization. New pods restore in seconds. Because Kata runs each pod in a VM, the snapshot captures everything at once, a clean boundary that process-level checkpointing cannot match.

The talk covers snapshot-capable Kata architecture, GPU state capture, and tradeoffs in snapshot size and restore latency. Attendees will see startup times move from minutes to seconds and learn how copy-on-write keeps density high. The session also explores how VM isolation opens a path to confidential containers, keeping model weights invisible to infrastructure operators.
