---
id: Hu3lDzm24Lo
title: "Unlocking Enterprise Knowledge for AI Agents at Scale with MCP - Spandana Balumuri & Nirav Jain"
slug: unlocking-enterprise-knowledge-for-ai-agents-at-scale-with
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Spandana Balumuri", "Nirav Jain"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 26
published_at: 2026-11-20T01:43:24Z
video_id: Hu3lDzm24Lo
url: https://www.youtube.com/watch?v=Hu3lDzm24Lo
youtube_url: https://www.youtube.com/watch?v=Hu3lDzm24Lo
tags: []
topics: ["Agents & orchestration", "Enterprise adoption & strategy", "Inference, serving & GPU infra", "RAG, retrieval & knowledge"]
transcript: false
---

# Unlocking Enterprise Knowledge for AI Agents at Scale with MCP - Spandana Balumuri & Nirav Jain

**Spandana Balumuri, Nirav Jain**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=Hu3lDzm24Lo) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Unlocking Enterprise Knowledge for AI Agents at Scale with MCP - Spandana Balumuri & Nirav Jain, Apple

Enterprise AI agents are limited by knowledge access, not model capability. A coding assistant that can't read internal API docs is just an expensive autocomplete. Most enterprise documentation lives behind SSO with multi-factor auth, spread across dozens of internal websites. MCP gives agents a standard protocol to query it, but what does the full production architecture look like?

This session presents an architecture blueprint for serving enterprise knowledge via MCP, centered on FastMCP. It covers MCP design patterns for scale: a two-phase tool pattern where agents resolve which sites to query then filter results enabling multi-tenancy. It also covers how knowledge stays current using a distributed ingestion pipeline on Ray that crawls auth-protected sites with authenticated browser sessions and generates embeddings to Milvus.

Attendees leave with an adoptable open-source architecture (Kubernetes, Ray, FastMCP, Milvus, Prometheus) and guidance on production deployment challenges.
