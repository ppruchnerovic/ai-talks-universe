---
id: 2-3Q3-24fF4
title: "Anatomy of an Outage: When Bursty ML Workloads Break the... Cellan Hall, Jenny Vega & Karol Szuster"
slug: anatomy-of-an-outage-when-bursty-ml-workloads-break-the
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T20:07:22Z
video_id: 2-3Q3-24fF4
url: https://www.youtube.com/watch?v=2-3Q3-24fF4
youtube_url: https://www.youtube.com/watch?v=2-3Q3-24fF4
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Anatomy of an Outage: When Bursty ML Workloads Break the... Cellan Hall, Jenny Vega & Karol Szuster

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=2-3Q3-24fF4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Anatomy of an Outage: When Bursty ML Workloads Break the Kubernetes Scheduler - Cellan Hall, Isomorphic Labs, Jenny Vega, Isomorphic Labs & Karol Szuster, Google

At Isomorphic Labs, we run tens of thousands of concurrent ML workloads per cluster for drug discovery. Using Kueue for scheduling, we found that mixing bursty single-pod inference alongside heavy multi-node distributed training pushed our control plane over the edge.

This talk breaks down a production outage where pending workloads triggered Kube-API webhook timeouts, causing a cascading control plane failure. We detail how we stabilised the cluster: mitigating head-of-line blocking by decoupling queues and tuning Kueue's Preemption Fair Sharing. We also explain the "cardinality problem" of integrating KEDA with Kueue, and how to build scheduler signal limiters to protect the API server from hyper-scale event storms.

Attendees will learn actionable architectural guardrails to navigate volatile scaling, manage extreme concurrency, and safely colocate massive batch inference with distributed training.
