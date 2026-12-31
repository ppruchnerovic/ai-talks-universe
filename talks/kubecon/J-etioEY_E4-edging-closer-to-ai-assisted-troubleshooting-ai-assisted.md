---
id: J-etioEY_E4
title: "Edging Closer to AI Assisted Troubleshooting - AI Assisted Dashboard Analy... Vijay Samuel & Jing Hu"
slug: edging-closer-to-ai-assisted-troubleshooting-ai-assisted
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T20:06:05Z
video_id: J-etioEY_E4
url: https://www.youtube.com/watch?v=J-etioEY_E4
youtube_url: https://www.youtube.com/watch?v=J-etioEY_E4
tags: []
topics: ["Classic ML & data science"]
transcript: false
---

# Edging Closer to AI Assisted Troubleshooting - AI Assisted Dashboard Analy... Vijay Samuel & Jing Hu

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=J-etioEY_E4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Edging Closer to AI Assisted Troubleshooting - AI Assisted Dashboard Analysis - Vijay Samuel & Jing Hu, eBay

In past Kubecons, we have spoken about AI assisted explainers as a strategy to explain telemetry pillars such as traces and logs. Over the last year, we at eBay have worked towards furthering triage by explaining telemetry and reasoning on top of it. To be able to make troubleshooting with AI more promising, we have indexed on dashboards.

Why dashboards? Dashboards contain relevant signals grouped together, they have descriptions and they are battle tested across debugging incidents and day to day operational analysis. Having the right signals to analyze is half the battle. The rest?

* subagents that handle each telemetry pillar
* careful engineering of what is done programmatically and what is "reasoned" by LLMs
* tying multiple findings into hypothesis and root causes

This talk, describes how we built AI assisted dashboard analyzers on top of data sitting in Prometheus and ClickHouse. Does this mean that AI can do it all? Not yet, but we are edging closer and closer.
