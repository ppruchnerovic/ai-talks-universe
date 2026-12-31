---
id: 3UKWm4F53yM
title: "Intelligent AI/ML Workload Placement At Scale: Unifying Kueue and Kyverno - Saurabh Garg"
slug: intelligent-ai-ml-workload-placement-at-scale-unifying
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Saurabh Garg"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 19
published_at: 2026-12-16T18:55:56Z
video_id: 3UKWm4F53yM
url: https://www.youtube.com/watch?v=3UKWm4F53yM
youtube_url: https://www.youtube.com/watch?v=3UKWm4F53yM
tags: []
topics: []
transcript: false
---

# Intelligent AI/ML Workload Placement At Scale: Unifying Kueue and Kyverno - Saurabh Garg

**Saurabh Garg**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=3UKWm4F53yM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Intelligent AI/ML Workload Placement At Scale: Unifying Kueue and Kyverno - Saurabh Garg

Kyverno decides what gets admitted. It has no say over what an agent does once its pod is Running. This demo starts there: an agent pod, image verified, told to clean up a namespace. It reaches for its mounted service account token and the kernel says no. It calls the API server anyway, with a phantom token nono-proxy swaps for the real one, so the agent never holds the credential. It tries a delete, hits an endpoint policy, and waits on a webhook for the answer. Every step lands in a tamper-evident audit ledger the agent cannot reach. Nothing replaced. Admission control keeps the front door. nono, Apache-2.0 and written in Rust, takes the calls that come after.
