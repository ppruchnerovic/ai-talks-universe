---
id: JF_1O1EOvAY
title: "Daniel Geyshis & Tamir Isaschar - BITE - Behavior-Intent Traceable Evaluation | [un]prompted 2, 2026"
slug: daniel-geyshis-tamir-isaschar-bite-behavior-intent
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Daniel Geyshis", "Tamir Isaschar"]
channel: "unprompted"
duration_min: 23
published_at: 2026-11-24T20:02:16Z
video_id: JF_1O1EOvAY
url: https://www.youtube.com/watch?v=JF_1O1EOvAY
youtube_url: https://www.youtube.com/watch?v=JF_1O1EOvAY
tags: []
topics: ["Evals, observability & reliability"]
transcript: false
---

# Daniel Geyshis & Tamir Isaschar - BITE - Behavior-Intent Traceable Evaluation | [un]prompted 2, 2026

**Daniel Geyshis, Tamir Isaschar**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=JF_1O1EOvAY) · [Conference site](https://unpromptedcon.org/)

## Description

Daniel Geyshis, Head of AI, Knostic & Tamir Isaschar, Senior Security Researcher, Knostic, speak at [un]prompted 2, 2026 on: BITE - Behavior-Intent Traceable Evaluation.

Scanners for extensions, skills, and MCP servers hit a precision wall: too many false positives. We address this by mapping behavioral signals, connecting them into chains, and interpreting them against the program's intent.
The flow:
1. Map signals such as credential reads, outbound calls, and file writes. Each can be legitimate on its own.
2. Connect signals into behavior chains.
3. Apply BITE (Behavior-Intent Traceable Evaluation): compare each chain with stated intent to decide whether it is legitimate, risky, or malicious.
BITE is the key innovation. Rather than use the model as a black-box classifier, We ground its judgment in evidence from the artifact: code, connected behaviors, internal structure, and declared purpose. This reduces false positives, cost, and inconsistent judgments while keeping verdicts traceable to evidence. Stricter intent checks may also create false negatives.
Using malicious cases, we show what failed, what improved, and where the approach falls short.
