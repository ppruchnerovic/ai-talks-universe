---
id: eksnQqxu9Qk
title: "Extending Envoy for Secure, Scalable Connectivity - Basundhara Chakrabarty & Hong Sng, Databricks"
slug: extending-envoy-for-secure-scalable-connectivity-basundhara
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Basundhara Chakrabarty", "Hong Sng"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 11
published_at: 2026-11-20T20:12:06Z
video_id: eksnQqxu9Qk
url: https://www.youtube.com/watch?v=eksnQqxu9Qk
youtube_url: https://www.youtube.com/watch?v=eksnQqxu9Qk
tags: []
topics: ["Data engineering & MLOps", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Extending Envoy for Secure, Scalable Connectivity - Basundhara Chakrabarty & Hong Sng, Databricks

**Basundhara Chakrabarty, Hong Sng**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=eksnQqxu9Qk) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Extending Envoy for Secure, Scalable Connectivity - Basundhara Chakrabarty & Hong Sng, Databricks

As agentic workloads reshape networking, extensibility has become Envoyproxy’s superpower. Demand is growing for programmable, scalable data planes, with projects like agentgateway building new proxies to run custom, memory-safe logic. Envoy now meets this need with Dynamic Modules: in-process Rust extensions for custom data-plane logic.
This talk presents two production case studies at Databricks, where Envoy serves tens of millions of VMs daily at nearly a million QPS across a multi-cloud, multi-tenant fleet. A custom cluster: Envoy’s built-in cluster types cannot model connectivity to a massive, constantly churning fleet of per-tenant VMs. A Rust dynamic module discovers endpoints and selects upstreams per request, enabling secure routing. Replacing callout sidecars: Governance logic often runs in separate services reached over the network. Moving it in-process as a Rust module removes that hop, reducing latency, cost, and operational complexity.
