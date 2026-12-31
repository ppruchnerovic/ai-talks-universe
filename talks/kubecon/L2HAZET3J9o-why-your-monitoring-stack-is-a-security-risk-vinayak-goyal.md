---
id: L2HAZET3J9o
title: "Why Your Monitoring Stack is a Security Risk - Vinayak Goyal, Anthropic & Graham Helton, Snowflake"
slug: why-your-monitoring-stack-is-a-security-risk-vinayak-goyal
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Vinayak Goyal"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 24
published_at: 2026-11-20T20:04:24Z
video_id: L2HAZET3J9o
url: https://www.youtube.com/watch?v=L2HAZET3J9o
youtube_url: https://www.youtube.com/watch?v=L2HAZET3J9o
tags: []
topics: ["Data engineering & MLOps", "Security, safety & red teaming"]
transcript: false
---

# Why Your Monitoring Stack is a Security Risk - Vinayak Goyal, Anthropic & Graham Helton, Snowflake

**Vinayak Goyal**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=L2HAZET3J9o) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Why Your Monitoring Stack is a Security Risk  - Vinayak Goyal, Anthropic & Graham Helton, Snowflake

For years, the Kubernetes community has lived with a "necessary evil": granting monitoring agents and health checkers the nodes/proxy permission. While intended for simple metrics scraping, this permission is effectively a node-level superuser capability. Recent security research in early 2026 demonstrated that even a simple GET request on this subresource could be exploited via WebSockets to achieve unlogged Remote Code Execution (RCE) in any pod.

The wait for a fix is over. With the graduation of Fine-Grained Kubelet API Authorization to General Availability in v1.36, Kubernetes finally provides a robust, least-privilege alternative.
