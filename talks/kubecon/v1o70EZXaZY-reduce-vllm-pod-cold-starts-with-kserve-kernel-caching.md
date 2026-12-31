---
id: v1o70EZXaZY
title: "Reduce vLLM Pod Cold Starts with KServe Kernel Caching - Jooho Lee & Vishwa Hiren Gandhi"
slug: reduce-vllm-pod-cold-starts-with-kserve-kernel-caching
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Jooho Lee", "Vishwa Hiren Gandhi"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:06:05Z
video_id: v1o70EZXaZY
url: https://www.youtube.com/watch?v=v1o70EZXaZY
youtube_url: https://www.youtube.com/watch?v=v1o70EZXaZY
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Reduce vLLM Pod Cold Starts with KServe Kernel Caching - Jooho Lee & Vishwa Hiren Gandhi

**Jooho Lee, Vishwa Hiren Gandhi**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=v1o70EZXaZY) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Reduce vLLM Pod Cold Starts with KServe Kernel Caching - Jooho Lee, Red Hat & Vishwa Hiren Gandhi, Oracle

What is causing slow cold starts in Kubernetes-based LLM serving systems beyond model loading?

In Kubernetes-based LLM serving, we often blame cold starts entirely on model loading. In reality, a large part of the delay comes from GPU kernel compilation. Even with model weights cached, kernels are recompiled from scratch on every new pod, even on every pod restart
In this talk, we share a practical KServe-based solution that captures the compiled GPU kernels during the initial cold start, stores them as signed OCI artifacts, and caches them alongside the LLMInferenceService.

New pods can then load these pre-compiled kernels at runtime, skipping redundant compilation during scale-out. In our tests under burst traffic, this approach reduced vLLM pod readiness time by 30–70%, depending on model size and GPU type.

If you're an AI platform engineer who is running large language models on Kubernetes, you will learn how kernel-level caching can be integrated into your serving stack.
