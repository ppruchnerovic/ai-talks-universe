---
id: IfzWr7ZedXY
title: "Introducing Agent Substrate: Scaling Thousands of Stateful AI Agents on... - Alex Van Boxel"
slug: introducing-agent-substrate-scaling-thousands-of-stateful
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Alex Van Boxel"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 26
published_at: 2026-11-20T01:43:28Z
video_id: IfzWr7ZedXY
url: https://www.youtube.com/watch?v=IfzWr7ZedXY
youtube_url: https://www.youtube.com/watch?v=IfzWr7ZedXY
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Introducing Agent Substrate: Scaling Thousands of Stateful AI Agents on... - Alex Van Boxel

**Alex Van Boxel**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=IfzWr7ZedXY) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Introducing Agent Substrate: Scaling Thousands of Stateful AI Agents on Kubernetes without the Waste - Alex Van Boxel, Collibra

As we're shifting toward more and more long-running, stateful autonomous agents everywhere, traditional infrastructure models struggle to keep pace. Most of those agents are mostly idle, waiting for LLMs or even other agents to return. If you need to keep running those workloads, you end up with an overprovisioned cluster.

This presentation introduces Agent Substrate (https://github.com/agent-substrate/substrate), an open-source, framework-agnostic system built to scale agentic workloads efficiently on Kubernetes. Agent Substrate maps a large pool of stateful "actors" onto a significantly smaller pool of active "worker" Pods, achieving high-density multiplexing (30x+ oversubscription) via rapid session teleportation - leveraging kernel-level gVisor checkpoints to suspend and resume running process memory and filesystem state in under a second.

We'll explore the core architecture, including the automated lifecycle controller, routing layers, and node-level snapshotting mechanics.
