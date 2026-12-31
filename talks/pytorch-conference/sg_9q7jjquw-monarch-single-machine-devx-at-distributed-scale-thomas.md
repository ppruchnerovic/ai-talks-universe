---
id: sg_9q7jjquw
title: "Monarch - Single-Machine DevX at Distributed Scale - Thomas Wang & Zach DeVito"
slug: monarch-single-machine-devx-at-distributed-scale-thomas
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-11-12T15:41:28Z
video_id: sg_9q7jjquw
url: https://www.youtube.com/watch?v=sg_9q7jjquw
youtube_url: https://www.youtube.com/watch?v=sg_9q7jjquw
tags: []
topics: []
transcript: false
---

# Monarch - Single-Machine DevX at Distributed Scale - Thomas Wang & Zach DeVito

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=sg_9q7jjquw) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Monarch - Single-Machine DevX at Distributed Scale - Thomas Wang & Zach DeVito

A developer’s computer is part of their identity; as unique as a fingerprint. People have their favorite tools, libraries, and agents set up for their own productivity (and happiness!). New projects that run locally are productive to work in. Unfortunately, as projects scale, we trade this development experience for more compute, using clusters with worse ergonomics.

Monarch is a library for programming an entire cluster as if it were a single machine. Imperative APIs launch processes across the cluster that communicate with fast actor-based IPC and transfer data using RDMA. This fabric lets us provide services that make it feel like all processes across the cluster are on your local machine. For instance, we use Monarch to build filesystem mounts so the local filesystem is broadcast to the entire cluster, and remote logs appear locally.

Iterating with Monarch takes seconds rather than minutes. Debugging is easier: the distributed process exits like a local process and its outputs are visible locally. This speeds up the development loop for humans and agents.

This talk will demo the experience and show how to use Monarch primitives to build large scale post training frameworks.
