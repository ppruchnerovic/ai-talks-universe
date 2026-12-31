---
id: lIbzmHEwazM
title: "Beyond Dashboards: A Semantic Layer for AI-Driven Observability in... Pronnoy Goswami, NVIDIA"
slug: beyond-dashboards-a-semantic-layer-for-ai-driven
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 26
published_at: 2026-11-20T19:59:08Z
video_id: lIbzmHEwazM
url: https://www.youtube.com/watch?v=lIbzmHEwazM
youtube_url: https://www.youtube.com/watch?v=lIbzmHEwazM
tags: []
topics: ["Agents & orchestration", "Classic ML & data science", "Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# Beyond Dashboards: A Semantic Layer for AI-Driven Observability in... Pronnoy Goswami, NVIDIA

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=lIbzmHEwazM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Beyond Dashboards: A Semantic Layer for AI-Driven Observability in Kubernetes - Pronnoy Goswami, NVIDIA

Kubernetes environments generate enormous telemetry volumes, yet most AI observability integrations treat logs and traces as raw text — producing hallucination-prone, unreliable incident responses.

This session presents a production-validated four-layer architecture built on CNCF-native tooling: OpenTelemetry for signal collection, a Model Context Protocol (MCP) server as a typed semantic query layer, and AI-driven agents for proactive root-cause analysis. The speaker shares production lessons from running this architecture at petabyte scale across multi-region Kubernetes deployments at Workday.

Attendees will understand why raw OTel pipelines fail with LLMs, how an MCP server exposes telemetry as structured, queryable context, and the cardinality and latency tradeoffs encountered in production. The session closes with a code walkthrough of a lightweight MCP server integrating with Prometheus or Mimir, and practical criteria for when agentic observability genuinely reduces MTTR.
