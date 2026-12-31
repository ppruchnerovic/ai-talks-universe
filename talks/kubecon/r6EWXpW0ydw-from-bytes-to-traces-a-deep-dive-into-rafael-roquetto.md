---
id: r6EWXpW0ydw
title: "From Bytes to Traces: A Deep Dive into... Rafael Roquetto, Isovalent @ Cisco & Mike Dame, Odigos"
slug: from-bytes-to-traces-a-deep-dive-into-rafael-roquetto
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T20:13:24Z
video_id: r6EWXpW0ydw
url: https://www.youtube.com/watch?v=r6EWXpW0ydw
youtube_url: https://www.youtube.com/watch?v=r6EWXpW0ydw
tags: []
topics: ["Evals, observability & reliability"]
transcript: false
---

# From Bytes to Traces: A Deep Dive into... Rafael Roquetto, Isovalent @ Cisco & Mike Dame, Odigos

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=r6EWXpW0ydw) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From Bytes to Traces: A Deep Dive into OpenTelemetry eBPF Instrumentation Internals - Rafael Roquetto, Isovalent @ Cisco & Mike Dame, Odigos

Auto-instrumentation has long been a major topic in observability. eBPF introduced a new approach: instrumentation is no longer confined to userspace agents and technology-specific SDKs. By leveraging visibility from the Linux kernel, eBPF-based instrumentation can capture kernel and application runtime events and model them into traces, metrics, profiles, and service topology.
This talk takes a ground-up look at OpenTelemetry eBPF Instrumentation (OBI), following the path from eBPF programs at the Linux kernel level into the userspace pipeline where events are correlated, enriched, converted into OpenTelemetry data, and emitted. We will examine how OBI combines kprobes, uprobes, socket and cgroup instrumentation, runtime-specific instrumentation, process discovery, context propagation, and Kubernetes metadata enrichment.
This session is for engineers interested in how zero-code eBPF instrumentation works under the hood. Attendees will leave ready to debug, extend, or contribute.
