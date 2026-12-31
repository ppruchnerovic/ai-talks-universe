---
id: iVvY2hS77-s
title: "Helion 1.0: A High-Level DSL for Performance Portable Kernels - Oguz Ulgen, Meta"
slug: helion-1-0-a-high-level-dsl-for-performance-portable
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Oguz Ulgen"]
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-04-20T20:22:24Z
video_id: iVvY2hS77-s
url: https://www.youtube.com/watch?v=iVvY2hS77-s
youtube_url: https://www.youtube.com/watch?v=iVvY2hS77-s
tags: []
topics: []
transcript: false
---

# Helion 1.0: A High-Level DSL for Performance Portable Kernels - Oguz Ulgen, Meta

**Oguz Ulgen**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=iVvY2hS77-s) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Helion 1.0: A High-Level DSL for Performance Portable Kernels - Oguz Ulgen, Meta

ML practitioners increasingly author bespoke kernels, but achieving portable performance demands low-level expertise and repeated manual tuning for each accelerator generation and type. We introduce Helion, a Python-embedded DSL with a “PyTorch with tiles” programming model that preserves familiar PyTorch APIs while giving developers lower-level control over the generated kernels. Helion integrates tightly with TorchInductor to reuse PyTorch operator lowerings, automatically manages host/device boundaries, and provides rich language constructs for tiling, memory movement, and synchronization. The language defines an implicit high-dimensional configuration space that our autotuner explores, shifting the tuning burden from developers to automated search.

In this session, I will cover both the language and what is new since PTC'25, as well as announcing the official GA launch. This session will be open for both experienced and beginner kernel authors.
