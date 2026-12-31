---
id: -K-WIJVoYpM
title: "Minting Your Own Tokens: The Server Side... Suraj Deshmukh, Coreweave & Nilekh Chaudhari, Microsoft"
slug: minting-your-own-tokens-the-server-side-suraj-deshmukh
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 88
published_at: 2026-11-20T20:04:35Z
video_id: -K-WIJVoYpM
url: https://www.youtube.com/watch?v=-K-WIJVoYpM
youtube_url: https://www.youtube.com/watch?v=-K-WIJVoYpM
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Minting Your Own Tokens: The Server Side... Suraj Deshmukh, Coreweave & Nilekh Chaudhari, Microsoft

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `88 min`

[Watch the recording](https://www.youtube.com/watch?v=-K-WIJVoYpM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Minting Your Own Tokens: The Server Side of the Token Economy - Suraj Deshmukh, Coreweave & Nilekh Chaudhari, Microsoft

You've used agentic apps, but have you deployed the models generating those tokens? Welcome to the server side!

For platform engineers and ML operators, deploying LLMs isn't just "running a container." It demands a new mental model: LLMs cache aggressively, scale by queue depth rather than traditional utilization, and require strict hardware topology awareness (GPUs aren't fungible!).

We'll tackle these challenges using vLLM. We'll start simple with a CPU deployment. Then, we'll climb the ladder: single-GPU, tensor-parallel within a node, and multi-node pipeline parallelism using LeaderWorkerSet. Finally, we'll demystify disaggregated prefill/decode.

You'll learn to read metrics that actually matter (like Time-to-First-Token) instead of acronym soup. End users need fast, private, cost-effective models; you'll leave ready to build the Kubernetes stack that delivers them!
