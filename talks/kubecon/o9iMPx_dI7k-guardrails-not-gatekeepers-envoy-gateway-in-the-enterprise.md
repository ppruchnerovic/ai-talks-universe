---
id: o9iMPx_dI7k
title: "Guardrails, Not Gatekeepers: Envoy Gateway in the Enterprise - Matthew Slater"
slug: guardrails-not-gatekeepers-envoy-gateway-in-the-enterprise
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Matthew Slater"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 13
published_at: 2026-11-20T20:12:06Z
video_id: o9iMPx_dI7k
url: https://www.youtube.com/watch?v=o9iMPx_dI7k
youtube_url: https://www.youtube.com/watch?v=o9iMPx_dI7k
tags: []
topics: ["Security, safety & red teaming"]
transcript: false
---

# Guardrails, Not Gatekeepers: Envoy Gateway in the Enterprise - Matthew Slater

**Matthew Slater**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=o9iMPx_dI7k) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Guardrails, Not Gatekeepers: Envoy Gateway in the Enterprise - Matthew Slater

Adopting Envoy Gateway is the easy part. Making it something thousands of application teams can safely use on day one is the hard part.
This talk walks through a six-month journey to bring Envoy Gateway into a large enterprise Kubernetes platform — from the architecture decision record that chose it, to the design choices that decided how much rope application teams actually get.
We’ll cover the central platform-engineering question: how much of the Gateway API surface do you expose, and how much do you constrain? Too many guardrails and teams route around you; too few and you’ve handed out privilege escalation as a self-service feature. We’ll look at how policy-restricted CRDs, an approved baseline configuration and ready-made example configs turned a steep Gateway API learning curve into a paved road.
We’ll also get specific about the constraints that don’t appear in any Getting Started guide: exposing Envoy when your environment won’t let you provision cloud load balancers on demand, and integrating with an identity provider that doesn’t behave like the spec says it should.
If you’re planning an Ingress-to-Gateway-API migration in an environment with real rules, this is the map.
