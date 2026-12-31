---
id: Kr4a55tnXxQ
title: "What We Learned Securing AI Agents at Scale on Multi-Tenant Kubernetes Clusters - Pengfei Ni"
slug: what-we-learned-securing-ai-agents-at-scale-on-multi-tenant
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Pengfei Ni"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-09-24T20:34:59Z
video_id: Kr4a55tnXxQ
url: https://www.youtube.com/watch?v=Kr4a55tnXxQ
youtube_url: https://www.youtube.com/watch?v=Kr4a55tnXxQ
tags: []
topics: ["Agents & orchestration", "Governance, ethics & regulation", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# What We Learned Securing AI Agents at Scale on Multi-Tenant Kubernetes Clusters - Pengfei Ni

**Pengfei Ni**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=Kr4a55tnXxQ) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Giving every engineer a personal AI agent sounds great until you put hundreds of them on a shared Kubernetes cluster. Each agent executes arbitrary code, calls external tools via MCP, holds cloud credentials, and makes network decisions on its own. Standard Kubernetes multi-tenancy (namespace boundaries, RBAC, NetworkPolicy) was designed for cooperative workloads, not for autonomous agents that can act in unpredictable ways.

We built a multi-tenant agent platform serving hundreds of engineers for daily development and oncall incident response. This talk covers the defense-in-depth architecture we arrived at: Kata Containers giving each agent a VM with its own kernel, Agent ID assigning each agent instance a unique cloud identity via OIDC federation so it can only access data scoped to its owner, NetworkPolicy blocking IMDS and lateral movement, ValidatingAdmissionPolicy preventing exec breakouts, and governance guardrails that enforce blast-radius limits with full audit logging.
