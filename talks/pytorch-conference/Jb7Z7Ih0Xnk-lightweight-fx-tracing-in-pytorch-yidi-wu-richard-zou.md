---
id: Jb7Z7Ih0Xnk
title: "Lightweight FX Tracing in PyTorch - Yidi Wu & Richard Zou"
slug: lightweight-fx-tracing-in-pytorch-yidi-wu-richard-zou
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yidi Wu", "Richard Zou"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:43:26Z
video_id: Jb7Z7Ih0Xnk
url: https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk
youtube_url: https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk
tags: []
topics: ["Evals, observability & reliability", "Training, fine-tuning & model building"]
transcript: false
---

# Lightweight FX Tracing in PyTorch - Yidi Wu & Richard Zou

**Yidi Wu, Richard Zou**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightweight FX Tracing in PyTorch - Yidi Wu & Richard Zou

Dynamo is the frontend for torch.compile. It captures graphs by tracing Python bytecode execution, allowing it to handle arbitrary PyTorch models by falling back to graph breaks when it encounters unsupported behavior. This flexibility is useful to support a multitude of PyTorch models, but we’ve received feedback that Dynamo is too heavy for use cases where users require a full graph.
In this talk, we present a lightweight FX tracer based on make_fx. Instead of trying to capture the full semantics of Python, this tracer targets functionally pure PyTorch code. In exchange for that restriction, it is much simpler than Dynamo and provides a more learnable programming model, inspired by JAX-style tracing.
You’ll learn how the lightweight tracer API works, what guarantees it provides, how it differs from Dynamo, and how it interacts with other APIs.
