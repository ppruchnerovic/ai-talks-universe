---
id: KFzr48bM7fg
title: "Orchestrating, Discovering, and Autoscaling Distributed Multi-agent AI Systems... - Derek Wang"
slug: orchestrating-discovering-and-autoscaling-distributed-multi
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Derek Wang"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T01:43:28Z
video_id: KFzr48bM7fg
url: https://www.youtube.com/watch?v=KFzr48bM7fg
youtube_url: https://www.youtube.com/watch?v=KFzr48bM7fg
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Orchestrating, Discovering, and Autoscaling Distributed Multi-agent AI Systems... - Derek Wang

**Derek Wang**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=KFzr48bM7fg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Orchestrating, Discovering, and Autoscaling Distributed Multi-agent AI Systems Natively in K8s - Derek Wang, Intuit

As we move from single-agent applications to distributed multi-agent systems, new challenges emerge. How do you model coordination patterns such as supervisor, handoff, and sequential workflows? How do agents dynamically discover each other and stay in sync as peers join, leave, or change their capabilities? And how do you autoscale I/O-bound agent workloads when CPU utilization is a poor signal?

This talk presents K8s-native patterns for running prod-grade multi-agent systems built on the A2A protocol. We will explore how CRDs and operators can model agent coordination across different frameworks (e.g. LangGraph or ADK), how agents can automatically discover peers and adapt to capability changes, and why traffic-aware autoscaling is more effective than traditional CPU-based HPA for agentic workloads.

Attendees will leave with practical design patterns, architectural tradeoffs, and production lessons for building reliable, scalable, framework-agnostic multi-agent systems on K8s.
