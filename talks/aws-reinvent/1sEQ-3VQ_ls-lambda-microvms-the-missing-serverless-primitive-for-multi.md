---
id: 1sEQ-3VQ_ls
title: "Lambda MicroVMs: The Missing Serverless Primitive for Multi-Tenant Agents"
slug: lambda-microvms-the-missing-serverless-primitive-for-multi
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 17
published_at: 2026-12-14T10:40:29Z
video_id: 1sEQ-3VQ_ls
url: https://www.youtube.com/watch?v=1sEQ-3VQ_ls
youtube_url: https://www.youtube.com/watch?v=1sEQ-3VQ_ls
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "agentic ai", "amazon bedrock", "amazon eventbridge", "application security", "artificial intelligence", "aws lambda", "com340", "darshit pandya", "developer / engineer", "devops engineer", "it professional", "re:invent 2026", "serverless"]
topics: ["Agents & orchestration"]
transcript: false
---

# Lambda MicroVMs: The Missing Serverless Primitive for Multi-Tenant Agents

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `17 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#agentic ai` `#amazon bedrock` `#amazon eventbridge` `#application security` `#artificial intelligence` `#aws lambda` `#com340` `#darshit pandya` `#developer / engineer` `#devops engineer` `#it professional` `#re:invent 2026` `#serverless`

[Watch the recording](https://www.youtube.com/watch?v=1sEQ-3VQ_ls) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Lambda Functions are stateless and time out after 15 minutes. Fargate tasks are expensive to keep warm. When building multi-tenant agent platforms, I needed per-tenant isolation without per-tenant cost. Lambda MicroVMs solve this: Firecracker VM-level isolation, 8-hour stateful execution, auto-suspend when idle, instant resume on next request. This session walks through the architecture I built, replacing always-on containers with MicroVMs as per-tenant agent sandboxes. I'll share the tradeoffs, what surprised me, and a deployable pattern you can take home and ship.
