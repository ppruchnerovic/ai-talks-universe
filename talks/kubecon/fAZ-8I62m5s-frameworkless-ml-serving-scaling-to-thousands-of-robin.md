---
id: fAZ-8I62m5s
title: "Frameworkless ML Serving: Scaling to Thousands of... Robin Deaconu & Neb Jovanovic, Isomorphic Labs"
slug: frameworkless-ml-serving-scaling-to-thousands-of-robin
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 32
published_at: 2026-11-20T19:59:47Z
video_id: fAZ-8I62m5s
url: https://www.youtube.com/watch?v=fAZ-8I62m5s
youtube_url: https://www.youtube.com/watch?v=fAZ-8I62m5s
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Frameworkless ML Serving: Scaling to Thousands of... Robin Deaconu & Neb Jovanovic, Isomorphic Labs

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `32 min`

[Watch the recording](https://www.youtube.com/watch?v=fAZ-8I62m5s) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Frameworkless ML Serving: Scaling to Thousands of Models with KEDA, Pub/Sub, and Native K8s - Robin Deaconu & Neb Jovanovic, Isomorphic Labs

To power our company's mission to "solve all disease”, we built a massively scalable ML inference platform on Kubernetes by rejecting heavy industry-standard frameworks in favor of a minimalist worker-and-queue architecture. Reframing ML serving as a classic distributed computation problem rather than a unique paradigm allowed us to eliminate complex secondary ML schedulers and feature bloat. Instead, we composed native, scalable components anchored on the simplest primitives: a stateless worker pod and an asynchronous queue.

This talk breaks down the mechanics of our "frameworkless" infrastructure. We will detail exactly how we deploy thousands of unique models as stateless pods, leveraging GCP Pub/Sub for asynchronous message routing, KEDA for true scale-to-zero autoscaling, and native K8s pod priority and preemption to guarantee real-time interactive research traffic over massive background batch workloads. Learn the concrete design principles behind building less to scale more.
