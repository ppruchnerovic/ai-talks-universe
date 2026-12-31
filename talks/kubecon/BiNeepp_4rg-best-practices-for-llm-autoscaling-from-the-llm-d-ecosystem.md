---
id: BiNeepp_4rg
title: "Best Practices for LLM Autoscaling from the llm-d Ecosystem - Jiazhou Gao & Abhishek Malvankar"
slug: best-practices-for-llm-autoscaling-from-the-llm-d-ecosystem
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: ["Jiazhou Gao", "Abhishek Malvankar"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 24
published_at: 2026-11-20T01:39:41Z
video_id: BiNeepp_4rg
url: https://www.youtube.com/watch?v=BiNeepp_4rg
youtube_url: https://www.youtube.com/watch?v=BiNeepp_4rg
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Best Practices for LLM Autoscaling from the llm-d Ecosystem - Jiazhou Gao & Abhishek Malvankar

**Jiazhou Gao, Abhishek Malvankar**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=BiNeepp_4rg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Best Practices for LLM Autoscaling from the llm-d Ecosystem - Jiazhou Gao, Anthropic & Abhishek Malvankar, IBM Research

As LLM inference moves from demos to production, traditional Kubernetes autoscaling patterns are breaking down. GPU utilization stays pegged at high values even when systems are near failure, cold starts take minutes, and KV cache pressure can silently degrade latency long before HPA reacts. Modern inference stacks need autoscaling that is workload-aware, SLO-aware, and hardware-aware.
Queue depth, KV cache utilization, TTFT, and request saturation are more reliable scaling signals than raw GPU utilization. In this talk, we present practical best practices for building production-grade autoscaling for LLM inference on Kubernetes, based on recent research and lessons from heterogeneous inference serving systems in the llm-d ecosystem. We will show how proactive scaling on these signals reduces request failures and improves GPU KV cache utilization.
