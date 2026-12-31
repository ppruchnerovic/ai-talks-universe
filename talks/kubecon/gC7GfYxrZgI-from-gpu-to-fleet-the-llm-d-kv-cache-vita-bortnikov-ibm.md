---
id: gC7GfYxrZgI
title: "From GPU to Fleet. The llm-d KV Cache... Vita Bortnikov, IBM Research & Nishtha Jain, Google"
slug: from-gpu-to-fleet-the-llm-d-kv-cache-vita-bortnikov-ibm
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 22
published_at: 2026-11-20T19:59:43Z
video_id: gC7GfYxrZgI
url: https://www.youtube.com/watch?v=gC7GfYxrZgI
youtube_url: https://www.youtube.com/watch?v=gC7GfYxrZgI
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# From GPU to Fleet. The llm-d KV Cache... Vita Bortnikov, IBM Research & Nishtha Jain, Google

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=gC7GfYxrZgI) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From GPU to Fleet. The llm-d KV Cache Hierarchy - Vita Bortnikov, IBM Research & Nishtha Jain, Google

KV cache is the most constrained resource in LLM serving. Keeping it only in GPU memory means every eviction discards expensive computation. But the largest cache tier may already exist — in CPU memory, on disk, or in other pods across the fleet. This session presents the full hierarchy now in llm-d and vLLM. Multi-tier offloading moves evicted KV blocks from GPU HBM to CPU memory to storage, extending effective capacity without recomputation. Peer-to-peer sharing goes further: llm-d tracks cluster-wide locations of reusable prefix data, and the P2P tier in vLLM transfers KV blocks directly between pods — turning the fleet itself into a distributed cache layer. Benchmarks show P2P transfer beats recomputation beyond ~2,000 shared tokens (up to 11x for reused prefixes), and multi-tier caching gave 1.77x capacity and 2.15x throughput on a saturated 16-server deployment. Attendees will learn to reason about locality, transfer cost, and recomputation when choosing cache tiers.
