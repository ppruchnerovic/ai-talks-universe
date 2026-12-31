---
id: We4IhkD0Bos
title: "Minutes, Not Weeks: Long-Term Memory for AI Applications With PowerMem - Yihang Li"
slug: minutes-not-weeks-long-term-memory-for-ai-applications-with
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Yihang Li"]
channel: "PyTorch Foundation"
duration_min: 28
published_at: 2026-09-24T20:35:46Z
video_id: We4IhkD0Bos
url: https://www.youtube.com/watch?v=We4IhkD0Bos
youtube_url: https://www.youtube.com/watch?v=We4IhkD0Bos
tags: []
topics: []
transcript: false
---

# Minutes, Not Weeks: Long-Term Memory for AI Applications With PowerMem - Yihang Li

**Yihang Li**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=We4IhkD0Bos) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Every AI app eventually needs memory. Most teams hit the same walls: choosing a backend locks them into a later rewrite, wiring retrieval and lifecycle bleeds into every layer, and non-Python teammates have no clean way in.

PowerMem is an open-source (Apache 2.0) memory library that treats these as developer-experience problems. The talk covers the design choices: auto-loading config from .env so the first example is under ten lines of Python; one memory API across five surfaces (Python SDK, pmem CLI with shell, HTTP API with OpenAPI docs, MCP server over SSE/stdio/streamable-http, web dashboard); pluggable storage (OceanBase, PostgreSQL, SQLite) and model providers so prototype and production share one code path; schema migration and backup/restore baked into the CLI.

Attendees leave with patterns for multi-surface developer experience and a practical checklist for evaluating memory libraries.
