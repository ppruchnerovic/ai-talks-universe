---
id: Mv8CDV4jpJM
title: "A Shared KV Cache for vLLM: Reuse, Failover, and Elastic... Mert Toslali & Dipanwita Guhathakurta"
slug: a-shared-kv-cache-for-vllm-reuse-failover-and-elastic-mert
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 19
published_at: 2026-11-20T01:39:45Z
video_id: Mv8CDV4jpJM
url: https://www.youtube.com/watch?v=Mv8CDV4jpJM
youtube_url: https://www.youtube.com/watch?v=Mv8CDV4jpJM
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# A Shared KV Cache for vLLM: Reuse, Failover, and Elastic... Mert Toslali & Dipanwita Guhathakurta

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=Mv8CDV4jpJM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

A Shared KV Cache for vLLM: Reuse, Failover, and Elastic Scaling - Mert Toslali & Dipanwita Guhathakurta, IBM Research

In production vLLM, every replica owns its own KV cache by default. Replicas with overlapping prefixes each build their own copy, duplicating prefill across the fleet. When a replica fails, its in-flight requests recompute from the first token. When the autoscaler removes a replica, its warm cache goes with it; new replicas spin up cold.

The shift is to make the KV cache a property of the deployment, not the replica. A shared pool, external to the replicas and reachable by every vLLM instance, holds the cache for the fleet. Overlapping prefixes resolve to the same blocks; a failed replica's KV remains for siblings to claim; elastic events preserve fleet warmth.

This session presents the architecture of a shared KV-cache pool for vLLM: how a single pool serves the fleet, how a surviving replica claims a failed peer's blocks, and how Kubernetes scaling events preserve cache across elastic transitions. We close on where shared pools pay off, and where a per-replica pool still wins.  Authors: Mengmei Ye and Chen Wang, IBM Research.
