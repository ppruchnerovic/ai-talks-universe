---
id: zrqy2rulX4M
title: "The Seams Are the Trap: Agent Fleets from CNCF Parts... Aleksander Slominski & Mariusz Sabath, IBM"
slug: the-seams-are-the-trap-agent-fleets-from-cncf-parts
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 27
published_at: 2026-11-20T20:03:00Z
video_id: zrqy2rulX4M
url: https://www.youtube.com/watch?v=zrqy2rulX4M
youtube_url: https://www.youtube.com/watch?v=zrqy2rulX4M
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# The Seams Are the Trap: Agent Fleets from CNCF Parts... Aleksander Slominski & Mariusz Sabath, IBM

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=zrqy2rulX4M) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

The Seams Are the Trap: Agent Fleets from CNCF Parts You Already Have - Aleksander Slominski & Mariusz Sabath, IBM

Every vendor is shipping an agent platform. You probably don't need one — what you need to know is how to compose the CNCF projects you already are running to get headless agents running safely in your clusters.

We identify challenges: cold-start identity gap (the agent egresses before SPIRE issues an SVID), trust-scope drift (egress allowlist decided at deploy, stale by wake), unverified delivery (the event broker hands off events before signature check), and unbound audit (completion not chained back to the signed wake).

We'll walk through one reference pattern: KEDA scaling deployments from queue depth, signed CloudEvents (SPIFFE source + JWS) as the wake contract, sidecar policy reading SVIDs at runtime, and the event broker log as tamper-evident audit. In live demo we show: zero agent replicas - signed task event to agent wake - blocked egress on a wrong-scope call - completion bound to the wake event - scale to zero when agents are idle.
