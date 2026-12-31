---
id: uz03_BL5-UI
title: "Gabi Nakibly - Who Is Prompt-Injecting Coding Agents? | [un]prompted 2, 2026"
slug: gabi-nakibly-who-is-prompt-injecting-coding-agents-un
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Gabi Nakibly"]
channel: "unprompted"
duration_min: 21
published_at: 2026-11-24T20:06:39Z
video_id: uz03_BL5-UI
url: https://www.youtube.com/watch?v=uz03_BL5-UI
youtube_url: https://www.youtube.com/watch?v=uz03_BL5-UI
tags: []
topics: ["Agents & orchestration", "Coding assistants & agents", "Prompting & context engineering"]
transcript: false
---

# Gabi Nakibly - Who Is Prompt-Injecting Coding Agents? | [un]prompted 2, 2026

**Gabi Nakibly**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=uz03_BL5-UI) · [Conference site](https://unpromptedcon.org/)

## Description

Gabi Nakibly, Distinguished Researcher, Radware, speaks at [un]prompted 2, 2026 on: Who Is Prompt-Injecting Coding Agents? A Scan of 86 Million GitHub Items.

A hidden HTML comment in a GitHub issue can hijack a coding agent. This has been repeatedly shown in demos and research PoCs. But how often are attackers in the wild actually trying it, and what do they want?
We launched the first GitHub-wide scan to hunt for indirect prompt injections across 86 million GitHub items: issues, PRs, comments and READMEs. We extracted hidden text (e.g., HTML comments) then screened it with novel heuristics and a two-stage LLM classifier. We then manually reviewed every flagged candidate.
We identified prompt injections in roughly 2.5 of every 100K GitHub items. A key finding is that injections serve diverse objectives: orchestration of project agents, constrain visiting bots, growth hacking, and malicious exfil data.
We’ll dissect real injections, map their objectives, and explain our detection blind spots. We release the detector, prompts, and taxonomy so others can investigate who is steering coding agents and why.
