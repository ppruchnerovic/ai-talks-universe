---
id: jWllGaGR69U
title: "One Size Fits None: Lightweight Workload-Specialized Confidential Containers - Kailun Qin"
slug: one-size-fits-none-lightweight-workload-specialized
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Kailun Qin"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-09-24T20:34:19Z
video_id: jWllGaGR69U
url: https://www.youtube.com/watch?v=jWllGaGR69U
youtube_url: https://www.youtube.com/watch?v=jWllGaGR69U
tags: []
topics: ["Security, safety & red teaming"]
transcript: false
---

# One Size Fits None: Lightweight Workload-Specialized Confidential Containers - Kailun Qin

**Kailun Qin**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=jWllGaGR69U) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Confidential Containers (CoCo) brought seamless data-in-use protection to K8s via a Pod-as-a-CVM model with in-guest image pulling and attestation. However, this "compatibility-first" approach comes at the cost of increased complexity, bloated guests, and slow boot times - undermining previous efforts to make virtualized containers lightweight and secure enough to be useful for workloads like serverless and agent sandboxes.

Starting with benchmarks, we analyze the hidden costs and security implications of CoCo. We propose that, for single-purpose workloads, specialization is an essential next step toward the infrastructure "pick-three": speed, scale, and strong security. We dive into how tailored stacks - lightweight VMMs and guest OSes (via unikernels or customized Linux) - fit Confidential Computing context to restore VM-grade isolation with minimal overhead and attack surface. Finally, we highlight the challenges of managing and monitoring these specialized runtimes in production.
