---
id: JZtHH8ISFro
title: "Running MCP Servers at Scale: Sandboxed Tool... Harkirat Singh, Freelancer & Hrittik Roy, vCluster"
slug: running-mcp-servers-at-scale-sandboxed-tool-harkirat-singh
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 27
published_at: 2026-11-20T19:59:00Z
video_id: JZtHH8ISFro
url: https://www.youtube.com/watch?v=JZtHH8ISFro
youtube_url: https://www.youtube.com/watch?v=JZtHH8ISFro
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Running MCP Servers at Scale: Sandboxed Tool... Harkirat Singh, Freelancer & Hrittik Roy, vCluster

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=JZtHH8ISFro) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Running MCP Servers at Scale: Sandboxed Tool Execution on Kubernetes - Harkirat Singh, Freelancer & Hrittik Roy, vCluster

Model Context Protocol (MCP) is becoming the standard for connecting LLMs to tools — but running MCP servers in production raises hard infrastructure questions: How do you isolate tool execution per user? How do you scale to thousands of concurrent sessions without cold-start penalty? How do you safely expose filesystem, shell, and network access to agents?

This session presents a Kubernetes-native approach to MCP server infrastructure using warm sandbox pools. We show how SandboxSet pre-warms execution environments, SandboxClaim binds them to agent sessions in under 100ms, and checkpoint/restore preserves tool state across session boundaries. We cover threat isolation (per-sandbox namespaces + seccomp), dynamic volume injection for per-user data, and graceful session handoff when an MCP server needs upgrade. Attendees leave with reusable patterns for deploying MCP servers at production scale on Kubernetes — without rebuilding your infrastructure from scratch.
