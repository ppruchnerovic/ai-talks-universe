---
id: 5AuqhKqG4RI
title: "Zuul and OpenClaw, Safe Agentic Coding Via Human Collaboration Tools - Monty Taylor, WanderTracks"
slug: zuul-and-openclaw-safe-agentic-coding-via-human
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Monty Taylor"]
channel: "PyTorch Foundation"
duration_min: 38
published_at: 2026-09-24T20:35:40Z
video_id: 5AuqhKqG4RI
url: https://www.youtube.com/watch?v=5AuqhKqG4RI
youtube_url: https://www.youtube.com/watch?v=5AuqhKqG4RI
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Zuul and OpenClaw, Safe Agentic Coding Via Human Collaboration Tools - Monty Taylor, WanderTracks

**Monty Taylor**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `38 min`

[Watch the recording](https://www.youtube.com/watch?v=5AuqhKqG4RI) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

OpenClaw isn't normally used side by side with "safe". But it turns out, for the past 15 years OpenDev and Zuul have been building tools and processes to support safe collaboration between thousands of unknown parties. These tools turn out to be AMAZING at unleashing the potential of systems like OpenClaw, all you have to do is treat your AI agents like untrusted people. What could possibly go wrong?

Using work on the WanderTracks project as an example, we'll walk through the architecture and approach, showing examples of separate long-lived coding and review agents interacting via the same Gerrit review and Zuul gating system we use for everyone else. We'll look at the gerrit and zuul plugins for OpenClaw that allow using code review as communication channels, and we'll highlight the use of Matrix as the primary human to agent communication channel, just like how the Zuul and OpenDev projects. And we'll highlight on the way we're running OpenClaw itself (note, not on my laptop)
