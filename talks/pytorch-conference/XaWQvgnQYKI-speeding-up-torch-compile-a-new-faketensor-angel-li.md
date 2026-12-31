---
id: XaWQvgnQYKI
title: "Speeding Up torch.compile: A New FakeTensor - Angel Li"
slug: speeding-up-torch-compile-a-new-faketensor-angel-li
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Angel Li"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:43:27Z
video_id: XaWQvgnQYKI
url: https://www.youtube.com/watch?v=XaWQvgnQYKI
youtube_url: https://www.youtube.com/watch?v=XaWQvgnQYKI
tags: []
topics: ["Evals, observability & reliability"]
transcript: false
---

# Speeding Up torch.compile: A New FakeTensor - Angel Li

**Angel Li**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=XaWQvgnQYKI) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Speeding Up torch.compile: A New FakeTensor - Angel Li

FakeTensor is used as a lightweight substitute of regular tensors used by Dynamo and Inductor when building FX graphs. These FX graphs are then used to optimize user code by fusing ops, planning memory, etc.

One downside of torch.compile is the amount of time it takes (especially on cold start) and a big reason is because of FakeTensor. One FakeTensor propagation today takes around 20% of the entire Dynamo tracing time and running aten.mm with a Python FakeTensor takes around 225us. However if we run the same op with a C++ FakeTensor, we can see a 30x speedup.

In this talk, we'll be announcing a new FakeTensor in C++ that has allowed us to see orders of magnitudes of speedup. We'll go over key changes, design decisions, performance benchmarks, and integrations with torch.compile's ecosystem.
