---
id: 601d-RtVDV8
title: "From Weeks to Overnight: Autonomous Day-0 Kernel Bring-Up with Agent... - Juan Muneton Gallego"
slug: from-weeks-to-overnight-autonomous-day-0-kernel-bring-up
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Juan Muneton Gallego"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:41:28Z
video_id: 601d-RtVDV8
url: https://www.youtube.com/watch?v=601d-RtVDV8
youtube_url: https://www.youtube.com/watch?v=601d-RtVDV8
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# From Weeks to Overnight: Autonomous Day-0 Kernel Bring-Up with Agent... - Juan Muneton Gallego

**Juan Muneton Gallego**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=601d-RtVDV8) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

From Weeks to Overnight: Autonomous Day-0 Kernel Bring-Up with Agent Pipelines - Juan Muneton Gallego

GPU kernel development for LLM inference is repetitive yet expert-dependent: profile, analyze bottlenecks, generate code, verify correctness, and iterate. When new hardware arrives, the entire cycle restarts across dozens of operators. General-purpose AI coding agents fail here due to domain knowledge gaps, context degradation over long sessions, and rabbit-hole behaviors where a single build error dominates attention. This talk presents a pipeline-driven autonomous system that encodes the kernel optimization loop as a deterministic workflow — Profile, Analyze, CodeGen, Verify, Fix, Benchmark, Evaluate — with specialized agents at each stage operating in isolated contexts. Hardware-specific optimization knowledge is selectively injected per stage, and a long-term memory captures what worked across runs, creating a flywheel where each optimized kernel improves the next. We demonstrate the system on real vLLM inference workloads, show how context isolation eliminates the rabbit-hole problem, and report kernel bring-up and optimization cycles reduced from weeks to overnight unattended runs.
