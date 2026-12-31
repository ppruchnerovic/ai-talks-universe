---
id: oRNeoX0zb4A
title: "Feeding the GPU: Streaming Data into Training,... Dheeraj Kapur & Deepak Choudhary, NVIDIA"
slug: feeding-the-gpu-streaming-data-into-training-dheeraj-kapur
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T20:10:28Z
video_id: oRNeoX0zb4A
url: https://www.youtube.com/watch?v=oRNeoX0zb4A
youtube_url: https://www.youtube.com/watch?v=oRNeoX0zb4A
tags: []
topics: ["Data engineering & MLOps", "Inference, serving & GPU infra"]
transcript: false
---

# Feeding the GPU: Streaming Data into Training,... Dheeraj Kapur & Deepak Choudhary, NVIDIA

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=oRNeoX0zb4A) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Feeding the GPU: Streaming Data into Training, Lakehouse, and Serving without the Serialization Tax - Dheeraj Kapur & Deepak Choudhary, NVIDIA

Every AI and analytics system pays the same hidden cost: moving streaming data from where it's produced to where it's used — GPUs for training, tables for analytics, indexes for serving. The usual path re-serializes every row (JSON, protobuf) and grows a separate pipeline per destination. We show a different foundation, running in production on Kubernetes: keep data columnar end-to-end with Apache Arrow, and move it once over Arrow Flight. One write from a producer becomes durable, then lands everywhere it's needed — into GPU memory with no copy, into Delta Lake and Iceberg tables, and into serving systems like Pinot and ClickHouse. Because nothing is re-serialized on the hot path, moving data barely uses CPU; the real work is durability and commit. We cover the fundamentals — columnar transport, decoupling acks from slow sinks, idempotent commits, recovery after pod failure — and share real numbers from a multi-tenant cluster.
