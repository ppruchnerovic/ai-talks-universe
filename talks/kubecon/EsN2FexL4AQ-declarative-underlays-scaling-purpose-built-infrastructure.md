---
id: EsN2FexL4AQ
title: "Declarative Underlays: Scaling Purpose-Built Infrastructure(Clusters)... HanSol Park & Kangsub Song"
slug: declarative-underlays-scaling-purpose-built-infrastructure
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 31
published_at: 2026-09-24T20:34:16Z
video_id: EsN2FexL4AQ
url: https://www.youtube.com/watch?v=EsN2FexL4AQ
youtube_url: https://www.youtube.com/watch?v=EsN2FexL4AQ
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Declarative Underlays: Scaling Purpose-Built Infrastructure(Clusters)... HanSol Park & Kangsub Song

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=EsN2FexL4AQ) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Declarative Underlays: Scaling Purpose-Built Infrastructure(Clusters) for OpenStack with Cluster API - HanSol Park, Samsung SDS & Kangsub Song, Samsung SDS

OpenStack and k8s were once considered separate ecosystems, but today many operators run OpenStack on top of Kubernetes to get the benefits of both worlds.

We have taken that integration a step further by leveraging Cluster API (CAPI)
to declaratively create/manage clusters, each tuned for a specific need (hardware/software)
(AI clusters /w GPUs, high-speed networking cluster, dedicated storage, etc.).

The underlay becomes a set of clusters that can be re-balanced on demand,
delivering true cloud-native agility to the physical layer.

In this session, we will focus on production-proven architecture that:
Declarative underlay clusters – repeatable, version-controlled provisioning.
Isolates specialized hardware – Cluster for (AI, Compute, Network) without interfering with other workloads
Dynamically rebalances resources – migrate idle nodes (GPUs) between clusters
Integrates OpenStack services
Operates at scale (Multi Region) – lessons learned and best-practice patterns
