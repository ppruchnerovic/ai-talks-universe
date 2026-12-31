---
id: 64f6eBRVnxE
title: "What the Scheduler Doesn't Know: Why Your Inference Optimizations Aren't Working - Sheetal Sriram"
slug: what-the-scheduler-doesn-t-know-why-your-inference
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: ["Sheetal Sriram"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 19
published_at: 2026-11-20T01:39:41Z
video_id: 64f6eBRVnxE
url: https://www.youtube.com/watch?v=64f6eBRVnxE
youtube_url: https://www.youtube.com/watch?v=64f6eBRVnxE
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# What the Scheduler Doesn't Know: Why Your Inference Optimizations Aren't Working - Sheetal Sriram

**Sheetal Sriram**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=64f6eBRVnxE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

What the Scheduler Doesn't Know: Why Your Inference Optimizations Aren't Working - Sheetal Sriram, Georgia Tech

You've set up KV-cache-aware routing, tuned your batch scheduler, and sized your GPU pods carefully. Latency is still off. Throughput falls short of what benchmarks suggested. The dashboard looks fine.
This talk is about what's actually happening below the Kubernetes layer and how to see it.
CPU scheduling jitter during decode, NUMA-crossing memory traffic eating into KV cache throughput, interrupt affinity defaults quietly inflating time-to-first-token - these aren't theoretical concerns. They show up repeatedly across serving engines and they're invisible to standard cluster observability.
Drawing on experience profiling workloads across different inference engine in both resource-constrained clusters and production deployments, the talk walks through a practical profiling workflow using nvidia-smi dmon, numastat, and eBPF tracers to find where the time is actually going and which Kubernetes scheduling knobs are worth pulling once you know. (No kernel background needed)
