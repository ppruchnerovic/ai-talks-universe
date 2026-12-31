---
id: _njXLk28JT0
title: "Quota Isn't Enough: Topology Aware Scheduling on Modern... Amy Chen, CoreWeave & JJ Jordan, Cohere"
slug: quota-isn-t-enough-topology-aware-scheduling-on-modern-amy
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 35
published_at: 2026-11-20T20:05:53Z
video_id: _njXLk28JT0
url: https://www.youtube.com/watch?v=_njXLk28JT0
youtube_url: https://www.youtube.com/watch?v=_njXLk28JT0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Quota Isn't Enough: Topology Aware Scheduling on Modern... Amy Chen, CoreWeave & JJ Jordan, Cohere

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `35 min`

[Watch the recording](https://www.youtube.com/watch?v=_njXLk28JT0) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Quota Isn't Enough: Topology Aware Scheduling on Modern GPU Clusters - Amy Chen, CoreWeave & JJ Jordan, Cohere

GB200s and GB300s are here!  Fragmentation is widening the gap between “I have GPU quota” and “my job is actually running.” NVLink domains, rack boundaries, and the physical layout of the data center now shape whether a large training job can start, where it lands, and how efficiently it runs. On modern GPU clusters, quota is no longer enough. Topology has become a scheduling requirement. Kueue’s Topology Aware Scheduling (TAS) brings that reality into Kubernetes.

We will cover three things. First, how TAS works and the configuration choices that matter, including preferred versus required topologies and PodSet slices. Second, how topology-aware placement affects workload performance. Third, the production lessons that do not show up in the happy path: sticky scheduling, quota debugging, fragmentation, and node hot swaps.

Attendees will leave understanding how topology-aware scheduling helps AI teams turn expensive GPU capacity into actual training progress.
