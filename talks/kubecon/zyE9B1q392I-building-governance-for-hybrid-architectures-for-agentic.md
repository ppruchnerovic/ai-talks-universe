---
id: zyE9B1q392I
title: "Building Governance for Hybrid Architectures for Agentic Systems - Valentina Rodriguez Sosa, Red Hat"
slug: building-governance-for-hybrid-architectures-for-agentic
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Valentina Rodriguez Sosa"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T01:43:31Z
video_id: zyE9B1q392I
url: https://www.youtube.com/watch?v=zyE9B1q392I
youtube_url: https://www.youtube.com/watch?v=zyE9B1q392I
tags: []
topics: ["Agents & orchestration", "Governance, ethics & regulation", "Security, safety & red teaming"]
transcript: false
---

# Building Governance for Hybrid Architectures for Agentic Systems - Valentina Rodriguez Sosa, Red Hat

**Valentina Rodriguez Sosa**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=zyE9B1q392I) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Building Governance for Hybrid Architectures for Agentic Systems - Valentina Rodriguez Sosa, Red Hat

Autonomous AI agents are shifting to dynamic orchestrators that switch between local open-source models and external closed LLMs. When an agent autonomously escalates complex requests to public APIs or falls back to a local model, managing data sovereignty, routing rules, and governance becomes a critical platform engineering hurdle.

This presentation offers an end-to-end traffic governance framework for hybrid agentic loops using CNCF infrastructure. We showcase a declarative architecture using Kuadrant to build a secure AI routing tier. By coupling SPIFFE/SPIRE workload identities with Kuadrant's authorization layer, we ensure external API keys are never exposed and only validated agents can invoke specific model endpoints managed by Kubeflow's KServe. Finally, we demonstrate how guardrails play an important role in governance, ensuring payload verification across both local and cloud-hosted model targets.
