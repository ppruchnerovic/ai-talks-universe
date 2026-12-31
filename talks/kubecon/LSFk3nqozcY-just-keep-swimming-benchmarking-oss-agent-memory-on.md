---
id: LSFk3nqozcY
title: "Just Keep Swimming: Benchmarking OSS Agent Memory on Kubernetes with... Henrik Rexed, Dynatrace"
slug: just-keep-swimming-benchmarking-oss-agent-memory-on
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:10:36Z
video_id: LSFk3nqozcY
url: https://www.youtube.com/watch?v=LSFk3nqozcY
youtube_url: https://www.youtube.com/watch?v=LSFk3nqozcY
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# Just Keep Swimming: Benchmarking OSS Agent Memory on Kubernetes with... Henrik Rexed, Dynatrace

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=LSFk3nqozcY) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Just Keep Swimming: Benchmarking OSS Agent Memory on Kubernetes with OpenTelemetry - Henrik Rexed, Dynatrace

Your AI agent is Dory. Every conversation it wakes up unable to remember a thing , so you, Marlin, re-explain everything every turn. Four open-source memory systems promise to fix that: Cognee, MemOS, Honcho, and MemPalace. But which architecture actually pays off in tokens, dollars, and resolved tasks?
This talk runs two experiments. First, we benchmark all four backends head-to-head on a single Kubernetes substrate , same harness, same workloads, same OpenTelemetry Collector and rank them by token efficiency, cost per resolved task, and recall under contradiction.
Then we test the question most teams haven't asked: is running an agent with memory worth it at all? We measure two real OSS agent frameworks , kagent (CNCF Sandbox) and sympozium with their built-in memory turned on, then turned off. Real workloads, real numbers.
None of the four backends ships first-party OTel today; the Helm chart, OTel pipeline, and upstream PRs are how we close that gap for the ecosystem.
