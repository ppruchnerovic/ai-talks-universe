---
id: 4T8Sy76WppM
title: "Least-Privilege by Default: Standardizing Identity-Aware AI Agent... Masato Kozuka, Hitachi, Ltd."
slug: least-privilege-by-default-standardizing-identity-aware-ai
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 34
published_at: 2026-11-20T20:07:22Z
video_id: 4T8Sy76WppM
url: https://www.youtube.com/watch?v=4T8Sy76WppM
youtube_url: https://www.youtube.com/watch?v=4T8Sy76WppM
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: false
---

# Least-Privilege by Default: Standardizing Identity-Aware AI Agent... Masato Kozuka, Hitachi, Ltd.

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `34 min`

[Watch the recording](https://www.youtube.com/watch?v=4T8Sy76WppM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Least-Privilege by Default: Standardizing Identity-Aware AI Agent Access into a Golden Path - Masato Kozuka, Hitachi, Ltd.

MCP makes it easy to connect AI agents to internal tools. It does not, however, tell you how to enforce least-privilege access to each of them consistently. Without a standardized approach, individual teams are forced to implement their own authorization layers. The result is not just security vulnerabilities, but platform sprawl.

Enforcing least-privilege access for AI agents raises three　challenges: verifying which user an agent is acting on behalf of, proving the agent's own identity as a workload, and controlling tool access based on both contexts. This session addresses each in turn by propagating user identity across trust boundaries via OAuth 2.0 Token Exchange, attesting agents as verified workloads via SPIFFE/SPIRE, and enforcing identity-aware access decisions via ABAC. It then packages these approaches as a reusable Golden Path that platform teams can adopt.

Leave with a security model for least-privilege AI agent access and a Golden Path ready to ship as a platform.
