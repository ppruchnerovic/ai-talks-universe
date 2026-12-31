---
id: IojVo90wG7o
title: "Enabling State-of-the-art Asynchronous Execution in Torch.compile With CUDA Streams - Michael Lazos"
slug: enabling-state-of-the-art-asynchronous-execution-in-torch
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Michael Lazos"]
channel: "PyTorch Foundation"
duration_min: 29
published_at: 2026-04-20T20:23:38Z
video_id: IojVo90wG7o
url: https://www.youtube.com/watch?v=IojVo90wG7o
youtube_url: https://www.youtube.com/watch?v=IojVo90wG7o
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Enabling State-of-the-art Asynchronous Execution in Torch.compile With CUDA Streams - Michael Lazos

**Michael Lazos**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=IojVo90wG7o) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Enabling State-of-the-art Asynchronous Execution in Torch.compile With CUDA Streams - Michael Lazos, Meta

CUDA streams are a widely-used method for parallelizing GPU computation on NVIDIA GPUs. They have long been requested by our users and enable multiple key capabilities - overlapping communication and compute kernels, training on multiple batches in parallel and parallelizing kernels, all of which are needed for achieving SOTA training performance. Another key capability is activation offloading - this can be applied to any model to prevent OOMs by asynchronously storing activations in cpu memory until they are needed by the model.

Before this work, torch.compile previously would graph break on CUDA stream contexts, which can be costly for models that utilize streams. Although workarounds exist (e.g. wrapping stream manipulation into custom ops), these solutions add complexity and create friction in the user experience. By enabling seamless CUDA stream support in PT2, we allow our users to leverage the familiar eager APIs for stream assignment and synchronization directly within torch.compile. This not only simplifies the workflow but also ensures that models using custom streaming patterns can run efficiently out-of-the-box without manual intervention or code restructuring.
