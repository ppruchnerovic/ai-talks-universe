---
id: X8juN2BRJsw
title: "Rock Lambros & Fred Wilmot - All Tokens Are Created Equal | [un]prompted 2, 2026"
slug: rock-lambros-fred-wilmot-all-tokens-are-created-equal-un
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Rock Lambros", "Fred Wilmot"]
channel: "unprompted"
duration_min: 17
published_at: 2026-11-24T20:07:52Z
video_id: X8juN2BRJsw
url: https://www.youtube.com/watch?v=X8juN2BRJsw
youtube_url: https://www.youtube.com/watch?v=X8juN2BRJsw
tags: []
topics: ["Prompting & context engineering", "Security, safety & red teaming"]
transcript: false
---

# Rock Lambros & Fred Wilmot - All Tokens Are Created Equal | [un]prompted 2, 2026

**Rock Lambros, Fred Wilmot**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=X8juN2BRJsw) · [Conference site](https://unpromptedcon.org/)

## Description

Rock Lambros, Director of AI Standards and Governance, Zenity & Fred Wilmot, CEO & Co-Founder, Detecteam, speak at [un]prompted 2, 2026 on: All Tokens Are Created Equal, Including the Attacker's.

EchoLeak (CVE-2025-32711, CVSS 9.3) walked data out of Microsoft 365 Copilot with zero clicks. No memory bug. No blown permission. Attacker text landed in the context window and the model did what it said, because transformer attention reads no trust label on any token. Your system prompt, a poisoned README, and an MCP tool definition all get the same scaled dot-product treatment.
So we measured it. Attention mass on the protective span collapsing as an attacker floods the window, plotted against attack success climbing. Then we built the thing nobody has: a record of what the model actually saw. We're releasing CxBOM, a CycloneDX-based bill of materials for the context window. It logs every component, its trust ring, and its provenance, and it fails the session when an externally supplied MCP tool definition is assembled with operator-level authority. That inversion is the bug behind CVE-2025-54135 and CVE-2025-54136.
Live demo. Schema, emitter, validator, fixtures. Yours to run.
