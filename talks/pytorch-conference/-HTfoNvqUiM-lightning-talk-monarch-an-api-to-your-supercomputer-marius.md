---
id: -HTfoNvqUiM
title: "Lightning Talk: Monarch: An API To Your Supercomputer - Marius Eriksen, Meta"
slug: lightning-talk-monarch-an-api-to-your-supercomputer-marius
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Marius Eriksen"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-04-20T20:21:00Z
video_id: -HTfoNvqUiM
url: https://www.youtube.com/watch?v=-HTfoNvqUiM
youtube_url: https://www.youtube.com/watch?v=-HTfoNvqUiM
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Lightning Talk: Monarch: An API To Your Supercomputer - Marius Eriksen, Meta

**Marius Eriksen**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=-HTfoNvqUiM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightning Talk: Monarch: An API To Your Supercomputer - Marius Eriksen, Meta

The training systems driving today’s most advanced AIs are distributed, dynamic, and complex. Pre-training relies on layered parallelism and careful fault isolation. Post-training RL spans thousands of GPUs while coordinating verifiers, compilers, and code execution.

Systems complexity pulls focus away from the core algorithms: developers are forced to assemble systems from schedulers, RPC stacks, container orchestrators, observability tooling, service discovery, and app frameworks just to begin work.

Monarch is a distributed programming framework for PyTorch that makes the cluster programmable through a single-program Python API. It exposes the supercomputer as a coherent, directly controllable system—bringing the experience of local development to large-scale training; handling fault tolerance, orchestration, tooling integration, etc.

In this talk, we will demonstrate how Monarch enables developers to focus on training logic rather than glue, extend systems easily, and supervise and debug distributed systems through a unified programming interface.

Attendees will leave with a clear model for building robust, scalable and customizable distributed PyTorch systems using Monarch.
