---
id: WcaEStrDAy4
title: "Building a Post-Training Platform for Teams That Don't Own the Training... G. Arora, S. Li & E. Wang"
slug: building-a-post-training-platform-for-teams-that-don-t-own
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-11-12T15:43:26Z
video_id: WcaEStrDAy4
url: https://www.youtube.com/watch?v=WcaEStrDAy4
youtube_url: https://www.youtube.com/watch?v=WcaEStrDAy4
tags: []
topics: ["Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: false
---

# Building a Post-Training Platform for Teams That Don't Own the Training... G. Arora, S. Li & E. Wang

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=WcaEStrDAy4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Building a Post-Training Platform for Teams That Don't Own the Training Loop - Gaurav Arora & Shunyao Li & Eric Wang, Pinterest

As post-training expanded across teams at Pinterest (SFT, DPO, GRPO on vision-language models), each built its own stack: different frameworks, data formats, and distributed strategies. Teams spent weeks integrating OSS frameworks with internal infra before training a single step. Our traditional ML platform (MLEnv) owned the PyTorch training loop and reached 95% adoption. Post-training broke that: the loop now lives inside fast-moving OSS frameworks releasing monthly with new techniques. We built PTEnv — a lifecycle harness for PyTorch-based post-training, owning everything around the loop (data, orchestration, scaling, eval, export) while delegating the inner loop to OSS frameworks. The same interface supports subprocess execution with Ray for RL and in-process with MS-Swift using PyTorch FSDP/DDP for SFT — framework choice is a config line, not a rewrite. This talk covers the harness architecture, production gotchas training VLMs at scale (weight sync bottlenecks, MoE workarounds), post training optimization on real workloads, and framework-agnostic eval with LLM-as-judge. A practical talk for platform teams supporting multiple post-training workloads.
