---
id: SbTaigKkgAM
title: "Architecting Secure Agentic Workflows on Kubernetes: A Financial Sector... - V. Caldeira & M. Foster"
slug: architecting-secure-agentic-workflows-on-kubernetes-a
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["V. Caldeira", "M. Foster"]
channel: "PyTorch Foundation"
duration_min: 40
published_at: 2026-09-24T20:35:43Z
video_id: SbTaigKkgAM
url: https://www.youtube.com/watch?v=SbTaigKkgAM
youtube_url: https://www.youtube.com/watch?v=SbTaigKkgAM
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Science, healthcare & applied ML", "Security, safety & red teaming"]
transcript: false
---

# Architecting Secure Agentic Workflows on Kubernetes: A Financial Sector... - V. Caldeira & M. Foster

**V. Caldeira, M. Foster**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `40 min`

[Watch the recording](https://www.youtube.com/watch?v=SbTaigKkgAM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

As organizations move beyond basic LLM integrations toward autonomous agentic workflows, the infrastructure required to support these systems grows increasingly complex. Running multi-agent architectures in production introduces unique challenges around tool discovery, secure access, and traffic routing.

This session explores how to leverage Kubernetes and cloud-native abstractions to develop, test, and deploy AI agents at scale. Using a reference architecture leveraging the Kagenti project, we will demonstrate how to construct a secure, scalable agentic environment. The talk covers unifying tool access via an MCP Gateway, enforcing zero-trust workload identity with SPIFFE/SPIRE, and standardizing inter-agent communication.

To illustrate these concepts, we will walk through a real-world financial use case: an autonomous agent that securely accesses market data and executes simulated transactions using financial tools over MCP, demonstrating end-to-end cloud-native deployment.
