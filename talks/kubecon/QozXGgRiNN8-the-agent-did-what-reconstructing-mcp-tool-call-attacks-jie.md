---
id: QozXGgRiNN8
title: "The Agent Did What? Reconstructing MCP Tool-Call Attacks - Jie Wu, Shopify"
slug: the-agent-did-what-reconstructing-mcp-tool-call-attacks-jie
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Jie Wu"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 26
published_at: 2026-11-20T01:43:28Z
video_id: QozXGgRiNN8
url: https://www.youtube.com/watch?v=QozXGgRiNN8
youtube_url: https://www.youtube.com/watch?v=QozXGgRiNN8
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: false
---

# The Agent Did What? Reconstructing MCP Tool-Call Attacks - Jie Wu, Shopify

**Jie Wu**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=QozXGgRiNN8) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

The Agent Did What? Reconstructing MCP Tool-Call Attacks - Jie Wu, Shopify

Your AI agent reads a web page. Hidden in the content is an instruction meant for the agent, not for you: indirect prompt injection. Minutes later, the agent uses MCP to retrieve customer data and send it outside your environment. You are the responder. What happened, and can you prove it?

No single log tells the story. The cloud audit log shows what resource was accessed. The MCP tool-call log shows which tools ran, what data they handled, and where it went. Matched on time, resource, and content, they reconstruct the chain.

This talk reproduces the attack in a controlled demo, then rebuilds it step by step: this tool call, this data, this moment. Tool calls are captured by a minimal MCP audit proxy that emits OpenTelemetry spans to Jaeger, turning the incident into a trace. Attendees leave with a practical method to reconstruct MCP attacks, join tool-call evidence to cloud audit logs, and understand what these logs can and cannot prove.
