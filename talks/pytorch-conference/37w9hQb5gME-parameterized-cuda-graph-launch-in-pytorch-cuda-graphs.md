---
id: 37w9hQb5gME
title: "Parameterized CUDA Graph Launch in PyTorch: CUDA Graphs Without the Pain - Daniel Galvez, NVIDIA"
slug: parameterized-cuda-graph-launch-in-pytorch-cuda-graphs
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Daniel Galvez"]
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-04-20T20:22:20Z
video_id: 37w9hQb5gME
url: https://www.youtube.com/watch?v=37w9hQb5gME
youtube_url: https://www.youtube.com/watch?v=37w9hQb5gME
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Parameterized CUDA Graph Launch in PyTorch: CUDA Graphs Without the Pain - Daniel Galvez, NVIDIA

**Daniel Galvez**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=37w9hQb5gME) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Parameterized CUDA Graph Launch in PyTorch: CUDA Graphs Without the Pain - Daniel Galvez, NVIDIA

Modern GPUs are fast enough that CPU kernel launch overhead has become a real bottleneck. CUDA Graphs can eliminate this overhead, but in practice they are hard to use and easy to get wrong.

When CUDA Graph capture fails, PyTorch users typically face two choices: fix the code that breaks capture—often with limited guidance—or capture only parts of the workload. Partial capture comes with sharp footguns, most notably large increases in device memory usage due to CUDA Graphs’ private memory pools.

This talk walks through the most common CUDA Graph capture failures seen in real PyTorch workloads and shows how to diagnose and fix them. It then presents an alternative to CUDA Graph Trees: Parameterized CUDA Graph launch, which automatically applies CUDA Graphs to only the compatible regions of a workload. All you need to do is make your workload compatible with torch.compile(). This enables CUDA Graph acceleration with minimal user effort and without increased memory usage.

Using this approach, llama3.1-70B in torchtitan runs with only a 2 GB memory increase over a non-graph baseline, compared to ~10 GB using traditional CUDA Graph techniques.
