---
id: 8oVizCQHVhM
title: "Volcano: A Unified Scheduling Platform for Cloud Native AI - Chen Zicong, Huawei & DongYang Wang"
slug: volcano-a-unified-scheduling-platform-for-cloud-native-ai
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Chen Zicong"]
channel: "PyTorch Foundation"
duration_min: 30
published_at: 2026-09-24T20:34:17Z
video_id: 8oVizCQHVhM
url: https://www.youtube.com/watch?v=8oVizCQHVhM
youtube_url: https://www.youtube.com/watch?v=8oVizCQHVhM
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Volcano: A Unified Scheduling Platform for Cloud Native AI - Chen Zicong, Huawei & DongYang Wang

**Chen Zicong**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=8oVizCQHVhM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Volcano: A Unified Scheduling Platform for Cloud Native AI - Chen Zicong, Volcano Maintainer, Software Engineer at Huawei Cloud, Huawei & DongYang Wang, Cloud Native AI Infrastructure Engineer, SenseTime

AI infrastructure is moving beyond a single workload model. Training, inference, and agent workloads often run in separate systems today, making resource sharing, queue management, topology placement, and accelerator abstraction harder to operate.

Volcano is evolving as a unified scheduling platform for the AI lifecycle. Volcano-Global extends training jobs across clusters. Kthena is becoming a production-ready LLM serving layer, with rolling updates, router observability, prefix-cache routing, vLLM/SGLang support, and upcoming autoscaling, session affinity, and token-cost-aware balancing. AgentCube brings agent runtimes and code interpreters into Kubernetes with microVM session routing, warm pools, PicoD execution, and SDKs.

At the infrastructure layer, Volcano is improving gang preemption, sharding, namespace queues, throughput, GPU sharing, and HyperNode topology. This session shares the maintainer roadmap and how these pieces converge into one cloud native AI scheduling stack.
