---
id: VWLqmL-WYl4
title: "The SRE Is Not Dead: What AI Taught... Muhammed Yunas Chirayath, Best Buy & Ajmal Ali kannu, Self"
slug: the-sre-is-not-dead-what-ai-taught-muhammed-yunas-chirayath
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 33
published_at: 2026-11-20T20:12:02Z
video_id: VWLqmL-WYl4
url: https://www.youtube.com/watch?v=VWLqmL-WYl4
youtube_url: https://www.youtube.com/watch?v=VWLqmL-WYl4
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# The SRE Is Not Dead: What AI Taught... Muhammed Yunas Chirayath, Best Buy & Ajmal Ali kannu, Self

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `33 min`

[Watch the recording](https://www.youtube.com/watch?v=VWLqmL-WYl4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

The SRE Is Not Dead: What AI Taught Us about Missing Context in Kubernetes Incident Response - Muhammed Yunas Chirayath, Best Buy & Ajmal Ali kannu, Self

We introduced AI-assisted incident response into a large-scale financial services platform running on OpenShift and Kubernetes expecting faster resolutions and less engineer toil. Instead, we discovered the biggest bottleneck wasn't signal analysis—it was missing operational context.

AI could detect CPU spikes and latency increases, but it couldn't know a deployment had occurred 20 minutes earlier, a service owner had changed, or an upstream dependency was degrading. That gap led to poor prioritization and engineers chasing the wrong signals during incidents.

This session shares how we rebuilt incident response using OpenTelemetry, Argo CD, Prometheus, Grafana, and Backstage to combine telemetry, deployment intelligence, and service ownership into a single workflow.

Attendees will learn practical patterns for building context-aware incident response on Kubernetes, reducing alert fatigue, and improving operational decision-making beyond prediction-based tooling.
