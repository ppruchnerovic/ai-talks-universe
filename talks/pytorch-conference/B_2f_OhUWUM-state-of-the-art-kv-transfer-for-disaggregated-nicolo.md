---
id: B_2f_OhUWUM
title: "State-of-the-Art KV Transfer for Disaggregated... - Nicolò Lucchesi, Sunita Nadampalli & Zhanqiu Hu"
slug: state-of-the-art-kv-transfer-for-disaggregated-nicolo
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Nicolò Lucchesi"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-11-12T15:40:40Z
video_id: B_2f_OhUWUM
url: https://www.youtube.com/watch?v=B_2f_OhUWUM
youtube_url: https://www.youtube.com/watch?v=B_2f_OhUWUM
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# State-of-the-Art KV Transfer for Disaggregated... - Nicolò Lucchesi, Sunita Nadampalli & Zhanqiu Hu

**Nicolò Lucchesi**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=B_2f_OhUWUM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

State-of-the-Art KV Transfer for Disaggregated LLM Serving in vLLM - Nicolò Lucchesi, Sunita Nadampalli & Zhanqiu Hu

As LLM deployments scale, disaggregated P/D serving is emerging as a key architecture by separating compute-bound prefill from memory bandwidth-sensitive decode. An efficient KV cache transfer layer is critical to preserve disaggregation's benefits, and a flexible interface is necessary to generalize across models and heterogeneous hardware such as NVIDIA GPUs and AWS Trainium.
Agentic workloads with multi-turn conversations require state to flow bidirectionally between P and D, while production systems must remain resilient to failures and traffic spikes.
Hybrid models such as Nemotron, Qwen3.5 and DeepSeek-V4 interleave attention layers or combine KV compression and sparse sliding-window, producing diverse cache layouts and sharding semantics that interact with optimizations like prefix caching and CPU offloading.
We present developments in vLLM's disaggregated serving stack that address these challenges, including hybrid model transfer with heterogeneous TP, bidirectional KV transfer, KV Push connector, and KV cache leases for reliability. KV Push improves responsiveness by reducing TTFT, while on Nemotron disaggregated P/D Pareto-dominates co-located across concurrency levels.
