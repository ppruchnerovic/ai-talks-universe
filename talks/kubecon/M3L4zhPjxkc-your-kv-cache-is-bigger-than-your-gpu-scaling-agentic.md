---
id: M3L4zhPjxkc
title: "Your KV Cache Is Bigger Than Your GPU: Scaling Agentic Inference with... Kfir Toledo & Nishtha Jain"
slug: your-kv-cache-is-bigger-than-your-gpu-scaling-agentic
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T01:39:45Z
video_id: M3L4zhPjxkc
url: https://www.youtube.com/watch?v=M3L4zhPjxkc
youtube_url: https://www.youtube.com/watch?v=M3L4zhPjxkc
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Your KV Cache Is Bigger Than Your GPU: Scaling Agentic Inference with... Kfir Toledo & Nishtha Jain

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=M3L4zhPjxkc) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Your KV Cache Is Bigger Than Your GPU: Scaling Agentic Inference with Networked Storage - Kfir Toledo, IBM Research & Nishtha Jain, Google

Agentic workflows push context lengths past 100K tokens per session, and at production concurrency the KV cache outgrows GPU HBM by orders of magnitude. The default response is to recompute prefills, burning GPU cycles on work already done. The bottleneck isn't compute. It's that there's nowhere to keep the cache.

llm-d, the CNCF Sandbox project for K8s-native vLLM, treats networked storage as a first-class KV tier. In this joint IBM Research + Google Cloud session, we share what we learned shipping the storage tier: a POSIX FS connector validated on Google Cloud Managed Lustre, IBM Storage Scale, and Ceph; GPU Direct Storage that skips the CPU; and an object store backend via NVIDIA NIXL.

We benchmark throughput, latency tails, and concurrency across all three. You leave knowing how storage choices boost inference throughput, how to size storage for systems holding 1+ billion KV tokens, and when storage offload pays off versus when GPU memory still wins.
