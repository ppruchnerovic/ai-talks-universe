---
id: n_Zgd7lAeqU
title: "From Packets to Paychecks: eBPF-Based Network Cost... Aanchal Khandelwal & Brian Ugie, Adobe"
slug: from-packets-to-paychecks-ebpf-based-network-cost-aanchal
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T19:59:08Z
video_id: n_Zgd7lAeqU
url: https://www.youtube.com/watch?v=n_Zgd7lAeqU
youtube_url: https://www.youtube.com/watch?v=n_Zgd7lAeqU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# From Packets to Paychecks: eBPF-Based Network Cost... Aanchal Khandelwal & Brian Ugie, Adobe

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=n_Zgd7lAeqU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From Packets to Paychecks: eBPF-Based Network Cost Attribution at Scale - Aanchal Khandelwal & Brian Ugie, Adobe

Cloud provider bills show egress costs as a single line item-they don't say which tenant caused them. At Adobe, we answer that across 400K pods in 31K namespaces spanning 85+ multi-tenant Kubernetes clusters using Retina eBPF agents to capture pod-level flows at the kernel. Prometheus enriches them with node topology, and a CIDR-based classifier maps each destination IP to a cost category (Local, Internet, Peering, Transit Gateway, VPC Endpoint) with cross-AZ and cross-region modifiers that align to cloud provider billing.
The hard part is scaling Prometheus to handle high cardinality from per-flow metrics. We'll walk through our sharded deployment implementation-shard counts, memory limits, and query timeouts along the way.
This is not a victory lap. The pipeline runs in production but scaling remains open. We'll share our progress and invite community input.
Attendees leave with a replicable architecture, real cardinality data, and an honest view of what works and what doesn't.
