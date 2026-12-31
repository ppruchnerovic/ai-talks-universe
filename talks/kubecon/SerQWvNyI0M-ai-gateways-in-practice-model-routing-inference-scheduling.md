---
id: SerQWvNyI0M
title: "AI Gateways in Practice: Model Routing, Inference Scheduling, and MCP... Yuke Ning, Alibaba Cloud"
slug: ai-gateways-in-practice-model-routing-inference-scheduling
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:03:12Z
video_id: SerQWvNyI0M
url: https://www.youtube.com/watch?v=SerQWvNyI0M
youtube_url: https://www.youtube.com/watch?v=SerQWvNyI0M
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# AI Gateways in Practice: Model Routing, Inference Scheduling, and MCP... Yuke Ning, Alibaba Cloud

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=SerQWvNyI0M) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

AI Gateways in Practice: Model Routing, Inference Scheduling, and MCP on Kubernetes - Yuke Ning, Alibaba Cloud

Building AI applications on Kubernetes involves more than calling a model API. Teams need to route requests across model providers, distribute traffic among self-hosted inference instances, and connect applications to tools through MCP. Managing these paths together raises practical questions around routing, reliability, scheduling, and protocol compatibility.

This session explores these challenges through a Kubernetes gateway implementation. We start with model routing across providers, including fallback when a provider becomes unavailable. We then look at self-hosted models and how Gateway API and its Inference Extension can connect application traffic to inference pools.

For inference scheduling, we compare an embedded endpoint picker with an external Endpoint Picker (EPP), such as the one used by llm-d. We discuss the trade-offs between these approaches, their deployment and scheduling implications, and how they behave when inference instances become unavailable. Gateway API and Inference Extension conformance results provide context for which behaviors align with upstream specifications.

Finally, we examine how a gateway can connect applications to tools through MCP, including exposing existing REST APIs as MCP tools, proxying MCP servers, and bridging clients and servers that use different transport approaches. Attendees will leave with practical configuration examples and a clearer understanding of the design choices involved in managing model access, inference traffic, and MCP tools through a shared gateway.
[1:25 PM]
