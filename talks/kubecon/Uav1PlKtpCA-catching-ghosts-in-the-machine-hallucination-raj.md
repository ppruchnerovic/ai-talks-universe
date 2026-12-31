---
id: Uav1PlKtpCA
title: "Catching Ghosts in the Machine: Hallucination... Raj Bhensadadia & Prschita Prschita, Apple"
slug: catching-ghosts-in-the-machine-hallucination-raj
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 34
published_at: 2026-11-20T20:03:12Z
video_id: Uav1PlKtpCA
url: https://www.youtube.com/watch?v=Uav1PlKtpCA
youtube_url: https://www.youtube.com/watch?v=Uav1PlKtpCA
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability"]
transcript: false
---

# Catching Ghosts in the Machine: Hallucination... Raj Bhensadadia & Prschita Prschita, Apple

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `34 min`

[Watch the recording](https://www.youtube.com/watch?v=Uav1PlKtpCA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Catching Ghosts in the Machine: Hallucination Detection for Observability Agents - Raj Bhensadadia & Prschita Prschita, Apple

Last year at KubeCon, we showed how MCP and LLMs let you talk to your dashboards. The next step is agents that investigate incidents autonomously. An agent queries Prometheus, reads logs, and produces an RCA, but the metric it cites does not exist, the service dependency it assumes has no edge in the mesh, and the deploy it blames was in another namespace. The diagnosis looks expert and is fabricated.

We call these observability hallucinations: agents inventing metrics, service relationships, or causal timelines. Unlike generic LLM hallucinations, these are detectable because ground truth exists in your infrastructure. Prometheus metadata knows every metric. Kubernetes discovery knows every service path.

This talk presents three hallucination types: metric, topological, and temporal - with a detection architecture that validates claims. We will demo how MCP tool-call interception, evidence grounding, and a self-correction loop correct analysis before it reaches the on-call engineer.
