---
id: -5gmLoBnfWw
title: "From Zero to GPU Cloud: 12 months building Mistral Compute on top of... Léonard Suslian, Mistral AI"
slug: from-zero-to-gpu-cloud-12-months-building-mistral-compute
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 36
published_at: 2026-11-20T20:07:25Z
video_id: -5gmLoBnfWw
url: https://www.youtube.com/watch?v=-5gmLoBnfWw
youtube_url: https://www.youtube.com/watch?v=-5gmLoBnfWw
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# From Zero to GPU Cloud: 12 months building Mistral Compute on top of... Léonard Suslian, Mistral AI

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `36 min`

[Watch the recording](https://www.youtube.com/watch?v=-5gmLoBnfWw) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From Zero to GPU Cloud: 12 months building Mistral Compute on top of Open Source - Léonard Suslian, Mistral AI

In July 2025, Mistral started building a sovereign AI cloud from scratch. Five months later, our first GB200/GB300 cluster was in production. We did it by standing on the shoulders of CNCF and adjacent projects: ClusterAPI, Metal3, Kamaji, Sveltos, and Slinky (Slurm-on-Kubernetes), assembled together with our own operators. This talk is a one-year production retrospective. We will walk through the architecture (management cluster, multi-tenant control planes, bare-metal provisioning) and all the abstraction we built on top of it, then dive into the surprises: scaling etcd past 4,000 nodes, assisting in the arm64 support on Metal3, fleet monitoring, network management, and the operational reality of BMCs, Redfish, and NVL72 racks when you come from a "cloud-native" background. Attendees will leave with a concrete reference architecture for KaaS on bare metal, and an honest list of the potholes between a kind cluster and a 4,600 node GPU fleet.
