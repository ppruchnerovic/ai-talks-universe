---
id: zKWEcBxN1BA
title: "How We Secured AI Agents on Amazon EKS: A Defense-in-Depth Story"
slug: how-we-secured-ai-agents-on-amazon-eks-a-defense-in-depth
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 code talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 58
published_at: 2026-12-15T09:19:43Z
video_id: zKWEcBxN1BA
url: https://www.youtube.com/watch?v=zKWEcBxN1BA
youtube_url: https://www.youtube.com/watch?v=zKWEcBxN1BA
tags: ["#amazon", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "cloud security specialist", "con348", "containers", "devops engineer", "it administrator", "lukonde mwila", "rodrigo bersa", "security & identity"]
topics: ["Agents & orchestration", "Science, healthcare & applied ML", "Security, safety & red teaming"]
transcript: false
---

# How We Secured AI Agents on Amazon EKS: A Defense-in-Depth Story

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 code talks` · `2026` · `58 min`

`##amazon` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#cloud security specialist` `#con348` `#containers` `#devops engineer` `#it administrator` `#lukonde mwila` `#rodrigo bersa` `#security & identity`

[Watch the recording](https://www.youtube.com/watch?v=zKWEcBxN1BA) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

AI agents that run model-generated code are the workloads we trust the least, running with the most access. In this code-first session, we start with a single agent pod on Amazon EKS and ask the uncomfortable question: what can it actually reach, and can it prove who it is? From there we trace how EKS security evolved — each layer born when a previous assumption broke — and then rebuild that exposed pod live, one layer at a time: per-pod workload identity, admin and DNS network policies, and private certificate trust. By the end you'll watch a real exfiltration attempt get denied at every layer, and leave knowing how to make no single control load-bearing.
