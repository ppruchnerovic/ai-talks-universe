---
id: K5WLGsHwGg4
title: "Static Tensor Shape Checking for PyTorch with Pyrefly - Steven Troxler & Avik Chaudhuri"
slug: static-tensor-shape-checking-for-pytorch-with-pyrefly
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Steven Troxler", "Avik Chaudhuri"]
channel: "PyTorch Foundation"
duration_min: 33
published_at: 2026-11-12T15:41:28Z
video_id: K5WLGsHwGg4
url: https://www.youtube.com/watch?v=K5WLGsHwGg4
youtube_url: https://www.youtube.com/watch?v=K5WLGsHwGg4
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: false
---

# Static Tensor Shape Checking for PyTorch with Pyrefly - Steven Troxler & Avik Chaudhuri

**Steven Troxler, Avik Chaudhuri**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `33 min`

[Watch the recording](https://www.youtube.com/watch?v=K5WLGsHwGg4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Static Tensor Shape Checking for PyTorch with Pyrefly - Steven Troxler & Avik Chaudhuri

# Abstract

Static tensor shape checking in the Pyrefly type checker: see tensor shapes as inline hints, catch mismatches immediately.

# Why this matters

Shape errors are the #1 bug in ML: They account for 45% of
DL program failures [1], and most crashing faults only manifest at execution time [2]

torch.compile makes shapes critical: Shape mismatches commonly cause slow recompilations

Community is reaching for solutions: jaxtyping (5M+ monthly downloads) provides runtime checks. But this is slow and can interfere with torch.compile. Static analysis is near-instant.

# Outline

- The problem: Why shapes are hard to track
- Demo: Immediate feedback for humans and agents.
- The design: Symbolic integers, `Tensor` and `Dim`
types, a shape-transform DSL
- Evaluation: 28 real models (LLMs, vision, recommenders, RL)
- AI-assisted annotations: A Claude skill

# Speakers

Avik Chaudhuri: Pyrefly, Triton, Pytorch compiler

Steven Troxler: Pyrefly, PEP 698, typing summit host

# References

- Docs: https://pyrefly.org/en/docs/tensor-shapes/
- [1] Chen et al., "Tensor Shape Faults in DL Systems," 2021.
- [2] Xiao et al., "Tensfa: Repairing Tensor Shape Faults," 2021.
