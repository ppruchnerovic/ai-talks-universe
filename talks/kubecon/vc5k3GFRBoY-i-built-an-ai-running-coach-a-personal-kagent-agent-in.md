---
id: vc5k3GFRBoY
title: "I Built an AI Running Coach: A Personal kagent Agent in Production - Adam Gordon Bell, Pulumi"
slug: i-built-an-ai-running-coach-a-personal-kagent-agent-in
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Adam Gordon Bell"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:10:28Z
video_id: vc5k3GFRBoY
url: https://www.youtube.com/watch?v=vc5k3GFRBoY
youtube_url: https://www.youtube.com/watch?v=vc5k3GFRBoY
tags: []
topics: ["Agents & orchestration", "Training, fine-tuning & model building"]
transcript: false
---

# I Built an AI Running Coach: A Personal kagent Agent in Production - Adam Gordon Bell, Pulumi

**Adam Gordon Bell**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=vc5k3GFRBoY) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

I Built an AI Running Coach: A Personal kagent Agent in Production - Adam Gordon Bell, Pulumi

Every September, I race my friend Malcolm at the Monster of Mazinaw, a 43 km trail ultra in eastern Ontario. Every year, Malcolm wins. So last year I built myself an agentic running coach.

It runs as a kagent Agent CRD on Kubernetes. It reads my Strava and Peloton activity, remembers my training history, and messages me to keep me on track.

It is an event-driven system that has to handle the messy parts: training data that disagrees with itself, memory across weeks, schedule conflicts, and the Strava and Peloton APIs going down.

This talk shows how I built it, where it broke, and why this same pattern works beyond running. The same techniques work for a FinOps agent that watches cloud spend, or a team-specific assistant that knows your runbooks.

kagent, Kubernetes, and open-weight models put this within reach for one person and one problem.
