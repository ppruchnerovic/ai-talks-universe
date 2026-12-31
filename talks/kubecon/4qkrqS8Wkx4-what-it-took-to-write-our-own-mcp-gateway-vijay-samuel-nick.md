---
id: 4qkrqS8Wkx4
title: "What It Took to Write Our Own MCP Gateway - Vijay Samuel & Nick Pordash, eBay"
slug: what-it-took-to-write-our-own-mcp-gateway-vijay-samuel-nick
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Vijay Samuel", "Nick Pordash"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T01:43:28Z
video_id: 4qkrqS8Wkx4
url: https://www.youtube.com/watch?v=4qkrqS8Wkx4
youtube_url: https://www.youtube.com/watch?v=4qkrqS8Wkx4
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# What It Took to Write Our Own MCP Gateway - Vijay Samuel & Nick Pordash, eBay

**Vijay Samuel, Nick Pordash**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=4qkrqS8Wkx4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

What It Took to Write Our Own MCP Gateway - Vijay Samuel & Nick Pordash, eBay

Today, everyone is vibe coding software regardless of it existing in the open or if there are vendor products available. At eBay, we wrote our own MCP Gateway. Not because we can, but because there wasn't one out there that fit all our requirements. It is a well known fact that identity is messy especially in organizations that have been around longer. However, heterogenous systems built around the OAuth model make things all the more challenging.

I as an end user, should be able to login once to the gateway and be able to communicate with any MCP server regardless of what kind of authentication the system behind it accepts. To be able to handle such diversity is exactly why we built our own Gateway.

This talk describes:
* how users interact with the gateway
* how we do routing and discovery
* how we introduced the concept of token exchange to freely move from one IAM system to another's token requirements
* what are the challenges we faced and still look to solve
