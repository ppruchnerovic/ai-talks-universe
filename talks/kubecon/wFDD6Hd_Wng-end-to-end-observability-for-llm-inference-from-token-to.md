---
id: wFDD6Hd_Wng
title: "End-to-End Observability for LLM Inference: From Token To GPU - Jared Tan, Murphy Chen & Nicole Li"
slug: end-to-end-observability-for-llm-inference-from-token-to
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Jared Tan"]
channel: "PyTorch Foundation"
duration_min: 32
published_at: 2026-09-24T20:34:22Z
video_id: wFDD6Hd_Wng
url: https://www.youtube.com/watch?v=wFDD6Hd_Wng
youtube_url: https://www.youtube.com/watch?v=wFDD6Hd_Wng
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# End-to-End Observability for LLM Inference: From Token To GPU - Jared Tan, Murphy Chen & Nicole Li

**Jared Tan**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `32 min`

[Watch the recording](https://www.youtube.com/watch?v=wFDD6Hd_Wng) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

LLM inference is becoming the most expensive—and hardest to observe—workload on cloud-native clusters. Unlike stateless microservices, responses are streamed over tens of seconds; performance depends on GPU utilization, KV cache, and continuous batching; and token-level metrics like TTFT, TPOT, and ITL break the classic RED/USE model. A typical Prometheus + Trace stack only tells you the request "succeeded"—not why it was slow, or which layer was slow.

This talk shares our production practice of end-to-end observability for LLM inference, spanning the ingress, Inference Gateway, inference engine (vLLM/SGLang), model runtime, and GPU hardware. We show how to unify metrics across layers, correlate traces through streaming requests, and standardize on the OpenTelemetry GenAI semantic conventions. Three real incidents—a P99 spike, a "busy-but-idle" GPU, and a KV cache OOM—demonstrate how this cuts time-to-resolve from hours to minutes, with a reusable open-source toolchain and configs.
