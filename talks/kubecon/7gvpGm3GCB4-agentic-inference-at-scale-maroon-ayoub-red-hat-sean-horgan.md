---
id: 7gvpGm3GCB4
title: "Agentic Inference at Scale - Maroon Ayoub, Red Hat & Sean Horgan, Google"
slug: agentic-inference-at-scale-maroon-ayoub-red-hat-sean-horgan
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Maroon Ayoub"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 19
published_at: 2026-11-20T19:59:43Z
video_id: 7gvpGm3GCB4
url: https://www.youtube.com/watch?v=7gvpGm3GCB4
youtube_url: https://www.youtube.com/watch?v=7gvpGm3GCB4
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Agentic Inference at Scale - Maroon Ayoub, Red Hat & Sean Horgan, Google

**Maroon Ayoub**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=7gvpGm3GCB4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Agentic Inference at Scale - Maroon Ayoub, Red Hat & Sean Horgan, Google

Agents are fast becoming the dominant LLM workload, and they serve nothing like a chatbot. An agent is a long-horizon loop: deep multi-turn sessions over large, growing context, with tool-call pauses in between. Most of what the model does each turn is re-read a huge, largely unchanged history — mostly reading, not generating. That flips the economics: cache hit rate, not raw compute, sets throughput, and the right thing to optimize is the session, not the request. This session shows how llm-d treats agentic inference as a first-class workload, composing its well-lit paths into one stack: routing that finds and reuses a session's context instead of recomputing, KV cache offloading and sharing that keep context alive across idle tool pauses, and disaggregated serving that keeps heavy context processing from stalling generation. We ground it in real workloads, and share where the Agentic Inference SIG is driving next — toward session-graph orchestration and zero-recompute state reuse.
