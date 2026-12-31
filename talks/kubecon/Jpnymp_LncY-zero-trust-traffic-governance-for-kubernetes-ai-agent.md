---
id: Jpnymp_LncY
title: "Zero-Trust Traffic Governance for Kubernetes AI Agent Sandboxes - Bingshen Wang & Bo Kang Li"
slug: zero-trust-traffic-governance-for-kubernetes-ai-agent
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Bingshen Wang", "Bo Kang Li"]
channel: "PyTorch Foundation"
duration_min: 30
published_at: 2026-09-24T20:35:39Z
video_id: Jpnymp_LncY
url: https://www.youtube.com/watch?v=Jpnymp_LncY
youtube_url: https://www.youtube.com/watch?v=Jpnymp_LncY
tags: []
topics: ["Agents & orchestration", "Governance, ethics & regulation", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Zero-Trust Traffic Governance for Kubernetes AI Agent Sandboxes - Bingshen Wang & Bo Kang Li

**Bingshen Wang, Bo Kang Li**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=Jpnymp_LncY) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

When AI agents run in Kubernetes, network access can no longer be treated as a static allowlist problem. An agent may execute generated code, choose tools at runtime, call external model or API endpoints, and carry credentials that should not be exposed to the sandbox itself. In our sandbox platform, we treated this as a zero-trust traffic governance problem: every outbound request needs a clear destination, identity, credential boundary, and audit trail.

This talk shares how we built that control path for AI agent sandboxes. We will cover how sandbox traffic is restricted by domain, service, and network target; how platform-wide guardrails and tenant-level allowlists are combined; and how DNS changes, first-packet timing, and short-lived sandboxes affect the design. We will also show how the same path handles identity injection, token replacement, LLM request audit, and forced forwarding through an internal model gateway, without putting a heavy sidecar next to every sandbox.
