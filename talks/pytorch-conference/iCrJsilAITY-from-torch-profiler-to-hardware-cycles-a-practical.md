---
id: iCrJsilAITY
title: "From torch.profiler to Hardware Cycles: A Practical Profiling... - Esha Lakhotia & Pinak Panigrahi"
slug: from-torch-profiler-to-hardware-cycles-a-practical
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Esha Lakhotia", "Pinak Panigrahi"]
channel: "PyTorch Foundation"
duration_min: 23
published_at: 2026-11-12T15:43:40Z
video_id: iCrJsilAITY
url: https://www.youtube.com/watch?v=iCrJsilAITY
youtube_url: https://www.youtube.com/watch?v=iCrJsilAITY
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# From torch.profiler to Hardware Cycles: A Practical Profiling... - Esha Lakhotia & Pinak Panigrahi

**Esha Lakhotia, Pinak Panigrahi**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=iCrJsilAITY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

From torch.profiler to Hardware Cycles: A Practical Profiling Playbook for AWS Trainium - Esha Lakhotia & Pinak Panigrahi

You deployed a PyTorch model on AWS Trainium, but it's not hitting the expected performance. Where's the time going? Host overhead, communication stalls, or underutilized compute? Answer these questions using the torch.profiler API, without code changes or separate tooling.

We walk through the profiling workflow:
Capture: a context manager wraps your training/inference loop. Output is a profile covering CPU dispatch, runtime orchestration, and on-device hardware execution.

Navigate from model to hardware: start from the nn.Module hierarchy, drill into which layers dominate wall-clock time. Click through a slow attention block to see the compiled ops. Trace a gap back to Python source line.

Find the bottleneck: the timeline shows hardware engines at cycle resolution. We demonstrate a debugging session where compute cycles were idle waiting on a collective. Framework traces said one thing; the device timeline showed where and why.

Get actionable next steps: AI-assisted analysis identifies  performance bottlenecks and suggests fixes without requiring hardware expertise.

Attendees leave with a playbook they can apply, going from "it's slower than expected" to "here's what to fix."
