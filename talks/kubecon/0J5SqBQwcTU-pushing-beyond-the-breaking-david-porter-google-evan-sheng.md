---
id: 0J5SqBQwcTU
title: "Pushing Beyond the Breaking... David Porter, Google, Evan Sheng, Anthropic & Ning Liao, Google"
slug: pushing-beyond-the-breaking-david-porter-google-evan-sheng
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:07:22Z
video_id: 0J5SqBQwcTU
url: https://www.youtube.com/watch?v=0J5SqBQwcTU
youtube_url: https://www.youtube.com/watch?v=0J5SqBQwcTU
tags: []
topics: ["Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Pushing Beyond the Breaking... David Porter, Google, Evan Sheng, Anthropic & Ning Liao, Google

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=0J5SqBQwcTU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Pushing Beyond the Breaking Point: Linked Runners and TEEs for Frontier AI - David Porter, Google, Evan Sheng, Anthropic & Ning Liao, Google

Training and serving frontier AI models pushes Kubernetes past its breaking point. At massive node scale, the sheer explosion of objects, Leases, Pods and Nodes can melt the API server, bottlenecks etcd, and hangs core controllers. Add the requirement of protecting multi-billion-dollar model weights from insider threats using strict enclaves, and traditional privileged K8s Nodes quickly become a liability.

In this session, Google and Anthropic engineers reveal how we bypassed these limits by fundamentally rethinking K8s architecture. We will share a production tested approach that completely separates the control plane from the execution data plane, providing scalability and security.

We abstract compute into "linked runners" and extend the CRI protocol, eliminating Kubelet overhead and bypassing traditional Node objects entirely. Join us to learn how to achieve dynamic multi-host topology scheduling and build a scalable, zero-trust environment for your most critical AI workloads.
