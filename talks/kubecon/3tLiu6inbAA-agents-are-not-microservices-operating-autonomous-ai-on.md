---
id: 3tLiu6inbAA
title: "Agents Are Not Microservices: Operating Autonomous AI on... Henrique Santana & Lanay Marques"
slug: agents-are-not-microservices-operating-autonomous-ai-on
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 19
published_at: 2026-11-20T01:39:41Z
video_id: 3tLiu6inbAA
url: https://www.youtube.com/watch?v=3tLiu6inbAA
youtube_url: https://www.youtube.com/watch?v=3tLiu6inbAA
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Agents Are Not Microservices: Operating Autonomous AI on... Henrique Santana & Lanay Marques

**Speaker not identified**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=3tLiu6inbAA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Agents Are Not Microservices: Operating Autonomous AI on Kubernetes - Henrique Santana, AWS & Lanay Marques, OllyGarden

Deploying a model inference endpoint on Kubernetes is well-understood. Deploying autonomous AI agents is not. Agents break core assumptions: pods hold state across interactions, resource consumption is unpredictable (idle then burst), health checks fail on pods that are "thinking," autoscalers cannot predict demand from agents that spawn sub-tasks dynamically, and graceful shutdown means waiting for multi-step reasoning to complete.

This talk identifies where Kubernetes primitives fall short for agentic workloads and what operators can do today. We cover adapted liveness and readiness probes for long-running inference, scaling strategies when agents trigger unpredictable downstream load, graceful termination for multi-step reasoning chains, and communication patterns between agents using MCP and A2A protocols on Kubernetes. Each gap is paired with a working pattern using existing Kubernetes features and CNCF projects.
