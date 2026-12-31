---
id: UWnbxH4rk_Y
title: "Native Tiered KV Cache Offloading in vLLM: From Storage Offloading to Disaggregated... - Or Ozeri"
slug: native-tiered-kv-cache-offloading-in-vllm-from-storage
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Or Ozeri"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:40:18Z
video_id: UWnbxH4rk_Y
url: https://www.youtube.com/watch?v=UWnbxH4rk_Y
youtube_url: https://www.youtube.com/watch?v=UWnbxH4rk_Y
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Native Tiered KV Cache Offloading in vLLM: From Storage Offloading to Disaggregated... - Or Ozeri

**Or Ozeri**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=UWnbxH4rk_Y) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Native Tiered KV Cache Offloading in vLLM: From Storage Offloading to Disaggregated Serving - Or Ozeri

As LLM applications shift toward long-lived agentic sessions, KV cache management becomes a critical scaling challenge. Sessions may remain idle for hours or days before a follow-up task arrives, yet their KV cache must be preserved. Offloading to cheaper storage tiers is essential to support more concurrent sessions cost-effectively. Beyond offloading, moving KV cache between instances enables load balancing and disaggregated prefill/decode.

We present vLLM's native tiered KV cache offloading framework, newly integrated upstream with no external dependencies. The key insight is routing all transfers through CPU memory as a universal transport hub, which yields multiple benefits: (1) minimal GPU overhead—each GPU performs only a simple copy to host memory; (2) consolidated I/O from a single CPU buffer rather than scattered across HBM devices; (3) hardware-agnostic design requiring no specialized transfer APIs; and (4) independence from KV cache memory layout, which varies across hardware, attention backends, parallelism schemes, and model architectures.

Join this talk to learn how to deploy, configure, and extend the framework for your own infrastructure.
