---
id: K7t1C6T5kLU
title: "Brooks McMillin - Building & Breaking an MCP Permission Broker | [un]prompted 2, 2026"
slug: brooks-mcmillin-building-breaking-an-mcp-permission-broker
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: []
channel: "unprompted"
duration_min: 26
published_at: 2026-11-24T20:04:24Z
video_id: K7t1C6T5kLU
url: https://www.youtube.com/watch?v=K7t1C6T5kLU
youtube_url: https://www.youtube.com/watch?v=K7t1C6T5kLU
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: false
---

# Brooks McMillin - Building & Breaking an MCP Permission Broker | [un]prompted 2, 2026

**Speaker not identified**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=K7t1C6T5kLU) · [Conference site](https://unpromptedcon.org/)

## Description

Brooks McMillin, Security Engineer & AI Security Researcher, Dropbox, speaks at [un]prompted 2, 2026 on: Approval Is Not Human Presence: Building and Breaking an MCP Permission Broker.

An AI agent on a developer workstation often inherits the same UID, groups, environment, and credentials as its human operator. In that setting, an “Approve” action is just input the agent may be able to generate and not necessarily evidence that a human participated.
This talk presents a deployed MCP permission broker that requires evidence of human presence before granting sensitive capabilities as well as allowing for different coding agent sessions running as the same user to have different permissions. I’ll reconstruct a live boundary test run from the strongest position the agent held: the human’s UID, membership in the admin group, a writable source checkout, and a valid broker session.
Attendees will leave with a practical threat model, enforcement pattern, and adversarial test plan for making human approval a real security boundary.
