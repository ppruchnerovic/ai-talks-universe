---
id: 0xHlFVHzHCs
title: "From Backed to Unbacked: Sound, Predictable, and Controllable Dynamic Shapes in... - Laith Sakka"
slug: from-backed-to-unbacked-sound-predictable-and-controllable
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Laith Sakka"]
channel: "PyTorch Foundation"
duration_min: 23
published_at: 2026-11-12T15:43:26Z
video_id: 0xHlFVHzHCs
url: https://www.youtube.com/watch?v=0xHlFVHzHCs
youtube_url: https://www.youtube.com/watch?v=0xHlFVHzHCs
tags: []
topics: []
transcript: false
---

# From Backed to Unbacked: Sound, Predictable, and Controllable Dynamic Shapes in... - Laith Sakka

**Laith Sakka**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=0xHlFVHzHCs) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

From Backed to Unbacked: Sound, Predictable, and Controllable Dynamic Shapes in PyTorch - Laith Sakka

Dynamic shapes originally solved a practical torch.compile problem: avoiding a new graph for every input size. Backed shapes did this by keeping sizes symbolic while using example-input hints to pick branches and add guards. This works well for drop-in JIT compilation; occasional recompilation is acceptable and graph coverage can be discovered incrementally at runtime.

However, for explicit graph-capture workflows such as vLLM, export, and pre-compilation — and for JIT deployments where dynamic-shape recompilation is not acceptable — users need graphs whose valid input space is decided ahead of time.

Unbacked shapes provide that contract by disallowing implicit guards on dynamic shapes: the compiler must prove a path is valid generally, take a general implementation, or rely on explicit user assumptions.

This talk will argue why unbacked shapes are better for these workflows, then cover the work done over the past year and a half to make them ready for real use and user-friendly; handling data-dependent errors and branching, closing the performance gap with backed shapes across TorchBench and vLLM, and building APIs for shape constraints and dispatch across compiled artifacts.
