---
id: hfCqnfdw1yk
title: "Compute, Latency, and Safety: Architecting Stateful Guardrails for Multi-Agent... - Purva Chiniya"
slug: compute-latency-and-safety-architecting-stateful-guardrails
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Purva Chiniya"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:40:18Z
video_id: hfCqnfdw1yk
url: https://www.youtube.com/watch?v=hfCqnfdw1yk
youtube_url: https://www.youtube.com/watch?v=hfCqnfdw1yk
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Security, safety & red teaming", "Training, fine-tuning & model building"]
transcript: false
---

# Compute, Latency, and Safety: Architecting Stateful Guardrails for Multi-Agent... - Purva Chiniya

**Purva Chiniya**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=hfCqnfdw1yk) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Compute, Latency, and Safety: Architecting Stateful Guardrails for Multi-Agent Workflows - Purva Chiniya

Deploying a single LLM is a solved infrastructure problem. Deploying a multi-agent system where autonomous nodes pass state, execute external tools, and orchestrate complex workflows introduces a massive architectural bottleneck: How do you secure inter-agent handoffs without destroying real-time throughput?

In production environments serving millions of users, standard security checks fail to catch "indirect orchestration exploits" (where untrusted data corrupts downstream agent privileges). But evaluating every single state change with a massive frontier model is computationally impossible and financially ruinous.

This session breaks down the MLOps infrastructure required to secure multi-agent architectures at enterprise scale. Drawing from the development of open-source evaluation frameworks like SecRepoBench, we will detail how to build continuous, stateful red-teaming pipelines. Attendees will learn how to deploy specialized, low-latency Small Language Models (SLMs) as deterministic orchestration guardrails, routing cross-agent payloads through high-speed evaluation checks that catch prompt injection and operational drift without bottlenecking the entire system.
