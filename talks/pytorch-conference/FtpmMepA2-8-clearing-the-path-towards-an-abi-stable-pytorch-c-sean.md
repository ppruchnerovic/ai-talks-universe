---
id: FtpmMepA2-8
title: "Clearing the Path Towards an ABI Stable PyTorch C++... - Sean McGovern, Chris Leonard & Jane Xu"
slug: clearing-the-path-towards-an-abi-stable-pytorch-c-sean
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-11-12T15:43:28Z
video_id: FtpmMepA2-8
url: https://www.youtube.com/watch?v=FtpmMepA2-8
youtube_url: https://www.youtube.com/watch?v=FtpmMepA2-8
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Clearing the Path Towards an ABI Stable PyTorch C++... - Sean McGovern, Chris Leonard & Jane Xu

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=FtpmMepA2-8) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Clearing the Path Towards an ABI Stable PyTorch C++ Extension Ecosystem - Sean McGovern, Chris Leonard & Jane Xu

Every PyTorch release risks breaking C++ extensions. Projects like vLLM, SGLang, and FlashAttention would pin specific PyTorch versions, creating a fragile ecosystem where upgrades cascade into rebuild cycles, CI failures, and delayed adoption of new features.

PyTorch's stable ABI offers a way out: a binary-compatible C interface that extensions can target once and run across PyTorch versions without recompilation. However, migrating from internal APIs (at::Tensor, c10::, ATen/) to stable equivalents touches every file in an extension's C++ codebase and is a daunting though mostly trivial task, especially for large libraries.

We present a set of complementary tools to facilitate this migration. These tools can identify and inventory the use of unstable API usage, including the types, macros, method calls, and headers to change. Afterwards, source-to-source conversion can be applied mechanically with LLM-assisted follow-up to implement the actual migration.

We demonstrate these tools on real-world libraries like vLLM and SGLang, showing our process, learnings, and results. We hope they will vastly accelerate making many more libraries in the ecosystem ABI stable!
