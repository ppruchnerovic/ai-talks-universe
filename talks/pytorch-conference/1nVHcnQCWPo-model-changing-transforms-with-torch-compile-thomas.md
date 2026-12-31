---
id: 1nVHcnQCWPo
title: "Model-Changing Transforms With Torch.compile - Thomas Viehmann, Lightning AI"
slug: model-changing-transforms-with-torch-compile-thomas
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Thomas Viehmann"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-04-20T20:21:41Z
video_id: 1nVHcnQCWPo
url: https://www.youtube.com/watch?v=1nVHcnQCWPo
youtube_url: https://www.youtube.com/watch?v=1nVHcnQCWPo
tags: []
topics: []
transcript: false
---

# Model-Changing Transforms With Torch.compile - Thomas Viehmann, Lightning AI

**Thomas Viehmann**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=1nVHcnQCWPo) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Model-Changing Transforms With Torch.compile - Thomas Viehmann, Lightning AI

torch.compile is the goto mechanism to increase performance of PyTorch models of all shapes and forms.

While it is widely understood how to change the computation by manipulating the FX trace representation, it becomes a much more general tool by also transforming model and input expectations (the guards):
This enables model-changing transformations like quantization and distributed without needing to adapt the model to it.

We take a deep dive into the torch.compile internals to see what's going on under the hood and how we can hook into the gears to enable distributed (starting from a single-GPU model) and quantization.
In this quest, marvel at the interplay between PyTorch's Python code, the Pyton interpreter and PyTorch's C++ code that enable the Dynamo frontend of torch.compile and then use a big hammer to use it in unexpected ways. Building on our experience with Lightning Thunder, an experimental compiler for PyTorch models, we propose a transform mechanism taking care of compute, model, and weights.
