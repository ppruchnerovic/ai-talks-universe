---
id: _jb3uLrTa3s
title: "Dropping LLM Inference Cost by Two-Thirds with Open Weights and Kubernetes - Omisha Gupta, AWS"
slug: dropping-llm-inference-cost-by-two-thirds-with-open-weights
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Omisha Gupta"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 27
published_at: 2026-11-20T19:59:02Z
video_id: _jb3uLrTa3s
url: https://www.youtube.com/watch?v=_jb3uLrTa3s
youtube_url: https://www.youtube.com/watch?v=_jb3uLrTa3s
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Dropping LLM Inference Cost by Two-Thirds with Open Weights and Kubernetes - Omisha Gupta, AWS

**Omisha Gupta**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=_jb3uLrTa3s) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Dropping LLM Inference Cost by Two-Thirds with Open Weights and Kubernetes - Omisha Gupta, AWS

Proprietary LLM APIs are convenient — and expensive at scale. For a high-volume, multi-label classification pipeline in production, replacing a managed LLM API with a fine-tuned open-weights model on Kubernetes delivered higher quality at one-third the cost.

The harder problem was the traffic profile: steady baseline most of the day, then surges into thousands of requests per second within minutes. Sizing GPU capacity for the peak wastes money; sizing for the baseline drops requests. The solution lives at the intersection of inference-layer optimization and Kubernetes-native autoscaling.

This session walks through the architecture end to end: QLoRA fine-tuning with Unsloth, vLLM for inference and dynamic batching, speculative decoding for throughput gains at no additional GPU cost, and Karpenter, a CNCF project, for real-time GPU capacity right-sizing.

Attendees leave with a practitioner blueprint for elastic, open-source LLM inference.
