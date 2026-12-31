---
id: vnYfzOENEDQ
title: "No Network? No Problem: How We Designed for Kubernetes Nodes... Shachar Tal, Palo Alto Networks"
slug: no-network-no-problem-how-we-designed-for-kubernetes-nodes
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:13:24Z
video_id: vnYfzOENEDQ
url: https://www.youtube.com/watch?v=vnYfzOENEDQ
youtube_url: https://www.youtube.com/watch?v=vnYfzOENEDQ
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# No Network? No Problem: How We Designed for Kubernetes Nodes... Shachar Tal, Palo Alto Networks

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=vnYfzOENEDQ) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

No Network? No Problem: How We Designed for Kubernetes Nodes Running in Air-Gapped VPCs - Shachar Tal, Palo Alto Networks

Konnectivity (apiserver-network-proxy) requires a gRPC connection from agent to server. To protect sensitive workloads from data exfiltration, the speaker's org runs Kubernetes nodes in cloud VPCs with zero egress - no NAT Gateway, no route to the API server - making Konnectivity unusable.

This talk presents a fork that replaces the gRPC link with cloud object storage, accessed via private endpoints, as a rendezvous medium. The speaker walks through cluster network design and bucket transport architecture; how kubectl exec and kubectl logs sessions are multiplexed as sequenced bucket objects; and how proxy-server and proxy-agent coordinate ordered, reliable delivery without a persistent connection.

Object storage introduces hard tradeoffs in latency, cost, and cluster networking. The talk covers design choices made to reduce cloud costs at scale and achieve sub-second interactive latency over a store-and-forward medium. Includes a demo with zero-egress worker VMs.
