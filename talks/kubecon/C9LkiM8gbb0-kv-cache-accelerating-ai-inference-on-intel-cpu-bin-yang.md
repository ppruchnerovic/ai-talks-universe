---
id: C9LkiM8gbb0
title: "KV Cache: Accelerating AI Inference on Intel CPU - Bin Yang, Intel"
slug: kv-cache-accelerating-ai-inference-on-intel-cpu-bin-yang
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Bin Yang"]
channel: "PyTorch Foundation"
duration_min: 15
published_at: 2026-09-24T20:34:59Z
video_id: C9LkiM8gbb0
url: https://www.youtube.com/watch?v=C9LkiM8gbb0
youtube_url: https://www.youtube.com/watch?v=C9LkiM8gbb0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# KV Cache: Accelerating AI Inference on Intel CPU - Bin Yang, Intel

**Bin Yang**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=C9LkiM8gbb0) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Serving LLM is bottlenecked by one scarce resource: HBM. The KV Cache grows with every token and every concurrent request, capping context length, throughput, and ultimately the number of users a cluster can serve. Teams respond by buying more GPUs —paying for compute they don't need just to get the HBM they do.

This talk introduces KVShrink, an approach that treats the KV cache as a tiered, compressible asset instead of a fixed HBM cost. KVShrink offloads the KV cache out of HBM into DDR/Storage and compresses it with Intel QAT hardware accelerator - retaining cache that would otherwise be evicted so it can be reused across requests. Higher hit rates mean the GPU skips redundant re-computation, cutting TTFT latency, improving the user experience, and sustaining far higher concurrency.

In order to facilitate networking and business relationships at the event, you may choose to visit a third party’s booth or access sponsored content. You are never required to visit third party booths or to access sponsored content. When visiting a booth or participating in sponsored activities, the third party will receive some of your registration data. This data includes your first name, last name, title, company, address, email, standard demographics questions (i.e. job function, industry), and details about the sponsored content or resources you interacted with. If you choose to interact with a booth or access sponsored content, you are explicitly consenting to receipt and use of such data by the third-party recipients, which will be subject to their own privacy policies.
