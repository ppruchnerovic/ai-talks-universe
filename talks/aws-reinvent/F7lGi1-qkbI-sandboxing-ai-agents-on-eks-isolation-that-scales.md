---
id: F7lGi1-qkbI
title: "Sandboxing AI Agents on EKS: Isolation That Scales"
slug: sandboxing-ai-agents-on-eks-isolation-that-scales
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 code talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 40
published_at: 2026-12-15T09:08:58Z
video_id: F7lGi1-qkbI
url: https://www.youtube.com/watch?v=F7lGi1-qkbI
youtube_url: https://www.youtube.com/watch?v=F7lGi1-qkbI
tags: ["#amazon", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "adit modi", "agentic ai", "amazon eks", "com329", "developer / engineer", "devops engineer", "ishan modi", "kubernetes", "re:invent 2026", "serverless", "tech explorer"]
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: false
---

# Sandboxing AI Agents on EKS: Isolation That Scales

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 code talks` · `2026` · `40 min`

`##amazon` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#adit modi` `#agentic ai` `#amazon eks` `#com329` `#developer / engineer` `#devops engineer` `#ishan modi` `#kubernetes` `#re:invent 2026` `#serverless` `#tech explorer`

[Watch the recording](https://www.youtube.com/watch?v=F7lGi1-qkbI) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

AI agents execute untrusted code — one prompt injection away from data exfiltration. This session covers building graduated isolation for autonomous agents on EKS using the agent-sandbox controller. You'll learn why runtime tiers (runc → gVisor → Firecracker) map to different threat models, how SandboxClaim resources manage ephemeral agent lifecycle, and Cilium FQDN egress filtering that prevents exfiltration without blocking legitimate tool use. We'll whiteboard Karpenter NodePool design for gVisor-capable nodes, discuss cost tradeoffs between isolation levels, and share what breaks when you over-isolate. Leave with a production-ready isolation framework.
