---
id: Gw1kY1vp21k
title: "Anthropic’s Kubernetes Scheduler for Frontier AI: What Worked, What Broke - Decheng Dai, Anthropic"
slug: anthropics-kubernetes-scheduler-for-frontier-ai-what-worked
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Decheng Dai"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T19:59:43Z
video_id: Gw1kY1vp21k
url: https://www.youtube.com/watch?v=Gw1kY1vp21k
youtube_url: https://www.youtube.com/watch?v=Gw1kY1vp21k
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Anthropic’s Kubernetes Scheduler for Frontier AI: What Worked, What Broke - Decheng Dai, Anthropic

**Decheng Dai**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=Gw1kY1vp21k) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Anthropic’s Kubernetes Scheduler for Frontier AI: What Worked, What Broke - Decheng Dai, Anthropic

A TPU on the wrong torus coordinate is worthless. So is one GPU placed outside its NVLink island. For frontier training, where a pod lands matters as much as whether it lands at all. And they have to land as a gang: every pod in the job on contiguous hardware, or none at all. The default scheduler scores pods one at a time and has no vocabulary for "all 256 of these, on contiguous hardware, or none."

This is Anthropic's account of building the scheduler that does and how we kept it fast as clusters grew toward GKE's 65K node limit. Part one is design: modeling interconnect topology as first-class scheduling domains, gang admission with graceful eviction, capacity allocation, and defragmentation. Part two is the performance story - the optimizations that brought average processing time to under 3ms per job: gating expensive affinity checks behind cheap predicates, efficient resource accounting, and caching infeasibility verdicts.
