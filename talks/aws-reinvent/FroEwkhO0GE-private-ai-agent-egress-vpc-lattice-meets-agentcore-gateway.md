---
id: FroEwkhO0GE
title: "Private AI agent egress: VPC Lattice meets AgentCore Gateway"
slug: private-ai-agent-egress-vpc-lattice-meets-agentcore-gateway
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 18
published_at: 2026-12-14T12:30:36Z
video_id: FroEwkhO0GE
url: https://www.youtube.com/watch?v=FroEwkhO0GE
youtube_url: https://www.youtube.com/watch?v=FroEwkhO0GE
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "200 – intermediate", "amazon bedrock", "amazon vpc lattice", "developer / engineer", "machine learning", "net219", "networking & content delivery", "re:invent 2026", "shubham singh", "solution / systems architect", "system administrator"]
topics: ["Agents & orchestration"]
transcript: false
---

# Private AI agent egress: VPC Lattice meets AgentCore Gateway

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `18 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#200 – intermediate` `#amazon bedrock` `#amazon vpc lattice` `#developer / engineer` `#machine learning` `#net219` `#networking & content delivery` `#re:invent 2026` `#shubham singh` `#solution / systems architect` `#system administrator`

[Watch the recording](https://www.youtube.com/watch?v=FroEwkhO0GE) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Your AI agents need to call private MCP servers, internal REST APIs, and OAuth providers, but those backends must never touch the public internet. In this lightning talk, we demo how Amazon Bedrock AgentCore Gateway uses managed Amazon VPC Lattice endpoints to route agent traffic privately into your VPC. We'll configure a private MCP server target, show traffic staying on the AWS backbone, and cover key patterns including intermediate domain routing, private certificate workarounds with ALB, and cross-account connectivity. Walk away with a repeatable pattern for secure, zero-public-internet agentic workloads.
