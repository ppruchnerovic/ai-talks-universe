---
id: u2yPkg2qz6c
title: "Unlocking the Full Potential of TorchDynamo: Accelerating, Comparing,... - Yi Pan & Stephanie Wang"
slug: unlocking-the-full-potential-of-torchdynamo-accelerating
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yi Pan", "Stephanie Wang"]
channel: "PyTorch Foundation"
duration_min: 28
published_at: 2026-11-12T15:43:50Z
video_id: u2yPkg2qz6c
url: https://www.youtube.com/watch?v=u2yPkg2qz6c
youtube_url: https://www.youtube.com/watch?v=u2yPkg2qz6c
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Unlocking the Full Potential of TorchDynamo: Accelerating, Comparing,... - Yi Pan & Stephanie Wang

**Yi Pan, Stephanie Wang**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=u2yPkg2qz6c) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Unlocking the Full Potential of TorchDynamo: Accelerating, Comparing, and Debugging ML Systems - Yi Pan & Stephanie Wang

TorchDynamo is widely recognized as the frontend of the torch.compile pipeline, yet its capacity to intercept and decouple computational graphs remains underutilized. In this talk, we present recent work from our research group that leverages it to solve critical bottlenecks across AI infrastructure through acceleration, differential comparison, and numerical debugging.

We begin by demonstrating how we use TorchDynamo to accelerate execution by cleanly decoupling logical model definition from physical execution. DynaFlow leverages this mechanism to transparently integrate intra-device parallelism into existing systems without invasive rewrites, and Piper targets flexible inter- and intra-device parallelism for complex strategies like DualPipe. Digging into the operator level, we introduce differential comparison in Magneton by leveraging the graph tracing ability. By automatically mapping equivalent operations across competing systems, Magneton identifies the superior implementation regarding latency or energy consumption. Finally, we extend the comparison to debug numerical correctness by capturing and comparing intermediate tensors at matched subgraph boundaries.
