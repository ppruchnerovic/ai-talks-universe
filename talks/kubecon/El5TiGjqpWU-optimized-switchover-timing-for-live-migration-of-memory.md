---
id: El5TiGjqpWU
title: "Optimized Switchover Timing for Live Migration of Memory-Intensive Workloads - Aseef Imran, Red Hat"
slug: optimized-switchover-timing-for-live-migration-of-memory
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Aseef Imran"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T20:06:08Z
video_id: El5TiGjqpWU
url: https://www.youtube.com/watch?v=El5TiGjqpWU
youtube_url: https://www.youtube.com/watch?v=El5TiGjqpWU
tags: []
topics: []
transcript: false
---

# Optimized Switchover Timing for Live Migration of Memory-Intensive Workloads - Aseef Imran, Red Hat

**Aseef Imran**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=El5TiGjqpWU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Optimized Switchover Timing for Live Migration of Memory-Intensive Workloads - Aseef Imran, Red Hat

Most migrations just work: pre-copy converges, downtime targets hit, and nobody notices. The painful ones are growing more common: write-heavy databases, AI workloads, and large in-memory caches where remaining bytes plateau and oscillate, wasting bandwidth and extending migration time.

Migration orchestrators today use blunt tools: static timeouts, stepwise downtime ramps, or other naive heuristics. None ask: "when is the best time to trigger switchover?"

Li et al. proposed using a local minimum in remaining dirty data to decide switchover timing, but assumed a static workload and left phase shifts as future work. We extend their idea with three key extensions: a stall margin, iterative relaxation, and a time-based window. On write-heavy Redis workloads, this cut switchover downtime by up to 5x with lower variance; gains are workload-dependent. Attendees leave with a reusable pattern for timing switchover in any KVM-based orchestrator.
