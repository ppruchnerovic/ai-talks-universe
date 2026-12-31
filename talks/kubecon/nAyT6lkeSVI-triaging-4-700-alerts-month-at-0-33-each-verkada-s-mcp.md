---
id: nAyT6lkeSVI
title: "Triaging 4,700 Alerts/Month at $0.33 Each: Verkada's MCP Agent on Nine Pro... Rohan Sood & Adrian Ng"
slug: triaging-4-700-alerts-month-at-0-33-each-verkada-s-mcp
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:15:07Z
video_id: nAyT6lkeSVI
url: https://www.youtube.com/watch?v=nAyT6lkeSVI
youtube_url: https://www.youtube.com/watch?v=nAyT6lkeSVI
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability", "Inference, serving & GPU infra", "Prompting & context engineering"]
transcript: false
---

# Triaging 4,700 Alerts/Month at $0.33 Each: Verkada's MCP Agent on Nine Pro... Rohan Sood & Adrian Ng

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=nAyT6lkeSVI) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Triaging 4,700 Alerts/Month at $0.33 Each: Verkada's MCP Agent on Nine Production Clusters - Rohan Sood & Adrian Ng, Verkada

Over the last three months Verkada's incident-triage agent handled about 4,700 production alerts a month across nine Kubernetes clusters at $0.33 per investigation, with an 87.5% prompt-cache-read ratio and a 139-second median time-to-summary. The control plane runs in-cluster on every shard. No AI-for-SRE SaaS is in the path; inference is managed Claude Opus 5, state lives on managed KV.

Three reversals shaped the system and each cut cost or restored reliability: pod-to-serverless ingress so chat deploys never drop alerts; per-pod to cross-cluster state on managed KV so a single investigation can span shards; single-shot to multi-turn under a 1-hour cache-TTL budget, where cost tracks investigation depth: about $0.27 for a five-call investigation and $1.29 past twenty-five.

MCP is the boring substrate that made the rest tractable: per-cluster MCP servers for ArgoCD, Prometheus, and the observability stack, with cross-cluster fan-out through the serverless ingress, and per-channel Markdown system prompts that retune triage behavior without a code change.
