---
id: uy7_RsgPf3w
title: "Zero-Trust Telemetry: Stopping AI-Powered... Chad M. Crowell, Akamai & Diana Todea, VictoriaMetrics"
slug: zero-trust-telemetry-stopping-ai-powered-chad-m-crowell
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T20:04:25Z
video_id: uy7_RsgPf3w
url: https://www.youtube.com/watch?v=uy7_RsgPf3w
youtube_url: https://www.youtube.com/watch?v=uy7_RsgPf3w
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability", "Security, safety & red teaming"]
transcript: false
---

# Zero-Trust Telemetry: Stopping AI-Powered... Chad M. Crowell, Akamai & Diana Todea, VictoriaMetrics

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=uy7_RsgPf3w) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Zero-Trust Telemetry: Stopping AI-Powered Poisoning Attacks on Observability Pipelines - Chad M. Crowell, Akamai & Diana Todea, VictoriaMetrics

What if your AI-powered observability stack could be quietly poisoned to trick AIOps agents into executing back doors or rogue deployments?

Our talk presents a production hardened zero trust telemetry architecture iterated on through real-world incidents: mTLS between OpenTelemetry Collectors and backends to encrypt and authenticate every payload; cert-based auth for federated Prometheus scrapes to prevent scraper hijacks; fine-grained RBAC on Loki and Grafana queries to block exfiltration; and append-only storage with cryptographic hashing to detect tampering before it fools your AIOps.

We’ll discuss the attack primitives in detail:
- AI-orchestrated injection exploiting tail-sampling blind spots
- Federation pivots chaining through scraped exporter paths
- Query-driven exfiltration of credential-stuffed logs

The audience will walk away with deployable Kubernetes manifests, eBPF verifier scripts for kernel isolation, and a battle-tested threat model template.
