---
id: QuoQlCSXQbA
title: "How Anthropic Almost Melted GKE (And the PRs... Maciek Różacki, Google & Jian Cheung, Anthropic"
slug: how-anthropic-almost-melted-gke-and-the-prs-maciek-rozacki
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:07:22Z
video_id: QuoQlCSXQbA
url: https://www.youtube.com/watch?v=QuoQlCSXQbA
youtube_url: https://www.youtube.com/watch?v=QuoQlCSXQbA
tags: []
topics: ["AI in the SDLC & engineering orgs"]
transcript: false
---

# How Anthropic Almost Melted GKE (And the PRs... Maciek Różacki, Google & Jian Cheung, Anthropic

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=QuoQlCSXQbA) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

How Anthropic Almost Melted GKE (And the PRs That Saved It) - Maciek Różacki, Google & Jian Cheung, Anthropic

At 50,000 nodes, component failure is a statistical certainty—but total control-plane collapse shouldn't be. When Anthropic and Google pushed GKE to these limits on production AI workloads, the real threat wasn't the initial faults; it was the catastrophic loss of graceful degradation. Default upstream mechanics frequently turned localized anomalies into cascading, fleet-wide stalls.
This talk explores six joint war stories where Kubernetes' built-in self-healing broke down: from a CNI startup probe that couldn't outlast its own informer sync, to an APF cost-misestimation that triggered master OOMs.
We will detail the exact failure modes, the joint debugging, and the upstream PRs that enforced blast-radius isolation. Finally, we’ll examine how these lessons drive forward-looking community work—like queue isolation and stateless controllers—ensuring Kubernetes handles massive scale gracefully without breaking.
