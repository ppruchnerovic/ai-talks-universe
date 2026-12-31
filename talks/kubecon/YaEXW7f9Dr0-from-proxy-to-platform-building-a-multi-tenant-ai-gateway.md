---
id: YaEXW7f9Dr0
title: "From Proxy to Platform: Building a Multi-Tenant AI Gateway - Dibyo Mukherjee & Tushar More, Adobe"
slug: from-proxy-to-platform-building-a-multi-tenant-ai-gateway
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Dibyo Mukherjee", "Tushar More"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 22
published_at: 2026-11-20T19:59:47Z
video_id: YaEXW7f9Dr0
url: https://www.youtube.com/watch?v=YaEXW7f9Dr0
youtube_url: https://www.youtube.com/watch?v=YaEXW7f9Dr0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# From Proxy to Platform: Building a Multi-Tenant AI Gateway - Dibyo Mukherjee & Tushar More, Adobe

**Dibyo Mukherjee, Tushar More**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=YaEXW7f9Dr0) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From Proxy to Platform: Building a Multi-Tenant AI Gateway - Dibyo Mukherjee & Tushar More, Adobe

AI model gateways start simple: route requests to LLMs, centralize access, and log usage. The harder problem comes later - how does an organization turn single-team proxies into shared platform infrastructure without making model access slow, opaque, or developer-hostile.

This case study traces the evolution of LLM access from users sharing long-lived tokens to a multi-tenant gateway platform serving 20+ teams and users managing 200+ models. Each stage came from a real use case: virtual keys and team-scoped access for isolation, self-service onboarding and discovery for velocity, and legal approval workflows for governance. As adoption scaled, the gateway grew beyond highly available model routing into cost governance: budgets, savings attribution, and cost-optimization intelligence.
Attendees will leave with a maturity model for AI gateways on Kubernetes: what belongs in the gateway, what belongs in platform automation, and which tradeoffs appear only after many teams depend on it.
