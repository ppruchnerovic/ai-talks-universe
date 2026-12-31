---
id: PfOrXJ82NX0
title: "Beyond GPUs: A Practical Playbook for Bringing ExecuTorch to a New Edge... - M. Tatsubori & T. Chiba"
slug: beyond-gpus-a-practical-playbook-for-bringing-executorch-to
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["M. Tatsubori", "T. Chiba"]
channel: "PyTorch Foundation"
duration_min: 20
published_at: 2026-12-14T00:13:36Z
video_id: PfOrXJ82NX0
url: https://www.youtube.com/watch?v=PfOrXJ82NX0
youtube_url: https://www.youtube.com/watch?v=PfOrXJ82NX0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond GPUs: A Practical Playbook for Bringing ExecuTorch to a New Edge... - M. Tatsubori & T. Chiba

**M. Tatsubori, T. Chiba**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=PfOrXJ82NX0) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Beyond GPUs: A Practical Playbook for Bringing ExecuTorch to a New Edge Accelerator - Michiaki Tatsubori, Senior Technical Staff Member, IBM Research & Tatsuhiro Chiba, Senior Technical Staff Member, IBM Research

Edge and on-prem AI inference increasingly runs on silicon that isn't a GPU. This talk tells the story of bringing ExecuTorch — PyTorch's on-device inference runtime — to IBM's AIU, a purpose-built accelerator for enterprise inference, entirely through ExecuTorch's public backend-delegate extension points: a custom partitioner, an AOT-only compilation path with well-defined CPU-fallback boundaries, a mixed-dtype tensor bridge, and static bucketing for dynamic shapes.

We'll walk through the concrete design decisions and dead ends behind a working, device-verified delegate running real language models (Granite) end-to-end on the AIU, then generalize them into a practical checklist for anyone extending ExecuTorch to a new, independent accelerator. Attendees will leave with a concrete map of ExecuTorch's backend extension surface — what's genuinely reusable, what's hardware-specific, and where the sharp edges are — whether their target is a novel edge chip, an emerging vendor's silicon, or an in-house accelerator.
