---
id: XiALpGgNC20
title: "Prefill Here, Decode There: Kubernetes-Native LLM Inference Disaggregation... Andy Zhang & Linbo He"
slug: prefill-here-decode-there-kubernetes-native-llm-inference
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T01:39:45Z
video_id: XiALpGgNC20
url: https://www.youtube.com/watch?v=XiALpGgNC20
youtube_url: https://www.youtube.com/watch?v=XiALpGgNC20
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Prefill Here, Decode There: Kubernetes-Native LLM Inference Disaggregation... Andy Zhang & Linbo He

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=XiALpGgNC20) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Prefill Here, Decode There: Kubernetes-Native LLM Inference Disaggregation with KAITO and llm-d - Andy Zhang & Linbo He, Microsoft

The problem: P/D disaggregation improves LLM serving efficiency by 30-60% on prefill-heavy workloads, but infrastructure complexity is brutal — routing sidecars, NIXL KV transfer, ZMQ discovery, port management, scheduling profiles, and independent autoscaling all need correct orchestration.

llm-d offers Kubernetes-native P/D routing via Gateway API but requires manual StatefulSet config, sidecar injection, and env var plumbing.

KAITO's MultiRoleInference CRD bridges this gap: a declarative layer orchestrating llm-d components automatically. One CRD generates prefill/decode StatefulSets with correct port assignments, NIXL env vars, decode-only sidecar injection, InferencePool with proper targetPort, EPP plugin chain, and KEDA ScaledObjects per role.

We'll show eval data: TTFT reduction, throughput gains, and autoscaling behavior under mixed workloads.
