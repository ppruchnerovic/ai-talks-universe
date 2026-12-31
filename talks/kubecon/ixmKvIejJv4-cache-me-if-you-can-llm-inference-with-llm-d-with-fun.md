---
id: ixmKvIejJv4
title: "Cache Me If You Can: LLM Inference with llm-d (with fun drawings) - Alexa Griffith, Red Hat"
slug: cache-me-if-you-can-llm-inference-with-llm-d-with-fun
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Alexa Griffith"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 26
published_at: 2026-11-20T20:04:25Z
video_id: ixmKvIejJv4
url: https://www.youtube.com/watch?v=ixmKvIejJv4
youtube_url: https://www.youtube.com/watch?v=ixmKvIejJv4
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Cache Me If You Can: LLM Inference with llm-d (with fun drawings) - Alexa Griffith, Red Hat

**Alexa Griffith**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=ixmKvIejJv4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Cache Me If You Can: LLM Inference with llm-d (with fun drawings) - Alexa Griffith, Red Hat

Step one: get the model running. Step two: realize that was the easy part.

Once you're in production and start to scale, you're suddenly thinking about cost, efficiency, and why adding a second replica didn't help as much as you hoped. Requests route naively, missing the cache. GPU time adds up fast, and your costs reflect it. Whether you're running a multi-GPU model or scaling out to handle more traffic, you're probably leaving performance and cost savings on the table.

llm-d, a CNCF sandbox project, was built to solve these problems with efficient, cost-aware LLM inference on Kubernetes through features like disaggregated prefill/decode, prefix cache-aware routing, and flow control.

From an engineer who's spent years in inference infrastructure and is now digging into llm-d, we'll walk through each feature practically: what it is, why it matters, and when an optimization is right for your setup. Expect real explanations, honest tradeoffs, and as always, fun drawings.
