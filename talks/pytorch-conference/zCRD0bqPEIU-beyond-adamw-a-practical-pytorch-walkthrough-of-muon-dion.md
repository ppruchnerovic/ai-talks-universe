---
id: zCRD0bqPEIU
title: "Beyond AdamW: A Practical PyTorch Walkthrough of Muon, Dion, and Orthogonalized... - Jennifer Wei"
slug: beyond-adamw-a-practical-pytorch-walkthrough-of-muon-dion
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Jennifer Wei"]
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-11-12T15:43:26Z
video_id: zCRD0bqPEIU
url: https://www.youtube.com/watch?v=zCRD0bqPEIU
youtube_url: https://www.youtube.com/watch?v=zCRD0bqPEIU
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: false
---

# Beyond AdamW: A Practical PyTorch Walkthrough of Muon, Dion, and Orthogonalized... - Jennifer Wei

**Jennifer Wei**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=zCRD0bqPEIU) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Beyond AdamW: A Practical PyTorch Walkthrough of Muon, Dion, and Orthogonalized Optimizer Variants - Jennifer Wei

AdamW is the default optimizer for many PyTorch training workflows, but its memory-heavy optimizer state and scaling costs become increasingly important as models grow. This talk uses Muon, Dion, and related orthogonalized optimizer variants as a practical case study in moving beyond default optimizer choices.

I will walk through why Muon matters, how it applies matrix orthogonalization to hidden-layer updates, and how to implement the core ideas in PyTorch: momentum, Newton-Schulz iteration, parameter grouping, and AdamW compatibility. The talk then bridges from single-GPU implementation to distributed training, covering communication bottlenecks, optimizer state, parameter sharding, benchmarking, and reproducibility.

The material is based on my Muon tutorial/reproducitivity series: `muon-tutorial`, `muon-distributed`, and `muon-distributed-reproducibility`. I will also discuss newer developments such as Dion/Dion2, connect the ideas to production-oriented systems like AI2’s OLMo-core, and include early Dion mini-pretraining results if available.

Code can be found here 👇
