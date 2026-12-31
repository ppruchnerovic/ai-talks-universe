---
id: ushrPNUz2Dc
title: "Beyond Shipping the Model: Making Inference Boringly Repeatable - Prithvi Raj, Mirantis"
slug: beyond-shipping-the-model-making-inference-boringly
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: ["Prithvi Raj"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 27
published_at: 2026-11-20T01:39:48Z
video_id: ushrPNUz2Dc
url: https://www.youtube.com/watch?v=ushrPNUz2Dc
youtube_url: https://www.youtube.com/watch?v=ushrPNUz2Dc
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond Shipping the Model: Making Inference Boringly Repeatable - Prithvi Raj, Mirantis

**Prithvi Raj**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=ushrPNUz2Dc) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Beyond Shipping the Model: Making Inference Boringly Repeatable - Prithvi Raj, Mirantis

Deploying a single model well is hard. Deploying hundreds, across mixed hardware, varying parametes, and competing inference engines, is a different problem entirely  and most teams are solving it wrong.

Today, every production inference deployment seems to require a specialist who deeply understands the GPU, the engine (vLLM, SGLang, TensorRT-LLM, Dynamo), and the model architecture itself.

Organizations cannot hire a performance engineer for every team that wants to serve a model.

This session reframes inference scaling as an abstraction problem, not a performance problem. We'll explore how a small group of specialists can encode their knowledge hardware profiles, engine selection logic, autotuning, deployment topology  into reusable platform primitives that the rest of the organization simply consumes.
The result: faster time-to-production, fewer trapped configs, lower TCO, and inference expertise that compounds across the org instead of bottlenecking on individuals.
