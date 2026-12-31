---
id: ymeD7ggFDWs
title: "From Fine-Tuning to Production: Scaling... Ashok Chandrasekar, Google & Navjot Singh, Shopify"
slug: from-fine-tuning-to-production-scaling-ashok-chandrasekar
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T19:59:40Z
video_id: ymeD7ggFDWs
url: https://www.youtube.com/watch?v=ymeD7ggFDWs
youtube_url: https://www.youtube.com/watch?v=ymeD7ggFDWs
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# From Fine-Tuning to Production: Scaling... Ashok Chandrasekar, Google & Navjot Singh, Shopify

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=ymeD7ggFDWs) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

From Fine-Tuning to Production: Scaling Agentic AI at Shopify via Inference Perf - Ashok Chandrasekar, Google & Navjot Singh, Shopify

Moving agentic AI into production requires more than just additional compute; it necessitates a data-driven approach to capacity planning and performance tuning. At Shopify, we deploy fine-tuned open models with 250k token context windows to power complex, long-form multi-turn agentic conversations for products like Pulse and our GraphQL sub-agent. Serving these models at scale requires precise benchmarking to navigate the trade-offs between latency, throughput, and GPU parallelism.

In this talk, we demonstrate how Kubernetes Inference Perf serves as the engine for Shopify's agentic benchmarking workflow. We will share a reusable blueprint for load-testing fine-tuned models under realistic workloads, right-sizing GPU capacity, and translating performance data into production-ready deployments. Attendees will leave with a reproducible framework for benchmarking and deploying their own open-models, ensuring predictable performance for the next generation of agentic applications.
