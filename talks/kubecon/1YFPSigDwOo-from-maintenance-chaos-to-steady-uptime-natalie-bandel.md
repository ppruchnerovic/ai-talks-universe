---
id: 1YFPSigDwOo
title: "From Maintenance Chaos to Steady Uptime:... Natalie Bandel & Soumya Balakrishnan, NVIDIA"
slug: from-maintenance-chaos-to-steady-uptime-natalie-bandel
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 24
published_at: 2026-11-20T19:59:06Z
video_id: 1YFPSigDwOo
url: https://www.youtube.com/watch?v=1YFPSigDwOo
youtube_url: https://www.youtube.com/watch?v=1YFPSigDwOo
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# From Maintenance Chaos to Steady Uptime:... Natalie Bandel & Soumya Balakrishnan, NVIDIA

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=1YFPSigDwOo) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From Maintenance Chaos to Steady Uptime: GitOps-Driven Scheduling across GPU Fleets - Natalie Bandel & Soumya Balakrishnan, NVIDIA

At NVIDIA, we run hundreds of GPU clusters, and ever so often, they need maintenance: node drains, driver upgrades, firmware flashes, or Kubernetes upgrades. At fleet scale, the hard part is coordinating and keeping track of multiple upgrades in parallel without disrupting workloads or wasting GPU capacity.

We’ll present a GitOps-based system we’ve built at NVIDIA to automate and coordinate this. Each cluster’s desired state for every piece of software lives in Git. Each cluster reports drift, and a central scheduler decides what to upgrade and when — factoring in workload sensitivity, GPU usage, and business-critical windows.

You’ll leave knowing how to prioritize competing maintenance work, how to fold GPU usage and tenant sensitivity into scheduling decisions, and how this work connects to in-flight upstream efforts.
