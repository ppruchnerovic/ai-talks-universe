---
id: 7U-_1VdbuH4
title: "Architecting the Agentic Data Plane: Scaling MCP - Nikita Verma & Harshita Varma"
slug: architecting-the-agentic-data-plane-scaling-mcp-nikita
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Nikita Verma", "Harshita Varma"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T01:43:31Z
video_id: 7U-_1VdbuH4
url: https://www.youtube.com/watch?v=7U-_1VdbuH4
youtube_url: https://www.youtube.com/watch?v=7U-_1VdbuH4
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Architecting the Agentic Data Plane: Scaling MCP - Nikita Verma & Harshita Varma

**Nikita Verma, Harshita Varma**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=7U-_1VdbuH4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Architecting the Agentic Data Plane: Scaling MCP - Nikita Verma, Individual & Harshita Varma, Juspay Technologies

The Model Context Protocol (MCP) solves agent-to-tool integration, but it breaks Kubernetes scaling paradigms. When shifting MCP from local stdio to distributed clusters, platforms hit a wall: standard ingress controllers aggressively terminate long-lived Server-Sent Events (SSE), and stateless proxies fail to maintain the JSON-RPC state machines required by multi-agent loops.

This session engineers the "Agentic Data Plane." We deconstruct MCP’s architecture to expose why traditional L7 routing fails and provide a blueprint for a state-aware infrastructure layer that decouples AI hosts from tool servers.

Attendees will learn:

L7 Protocol Interception: Configuring Envoy to natively inspect MCP JSON-RPC payloads, enabling tool-specific rate-limiting.

Stateful SSE Fan-Out: Tuning TCP draining and keep-alives to support hours-long agent reasoning streams across ephemeral nodes without dropping context.

Transport Decoupling: Shifting from rigid stdio sidecars to scalable HTTP meshes.
