---
id: yJ7i1K488lg
title: "Securing the Agentic Future: Distributing... Chenyu Zhang, VMware by Broadcom & Yan Wang, Broadcom"
slug: securing-the-agentic-future-distributing-chenyu-zhang
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:03:00Z
video_id: yJ7i1K488lg
url: https://www.youtube.com/watch?v=yJ7i1K488lg
youtube_url: https://www.youtube.com/watch?v=yJ7i1K488lg
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Securing the Agentic Future: Distributing... Chenyu Zhang, VMware by Broadcom & Yan Wang, Broadcom

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=yJ7i1K488lg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Securing the Agentic Future: Distributing LLM Weights and Sandboxed AI Agents via Harbor - Chenyu Zhang, VMware by Broadcom & Yan Wang, Broadcom

Autonomous AI Agents running untrusted, dynamic code on Kubernetes require strict sandboxing (e.g., Kata, gVisor) to guarantee tenant isolation. However, platform engineers face two massive production hurdles: securely verifying unvetted Agent images and distributing multi-gigabyte LLM weights to isolated sandboxes under tight latency constraints.
This session explores how Harbor (CNCF Graduated) scales beyond standard containers to become a secure distribution hub for AI infrastructure. We will dive deep into:

1. Models as OCI Artifacts: Storing and versioning massive LLM weights alongside Agent images natively in Harbor.
2. AI Supply Chain Trust: Leveraging Harbor’s scanning and cryptographic signing (Cosign/Notation) to ensure only verified models execute within sandboxes.
3. Latency Optimization: Utilizing proxy caching and lazy-loading to slash sandbox startup times.
Attendees will walk away with a production-ready blueprint for a secure, high-performance AI platform on K8s.
