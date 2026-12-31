---
id: Kdl9o5U_gFA
title: "Rolling Out LLM Inference Engines on Kubernetes: Capacity, Topology, and... Meng Dong & Zihan Zheng"
slug: rolling-out-llm-inference-engines-on-kubernetes-capacity
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 27
published_at: 2026-11-20T01:39:45Z
video_id: Kdl9o5U_gFA
url: https://www.youtube.com/watch?v=Kdl9o5U_gFA
youtube_url: https://www.youtube.com/watch?v=Kdl9o5U_gFA
tags: []
topics: ["Enterprise adoption & strategy", "Inference, serving & GPU infra"]
transcript: false
---

# Rolling Out LLM Inference Engines on Kubernetes: Capacity, Topology, and... Meng Dong & Zihan Zheng

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=Kdl9o5U_gFA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Rolling Out LLM Inference Engines on Kubernetes: Capacity, Topology, and Deployment Verification - Meng Dong & Zihan Zheng, OpenAI

Updating an LLM inference engine is not the same as rolling a stateless Kubernetes service. Each engine deployment carries GPU shape, topology, memory layout, prefill/decode balance, and startup cost. At OpenAI, a deployment preflight pipeline can keep GPU-backed pods pinned for hours during startup, warmup, and validation, creating capacity, scheduling, topology, and rollout challenges for the Kubernetes fleet.

Using the deployment preflight pipeline as a case study, the talk explains how quota, GPU topology, model architecture, cluster readiness, and availability targets become rollout admission checks, and how operators reason about compatible capacity, topology fit, rollback conditions, and blocked updates. Attendees will leave with portable patterns for deploying LLM engines when capacity and topology matter as much as pod readiness.
