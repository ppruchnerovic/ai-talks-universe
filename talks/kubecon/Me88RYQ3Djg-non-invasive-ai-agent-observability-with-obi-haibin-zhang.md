---
id: Me88RYQ3Djg
title: "Non-Invasive AI Agent Observability With OBI - Haibin Zhang, Alibaba Cloud & Endre Sara, Causely"
slug: non-invasive-ai-agent-observability-with-obi-haibin-zhang
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Haibin Zhang"]
channel: "PyTorch Foundation"
duration_min: 29
published_at: 2026-09-24T20:34:16Z
video_id: Me88RYQ3Djg
url: https://www.youtube.com/watch?v=Me88RYQ3Djg
youtube_url: https://www.youtube.com/watch?v=Me88RYQ3Djg
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability", "RAG, retrieval & knowledge"]
transcript: false
---

# Non-Invasive AI Agent Observability With OBI - Haibin Zhang, Alibaba Cloud & Endre Sara, Causely

**Haibin Zhang**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=Me88RYQ3Djg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

AI applications have evolved from simple LLM calls to sophisticated agent workflows involving tool invocations, MCP interactions, vector embeddings, and RAG. A single agent task may trigger dozens of LLM calls and cross-service tool executions, making debugging extremely challenging.
This talk introduces how OpenTelemetry eBPF Instrumentation (OBI) extends observability capabilities for AI agents. By intercepting traffic at the network layer via eBPF, OBI transparently captures agent behavior — including MCP JSON-RPC tool calls, embedding and reranking operations, and multi-turn LLM-tool interactions. We will demonstrate how eBPF detects MCP Streamable HTTP, extracts tool calls from LLM responses (OpenAI, Anthropic, Gemini, and Qwen), and how the resulting telemetry data aligns with OpenTelemetry GenAI semantic conventions. Attendees will learn how zero-instrumentation observability enables comprehensive and transparent monitoring of complex AI agent systems running on Kubernetes.
