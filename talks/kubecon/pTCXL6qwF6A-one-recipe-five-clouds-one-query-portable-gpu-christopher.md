---
id: pTCXL6qwF6A
title: "One Recipe, Five Clouds, One Query: Portable GPU... Christopher Haar, Upbound & Yuan Chen, NVIDIA"
slug: one-recipe-five-clouds-one-query-portable-gpu-christopher
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:10:25Z
video_id: pTCXL6qwF6A
url: https://www.youtube.com/watch?v=pTCXL6qwF6A
youtube_url: https://www.youtube.com/watch?v=pTCXL6qwF6A
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# One Recipe, Five Clouds, One Query: Portable GPU... Christopher Haar, Upbound & Yuan Chen, NVIDIA

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=pTCXL6qwF6A) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

One Recipe, Five Clouds, One Query: Portable GPU Configuration with a Queryable Audit Layer - Christopher Haar, Upbound & Yuan Chen, NVIDIA

Every cloud ships its own GPU taints, network plugin, storage class, and "don't forget this annotation" footgun. Most platform teams respond by forking their config per provider; and then nobody can answer "what driver version is actually deployed to prod in GKE?" without running Helm or kubectl against a live cluster.

In this talk, we'll show a criteria-driven recipe model (service × accelerator × OS × intent × platform) that generates Helm bundles for EKS, GKE, AKS, OCI, and CoreWeave from one library and a jq-style selector grammar that queries the hydrated result like a database. Live: three commands, three providers, one diff exposing exactly what's portable. Then one-line command answers the same question across every environment without touching a cluster.

Attendees leave with a pattern for cross-cloud GPU configuration that auditors, FinOps, and SRE can actually inspect: no per-cloud forks, no write-only GitOps repos.
