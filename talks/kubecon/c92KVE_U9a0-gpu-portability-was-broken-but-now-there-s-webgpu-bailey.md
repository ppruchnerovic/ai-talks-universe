---
id: c92KVE_U9a0
title: "GPU Portability Was Broken but Now There's WebGPU - Bailey Hayes & Mendy Berger, Cosmonic"
slug: gpu-portability-was-broken-but-now-there-s-webgpu-bailey
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: ["Bailey Hayes", "Mendy Berger"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 24
published_at: 2026-11-20T01:39:33Z
video_id: c92KVE_U9a0
url: https://www.youtube.com/watch?v=c92KVE_U9a0
youtube_url: https://www.youtube.com/watch?v=c92KVE_U9a0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# GPU Portability Was Broken but Now There's WebGPU - Bailey Hayes & Mendy Berger, Cosmonic

**Bailey Hayes, Mendy Berger**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=c92KVE_U9a0) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

GPU Portability Was Broken but Now There's WebGPU - Bailey Hayes & Mendy Berger, Cosmonic

As ML inference, image processing, and scientific compute move into production Kubernetes environments, teams are forced to choose between vendor-specific runtimes, driver lock-in, and brittle operator configurations that break across cloud providers. The promise of portable, schedulable GPU compute remains largely theoretical.

By translating the WebGPU standard to run server-side as a language-agnostic, vendor-neutral interface called wasi:webgpu, GPU access becomes something a Wasm component can simply declare as a capability, and wasmCloud makes it schedulable.

In this session, we'll demonstrate ONNX models running inference through wasi:webgpu, using the GPU without any framework-specific operator requirements or driver assumptions. The component doesn't know whether it's running on an NVIDIA A100 in a data center or a consumer GPU in an edge cluster. Then we’ll go beyond AI, demonstrating GPU-accelerated image processing and scientific compute as ordinary distributed workloads.
