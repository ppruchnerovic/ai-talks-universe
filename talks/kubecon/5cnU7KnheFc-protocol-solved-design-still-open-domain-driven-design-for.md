---
id: 5cnU7KnheFc
title: "Protocol Solved, Design Still Open: Domain-Driven Design for MCP Servers - Fabrizio Lazzaretti"
slug: protocol-solved-design-still-open-domain-driven-design-for
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Protocol Solved", "Fabrizio Lazzaretti"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T01:43:28Z
video_id: 5cnU7KnheFc
url: https://www.youtube.com/watch?v=5cnU7KnheFc
youtube_url: https://www.youtube.com/watch?v=5cnU7KnheFc
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Protocol Solved, Design Still Open: Domain-Driven Design for MCP Servers - Fabrizio Lazzaretti

**Protocol Solved, Fabrizio Lazzaretti**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=5cnU7KnheFc) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Protocol Solved, Design Still Open: Domain-Driven Design for MCP Servers - Fabrizio Lazzaretti, Wavestone

The Model Context Protocol (MCP) went from zero servers in late 2024 to thousands within a year, most thin wrappers over REST endpoints and database tables. When agents fail, it's rarely the model that's weak; it's that the tool surface is incoherent. We're repeating the REST-over-CRUD mistakes of the 2010s, one layer up.
An MCP tool is an API contract for a non-deterministic consumer: the name, description, and schema are all the agent has to work with. Domain language is a reliability concern, not an aesthetic one.
This talk shows how Domain-Driven Design maps onto MCP design. Building on Anthropic's finding that code execution can cut token usage by up to 98.7%, the question isn't "should we build an MCP server?" but "which capabilities are tools, which are code APIs, and which are skills?"
A before-and-after example leaves you with a repeatable method: start from the bounded context, classify each capability by surface, and name tools in your business's words, not your database's.
