---
id: A8VYfi4NdFQ
title: "From Pending Pod to Ready Node: Declarative Worker... Matt Boersma & Mark Rossetti, Microsoft"
slug: from-pending-pod-to-ready-node-declarative-worker-matt
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 22
published_at: 2026-11-20T20:10:25Z
video_id: A8VYfi4NdFQ
url: https://www.youtube.com/watch?v=A8VYfi4NdFQ
youtube_url: https://www.youtube.com/watch?v=A8VYfi4NdFQ
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# From Pending Pod to Ready Node: Declarative Worker... Matt Boersma & Mark Rossetti, Microsoft

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=A8VYfi4NdFQ) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From Pending Pod to Ready Node: Declarative Worker Images for Kubernetes Scale-Out - Matt Boersma & Mark Rossetti, Microsoft

Most clusters boot from a generic OS image, then spend precious scale-out time fetching drivers, pulling large containers, tuning kernels, and installing dependencies. For GPU and other specialized pools, that work repeats on every node replacement and rolling update.

This talk presents a proposed CRD-style workflow for treating worker node images as Kubernetes provisioning artifacts: declared from workload intent, validated before rollout, versioned, and handed off to node lifecycle systems. Drawing on Kubernetes image-builder, Cluster API, Cluster Autoscaler, and related projects, we show how image automation can move risky setup work out of node bootstrap.

The demo compares one pending GPU workload on two paths: a standard cloud-provider supplied image and a custom prevalidated worker image. We break down timings from pending pod to first Ready GPU capacity across provisioning, boot, kubelet registration, device plugin readiness, and first workload readiness.
