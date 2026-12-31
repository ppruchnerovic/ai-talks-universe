---
id: 2Pzq0QrtZ44
title: "How Podium Ships 30% of PRs with Autonomous K8s Coding Agents - Drew Bowman, Podium"
slug: how-podium-ships-30-of-prs-with-autonomous-k8s-coding
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Drew Bowman"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T20:05:53Z
video_id: 2Pzq0QrtZ44
url: https://www.youtube.com/watch?v=2Pzq0QrtZ44
youtube_url: https://www.youtube.com/watch?v=2Pzq0QrtZ44
tags: []
topics: ["AI in the SDLC & engineering orgs", "Agents & orchestration", "Coding assistants & agents", "Inference, serving & GPU infra"]
transcript: false
---

# How Podium Ships 30% of PRs with Autonomous K8s Coding Agents - Drew Bowman, Podium

**Drew Bowman**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=2Pzq0QrtZ44) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

How Podium Ships 30% of PRs with Autonomous K8s Coding Agents - Drew Bowman, Podium

30% of merged PRs at Podium require no human author. They are opened and closed by autonomous coding agents.

Podium built a Kubernetes-native agent orchestrator: each agent runs as an isolated pod, picks up a task, writes code, and tests its own changes against a real environment before opening a PR. Kubernetes handles the scheduling and isolation, letting hundreds of agents run concurrently without stepping on each other or the production system.

The key insight: agent reliability is not about the model. It is about the feedback loop. Agents that can test against real systems catch their own bugs before a human ever sees the PR.

Drew Bowman, Sr Eng Manager for SDLC at Podium, shares the architecture, the task taxonomy (what agents handle reliably vs. where they still fail), and what changes in an engineering org when 3 in 10 PRs no longer needs a human author.
