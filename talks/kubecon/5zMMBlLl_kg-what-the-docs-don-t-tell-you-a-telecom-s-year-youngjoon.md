---
id: 5zMMBlLl_kg
title: "What the Docs Don't Tell You: A Telecom's Year... YoungJoon Jeong, AWS & Seol Heo, LG Uplus Corp."
slug: what-the-docs-don-t-tell-you-a-telecom-s-year-youngjoon
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T20:13:15Z
video_id: 5zMMBlLl_kg
url: https://www.youtube.com/watch?v=5zMMBlLl_kg
youtube_url: https://www.youtube.com/watch?v=5zMMBlLl_kg
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra", "Science, healthcare & applied ML"]
transcript: false
---

# What the Docs Don't Tell You: A Telecom's Year... YoungJoon Jeong, AWS & Seol Heo, LG Uplus Corp.

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=5zMMBlLl_kg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

What the Docs Don't Tell You: A Telecom's Year Operating Cache-Aware LLM Inference on Kubernetes - YoungJoon Jeong, AWS & Seol Heo, LG Uplus Corp.

The maintainer talks tell you how cache-aware inference routing works. This talk tells you what happens after you adopt it and run a dozen live services on it for a year.

A Korean telecom moved from a single RAG pipeline to production agents on Kubernetes, adopting the Gateway API Inference Extension and llm-d for KV-cache-aware routing. The architecture worked in the demo. Production was a different teacher: cache-hit cliffs under real traffic, a small-versus-large model cascade whose economics only appeared at scale, and the realization that promoting a routing policy needs the same evaluation gate as promoting a model.

We share the failure modes the docs omit, the small/large cascade cost numbers, the measured 40-50% time-to-first-token reduction on cache hits, how we wired evaluation into routing-policy promotion, and the operational signals that actually predicted trouble.
