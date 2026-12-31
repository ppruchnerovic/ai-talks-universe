---
id: 9EQCSHWCN6Y
title: "Beyond the Cluster Boundary: Sharing GPUs at Scale - Tim Killian, Snapchat"
slug: beyond-the-cluster-boundary-sharing-gpus-at-scale-tim
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Tim Killian"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T20:11:59Z
video_id: 9EQCSHWCN6Y
url: https://www.youtube.com/watch?v=9EQCSHWCN6Y
youtube_url: https://www.youtube.com/watch?v=9EQCSHWCN6Y
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond the Cluster Boundary: Sharing GPUs at Scale - Tim Killian, Snapchat

**Tim Killian**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=9EQCSHWCN6Y) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Beyond the Cluster Boundary: Sharing GPUs at Scale - Tim Killian, Snapchat

Once a GPU fleet outgrows a single Kubernetes cluster, optimizing its utilization becomes genuinely hard. At Snapchat, scarce GPUs serve a diverse mix of workloads: autoscaled latency-critical inference alongside batch training, Spark, and Ray across many clusters. Kubernetes' GPU ecosystem shines inside a cluster but stops at its edge: capacity sits idle in one cluster while work queues in another, or a low-priority job holds a GPU a critical service can't preempt on a separate cluster.

Leveraging Virtual Kubelet, we built a virtualization layer that allows us to schedule workloads wherever capacity actually exists. Alongside our extension of Kueue that enforces priority across cluster boundaries, we built a platform that optimizes scarce compute across any number of Kubernetes clusters, regions, and even clouds.

The result was nearly 2x average GPU utilization and $XX million saved annually, while availability and latency for critical workloads improved.
