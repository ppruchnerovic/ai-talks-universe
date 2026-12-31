---
id: RdiFmPCYOg4
title: "Integrating Envoy AI Gateway and Kyverno Authz... Jim Bugwadia, Nirmata & Deepak Goel, Nutanix Inc"
slug: integrating-envoy-ai-gateway-and-kyverno-authz-jim-bugwadia
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T20:13:15Z
video_id: RdiFmPCYOg4
url: https://www.youtube.com/watch?v=RdiFmPCYOg4
youtube_url: https://www.youtube.com/watch?v=RdiFmPCYOg4
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Integrating Envoy AI Gateway and Kyverno Authz... Jim Bugwadia, Nirmata & Deepak Goel, Nutanix Inc

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=RdiFmPCYOg4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Integrating Envoy AI Gateway and Kyverno Authz for Realtime Governance of LLM and MCP Traffic - Jim Bugwadia, Nirmata & Deepak Goel, Nutanix Inc

Agentic AI has evolved models from passive text generators into active operators that invoke APIs, query databases, and execute tool calls. Standard Kubernetes RBAC cannot govern non-deterministic actions driven by unvalidated prompts. This session presents a cloud-native architecture that integrates the Envoy AI Gateway with Kyverno’s declarative policy model to govern autonomous AI intent before execution. The session demonstrates how Envoy acts as a specialized data plane for LLM traffic, using Envoy’s External Processing API to "de-frame" Model Context Protocol (MCP) payloads. The Kyverno service then intercepts these extracted intents, applying declarative, YAML-based policies to authorize or block model actions in real time. Attendees will explore techniques to inspect MCP payloads at the gateway layer, author policy rules for AI agents, and enforce zero-trust boundaries without altering underlying agent code.
