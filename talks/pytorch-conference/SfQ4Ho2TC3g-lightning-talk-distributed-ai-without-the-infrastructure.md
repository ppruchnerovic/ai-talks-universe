---
id: SfQ4Ho2TC3g
title: "Lightning Talk: Distributed AI Without the Infrastructure Tax - Yahav Biran & Maen Suleiman"
slug: lightning-talk-distributed-ai-without-the-infrastructure
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Yahav Biran", "Maen Suleiman"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-04-20T20:21:03Z
video_id: SfQ4Ho2TC3g
url: https://www.youtube.com/watch?v=SfQ4Ho2TC3g
youtube_url: https://www.youtube.com/watch?v=SfQ4Ho2TC3g
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Lightning Talk: Distributed AI Without the Infrastructure Tax - Yahav Biran & Maen Suleiman

**Yahav Biran, Maen Suleiman**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=SfQ4Ho2TC3g) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightning Talk: Distributed AI Without the Infrastructure Tax - Yahav Biran, Annapurna Labs & Maen Suleiman, Amazon

Running distributed AI workloads in production requires solving three problems: package compatibility, hardware abstraction, and network configuration. AWS Neuron Deep Learning Containers (DLCs) address all three by providing open-source, production-ready images for Trainium and Inferentia.

This lightning talk shows how DLCs eliminate common failure modes. We'll cover three layers: First, how DLCs solve dependency hell by versioning PyTorch, Neuron SDK, XLA backend, and PyTorch PrivateUse1 dispatcher together as a tested contract. Second, how Dynamic Resource Allocation (DRA) in Kubernetes abstracts hardware complexity—enabling Neuron core slicing, multi-tenant workloads, and topology-aware scheduling without manual device mapping. Third, how pre-configured EFA drivers settings ensure zero-copy data movement, avoiding silent performance degradation that can cost 10x throughput.

We'll demonstrate scaling from laptop to 32-node cluster using the same container image and simple Kubernetes manifests.
Attendees will learn how to eliminate weeks of setup time, achieve 65-80% cluster utilization, and deploy workloads confidently. We'll share the GitHub repository and extension patterns.
