---
id: FMKW3oa5g5g
title: "Gone in 60 Minutes: Effectively Close... Ben Hirschberg, ARMO & Dr. Constanze Roedig, fusioncore.ai"
slug: gone-in-60-minutes-effectively-close-ben-hirschberg-armo-dr
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T20:09:10Z
video_id: FMKW3oa5g5g
url: https://www.youtube.com/watch?v=FMKW3oa5g5g
youtube_url: https://www.youtube.com/watch?v=FMKW3oa5g5g
tags: []
topics: ["Security, safety & red teaming"]
transcript: false
---

# Gone in 60 Minutes: Effectively Close... Ben Hirschberg, ARMO & Dr. Constanze Roedig, fusioncore.ai

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=FMKW3oa5g5g) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Gone in 60 Minutes: Effectively Close the Exploitable Window with Detection as Code - Ben Hirschberg, ARMO & Dr. Constanze Roedig, fusioncore.ai

Platform teams have shift-left covered: scanners on every PR, admission control on every deploy, SBOM+VEXs on every image. Then a high-severity CVE drops with "patch coming soon," and all of it goes quiet for days while a known-exploitable workload sits in production. This is the most uncomfortable corner of day-2 on Kubernetes, and most teams have no declarative answer for it.

We'll show how Kubescape, the CNCF incubating project for Kubernetes security, makes runtime detection a Kubernetes resource: a Rule CRD you review in a PR, version in Git, deploy via Argo or Flux, and roll back like any other manifest. Using the TeamPCP Trivy compromise as an example, we'll cover what the eBPF sensor sees, how to turn an advisory/IoC into a Rule CRD live on stage, how SBOB profiles keep the signal trustworthy, and a CI/CD workflow that gets from "CVE published" to "rule deployed" in under an hour. For platform engineers, SREs, app developers, and security teams alike.
