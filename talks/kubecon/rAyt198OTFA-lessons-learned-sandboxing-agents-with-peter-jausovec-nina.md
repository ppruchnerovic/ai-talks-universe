---
id: rAyt198OTFA
title: "Lessons Learned Sandboxing Agents with... Peter Jausovec, Nina Polshakova & Eitan Yarmush, Solo.io"
slug: lessons-learned-sandboxing-agents-with-peter-jausovec-nina
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T20:10:36Z
video_id: rAyt198OTFA
url: https://www.youtube.com/watch?v=rAyt198OTFA
youtube_url: https://www.youtube.com/watch?v=rAyt198OTFA
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Lessons Learned Sandboxing Agents with... Peter Jausovec, Nina Polshakova & Eitan Yarmush, Solo.io

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=rAyt198OTFA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Lessons Learned Sandboxing Agents with kagent - Peter Jausovec, Nina Polshakova & Eitan Yarmush, Solo.io

Is an agent a normal Kubernetes workload?

It needs compute, identity, networking, storage, and lifecycle management - so it looks like one. But an agent session is long-lived, stateful, bursty, and mostly idle.

And it can do anything a user can. That's what makes sandboxing critical.

The sandbox defines what the agent can see, touch, call, and persist: filesystem access, tool permissions, credentials, network policy, identity, and cleanup. Getting that boundary wrong is a security incident waiting to happen.

This talk covers the lessons we learned designing and implementing agent sandboxing for kagent - including NVIDIA's OpenShell,  Kubernetes' agent-sandbox, and Google's substrate support - and what teams need to think about before trusting agents with code execution, credentials, network access, and production data.
