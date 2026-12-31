---
id: 6tjus8KghOU
title: "Building and Maintaining Production-Ready SDKs with LLMs - Ender Demirkaya & Shijie Sheng"
slug: building-and-maintaining-production-ready-sdks-with-llms
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Ender Demirkaya", "Shijie Sheng"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T01:43:28Z
video_id: 6tjus8KghOU
url: https://www.youtube.com/watch?v=6tjus8KghOU
youtube_url: https://www.youtube.com/watch?v=6tjus8KghOU
tags: []
topics: []
transcript: false
---

# Building and Maintaining Production-Ready SDKs with LLMs - Ender Demirkaya & Shijie Sheng

**Ender Demirkaya, Shijie Sheng**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=6tjus8KghOU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Building and Maintaining Production-Ready SDKs with LLMs - Ender Demirkaya, Uber Technologies & Shijie Sheng, Uber

Building and maintaining SDKs across multiple programming languages is a significant challenge for platform teams. APIs must remain consistent while still embracing each language's idioms, tooling, and developer expectations. After the first release, keeping multiple implementations  in sync still stays as a large effort.

Over the past two years, the Cadence community has explored how LLMs can automate much of this process and developed a pipeline that maps an existing source SDK into a language-agnostic representation, enriches it with semantic metadata, applies language-specific transformation rules, and generates production-ready SDKs for target languages. Most of this workflow runs locally and can produce a new SDK in a matter of hours.

In this session, we'll walk through the architecture behind this system, discuss the challenges we encountered, and share lessons learned from applying LLMs to real-world SDK generation.
