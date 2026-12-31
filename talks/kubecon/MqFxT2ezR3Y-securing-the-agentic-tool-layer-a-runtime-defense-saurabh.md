---
id: MqFxT2ezR3Y
title: "Securing the Agentic Tool Layer: A Runtime Defense... - Saurabh Yergattikar & Harshul Jain"
slug: securing-the-agentic-tool-layer-a-runtime-defense-saurabh
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Saurabh Yergattikar", "Harshul Jain"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T01:43:24Z
video_id: MqFxT2ezR3Y
url: https://www.youtube.com/watch?v=MqFxT2ezR3Y
youtube_url: https://www.youtube.com/watch?v=MqFxT2ezR3Y
tags: []
topics: ["Agents & orchestration", "Science, healthcare & applied ML", "Security, safety & red teaming"]
transcript: false
---

# Securing the Agentic Tool Layer: A Runtime Defense... - Saurabh Yergattikar & Harshul Jain

**Saurabh Yergattikar, Harshul Jain**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=MqFxT2ezR3Y) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Securing the Agentic Tool Layer: A Runtime Defense Framework for MCP Agent Deployments - Saurabh Yergattikar, eBay & Harshul Jain, Audible

Most LLM safety work guards the user prompt. MCP agents face a different problem: the attack arrives through the tools the agent already trusts. A poisoned tool description, a hidden instruction in a tool response, or a malicious server pulled from a public registry can hijack an agent without ever touching the user.

This session walks through a threat taxonomy built from 80+ techniques catalogued under SAFE-MCP, a Linux Foundation/OpenSSF project, then shows a runtime proxy that validates tool calls and responses inline, with no changes to the agent or server. In red-team testing across five model backends, it cut tool-poisoning success from 74% to under 9% and indirect injection from 47% to under 6%, adding under 120ms per call.

Attendees leave with a concrete defense architecture, the false-positive tradeoffs that matter in production, and what to vet before approving an MCP server for their stack.
