---
id: cTfc4RD_4tE
title: "Designing for Operability: Catching Performance Gaps Before Scale"
slug: designing-for-operability-catching-performance-gaps-before
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 20
published_at: 2026-12-14T10:43:44Z
video_id: cTfc4RD_4tE
url: https://www.youtube.com/watch?v=cTfc4RD_4tE
youtube_url: https://www.youtube.com/watch?v=cTfc4RD_4tE
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "advisor / consultant", "amazon api gateway", "amazon bedrock", "amazon cognito", "architecture", "artificial intelligence", "com345", "data engineer", "generative ai", "innovation & transformation", "it professional", "jofia jose prakash", "re:invent 2026", "well-architected framework"]
topics: ["Data engineering & MLOps", "Inference, serving & GPU infra"]
transcript: false
---

# Designing for Operability: Catching Performance Gaps Before Scale

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `20 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#advisor / consultant` `#amazon api gateway` `#amazon bedrock` `#amazon cognito` `#architecture` `#artificial intelligence` `#com345` `#data engineer` `#generative ai` `#innovation & transformation` `#it professional` `#jofia jose prakash` `#re:invent 2026` `#well-architected framework`

[Watch the recording](https://www.youtube.com/watch?v=cTfc4RD_4tE) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

A training workload had plenty of GPU capacity, yet utilization remained low and training time kept increasing. The GPUs were healthy. The real bottleneck was upstream: the data pipeline could not feed them fast enough, leaving expensive accelerators waiting for work.

This talk walks through how we traced that utilization gap, found where throughput was being lost, and identified the signals that could have exposed the problem earlier. Through this production experience, we’ll look at what it means to design for operability before scale, when performance, utilization, and cost problems are still easier to fix.
