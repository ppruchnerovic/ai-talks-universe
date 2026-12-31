---
id: 6Mi49OePBa8
title: "MCP Without Polling: Building Reactive Agents with Continuous Queries - Aman Singh, Microsoft"
slug: mcp-without-polling-building-reactive-agents-with
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Aman Singh"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 22
published_at: 2026-11-20T01:43:24Z
video_id: 6Mi49OePBa8
url: https://www.youtube.com/watch?v=6Mi49OePBa8
youtube_url: https://www.youtube.com/watch?v=6Mi49OePBa8
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# MCP Without Polling: Building Reactive Agents with Continuous Queries - Aman Singh, Microsoft

**Aman Singh**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=6Mi49OePBa8) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

MCP Without Polling: Building Reactive Agents with Continuous Queries - Aman Singh, Microsoft

Polling current state forces agents to trade freshness for repeated queries and can miss conditions that appear and disappear between checks. Forwarding every raw change makes models spend expensive tokens deciding which events matter.

This session shows MCP developers and agent builders how continuous graph queries in Drasi turn changes in existing data sources into streams of meaningful business events. Examples include orders becoming high-value and orders remaining unprocessed beyond a deadline, even when no new database write occurs.

The demo follows an agent discovering streams, choosing a subscription, and using MCP tools to investigate and act when a relevant event arrives. A prototype of MCP's emerging Events extension, a proposed standard for event discovery and subscriptions, connects producers and agents.

Attendees will learn to separate event detection from agent reasoning, understand query-result transitions, and combine event subscriptions with authoritative tool calls.
