---
id: mnijEheLBqU
title: "When Training Dies at 3 AM: Correlating Kubernetes Events... Wenjia Zhang & Yuchen Zhou, Google"
slug: when-training-dies-at-3-am-correlating-kubernetes-events
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T19:59:05Z
video_id: mnijEheLBqU
url: https://www.youtube.com/watch?v=mnijEheLBqU
youtube_url: https://www.youtube.com/watch?v=mnijEheLBqU
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# When Training Dies at 3 AM: Correlating Kubernetes Events... Wenjia Zhang & Yuchen Zhou, Google

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=mnijEheLBqU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

When Training Dies at 3 AM: Correlating Kubernetes Events with AI-Framework Failures - Wenjia Zhang & Yuchen Zhou, Google

A distributed training run dies six hours in. Somewhere, the signals exist: maybe a node logged a GPU error,maybe a pod was evicted,maybe a worker restarted. With kubectl you can pull the events for any object you already suspect. But it wont tell you if those scattered signals are the same incident or that they’re why training-job-z, 3 abstraction layers up, ended abruptly. Across 100s of pods and a 1-hour event TTL, that join is manual toil. This talk distills what it takes to correlate K8s events with AI-framework failures, drawn from building such a pipeline upstream in Ray. Its framework-agnostic by design, the lessons apply to Kubeflow’s training operator, JobSet, Volcano or your own controller. We’ll cover why stable pod identity is the make-or-break join key, why K8s events are lossy by design and must never be your system of record and a source agnostic provider pattern that normalizes heterogenous signals into 1 schema you can route to a dashboard, alert or an OTel pipeline
