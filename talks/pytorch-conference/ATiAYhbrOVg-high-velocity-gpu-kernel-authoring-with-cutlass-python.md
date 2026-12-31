---
id: ATiAYhbrOVg
title: "High-Velocity GPU Kernel Authoring with CUTLASS Python - Michael Goldfarb US & Guray Ozen"
slug: high-velocity-gpu-kernel-authoring-with-cutlass-python
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:40:19Z
video_id: ATiAYhbrOVg
url: https://www.youtube.com/watch?v=ATiAYhbrOVg
youtube_url: https://www.youtube.com/watch?v=ATiAYhbrOVg
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# High-Velocity GPU Kernel Authoring with CUTLASS Python - Michael Goldfarb US & Guray Ozen

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=ATiAYhbrOVg) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

High-Velocity GPU Kernel Authoring with CUTLASS Python - Michael Goldfarb US & Guray Ozen

CUTLASS’s CuTe DSL has recently delivered state-of-the-art GPU kernel performance in projects like FlashAttention 4, TRT-LLM, vLLM, and FlashInfer. In this talk, we present new Python-first capabilities making advanced kernel construction more accessible to PyTorch kernel developers, reducing boilerplate while maintaining the DSL's zero-cost abstractions.

We introduce three new features designed to simplify kernel development. First, CuTe DSL extensions: high-level building blocks automating complex programming tasks while maintaining optionality and zero runtime cost. Second, CUTLASS Python Primitives expose a new API for direct access to low-level hardware instructions, granting precise control for performance-critical kernels. Lastly, Resource and Task Scheduler (RTS), a zero-cost metaprogramming framework providing static verification for asynchronous primitives, simplifying writing performant, deadlock and race-free warp-specialized kernels.

Together, these features let developers work at the right level of abstraction: concise for common patterns, explicit for hardware-level control, and structured for complex asynchronous execution.
