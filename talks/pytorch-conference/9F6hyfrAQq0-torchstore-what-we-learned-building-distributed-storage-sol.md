---
id: 9F6hyfrAQq0
title: "TorchStore: What We Learned Building Distributed Storage Sol... Lucas P, Danielle P, Allen W, Amir A"
slug: torchstore-what-we-learned-building-distributed-storage-sol
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-04-20T20:21:41Z
video_id: 9F6hyfrAQq0
url: https://www.youtube.com/watch?v=9F6hyfrAQq0
youtube_url: https://www.youtube.com/watch?v=9F6hyfrAQq0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# TorchStore: What We Learned Building Distributed Storage Sol... Lucas P, Danielle P, Allen W, Amir A

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=9F6hyfrAQq0) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

TorchStore: What We Learned Building Distributed Storage Solutions for AysncRL - Lucas Pasqualin, Danielle Pintz, Allen Wang, Amir Afzail, Meta

Asynchronous Reinforcement Learning (AsyncRL) workloads have unique data sharing requirements: actors must efficiently exchange large tensors across processes and nodes, often with different sharding configurations—not just at checkpoint time, but continuously during training for live weight synchronization. This talk presents Torchstore, an open-source distributed tensor storage system built on Monarch actors that tackles these challenges. We'll share the key lessons learned—from designing pluggable transport backends (RDMA, shared memory, RPC) to implementing transparent live DTensor resharding that lets producers and consumers use entirely different parallelism strategies. We'll also discuss the friction we encountered integrating with inference engines like vLLM, where differing model definitions and integrations present new bottlenecks. Whether you're building actor-based training systems or thinking about disaggregated training-inference architectures, you'll leave with practical insights on distributed tensor storage design.
