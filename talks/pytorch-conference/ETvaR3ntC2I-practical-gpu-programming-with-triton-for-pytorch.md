---
id: ETvaR3ntC2I
title: "Practical GPU Programming with Triton for PyTorch Developers - Suman Debnath & JanakiRam Goteti"
slug: practical-gpu-programming-with-triton-for-pytorch
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 30
published_at: 2026-11-12T15:40:35Z
video_id: ETvaR3ntC2I
url: https://www.youtube.com/watch?v=ETvaR3ntC2I
youtube_url: https://www.youtube.com/watch?v=ETvaR3ntC2I
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Practical GPU Programming with Triton for PyTorch Developers - Suman Debnath & JanakiRam Goteti

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=ETvaR3ntC2I) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Practical GPU Programming with Triton for PyTorch Developers - Suman Debnath & JanakiRam Goteti

If you've used PyTorch, you've already run thousands of GPU kernels, you just never had to write one. Tools like torch.compile and Triton handle that for you. But what's actually happening underneath, and what if you wanted to write a kernel yourself?

This talk is a friendly introduction to GPU programming with Triton, an open-source tool for writing fast GPU code directly in Python, no CUDA, no C++ required. We'll start from the basics: what a GPU kernel is, why GPUs are fast, and how PyTorch quietly generates kernels for you behind the scenes.

From there, we'll write our first Triton kernel together, starting with something simple like adding two vectors, then building up to a small matrix multiplication. Along the way you'll pick up the core ideas, how a GPU moves data around, what it means to run thousands of threads at once, and how to check whether your kernel is actually fast; all through plain, readable Python.

You'll leave knowing what a GPU kernel really is, how to read the code PyTorch generates for you, and how to write a simple Triton kernel of your own. No prior GPU experience needed, just comfort with Python and PyTorch.
