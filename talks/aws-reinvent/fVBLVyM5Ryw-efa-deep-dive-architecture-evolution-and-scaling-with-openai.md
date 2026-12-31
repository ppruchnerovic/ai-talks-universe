---
id: fVBLVyM5Ryw
title: "EFA deep dive: Architecture, evolution, and scaling with OpenAI"
slug: efa-deep-dive-architecture-evolution-and-scaling-with-openai
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 breakouts"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 61
published_at: 2026-12-13T09:43:38Z
video_id: fVBLVyM5Ryw
url: https://www.youtube.com/watch?v=fVBLVyM5Ryw
youtube_url: https://www.youtube.com/watch?v=fVBLVyM5Ryw
tags: ["#amazon", "#aws", "#awsreinvent", "#awsreinvent2026", "400 – expert", "amazon vpc", "architecture", "aws trainium", "brian barrett", "developer / engineer", "generative ai", "global infrastructure", "it professional", "john pangle", "machine learning", "net407", "networking & content delivery", "solution / systems architect", "sujith katakam"]
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# EFA deep dive: Architecture, evolution, and scaling with OpenAI

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 breakouts` · `2026` · `61 min`

`##amazon` `##aws` `##awsreinvent` `##awsreinvent2026` `#400 – expert` `#amazon vpc` `#architecture` `#aws trainium` `#brian barrett` `#developer / engineer` `#generative ai` `#global infrastructure` `#it professional` `#john pangle` `#machine learning` `#net407` `#networking & content delivery` `#solution / systems architect` `#sujith katakam`

[Watch the recording](https://www.youtube.com/watch?v=fVBLVyM5Ryw) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

We built EFA to deliver multi-tenant, elastic, high-performance networking with portability across every instance type and accelerator through Libfabric. The architecture that followed, such as multipath packet spraying, out-of-order delivery, and encryption of every byte in transit, has scaled from HPC workloads to the backbone of today's largest AI training clusters. Now it's evolving again to support disaggregated inference and expert parallelism. OpenAI joins to share how they adapted their production inference stack to EFA on EC2 UltraServers, covering Reliable Datagram semantics for GPU-to-GPU collectives, NCCL tuning, and topology-aware communication patterns that unlock new performance.
