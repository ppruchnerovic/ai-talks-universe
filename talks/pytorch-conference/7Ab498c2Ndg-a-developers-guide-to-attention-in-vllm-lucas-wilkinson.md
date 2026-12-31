---
id: 7Ab498c2Ndg
title: "A Developer’s Guide to Attention in vLLM - Lucas Wilkinson & Matthew Bonanni"
slug: a-developers-guide-to-attention-in-vllm-lucas-wilkinson
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Lucas Wilkinson", "Matthew Bonanni"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:40:18Z
video_id: 7Ab498c2Ndg
url: https://www.youtube.com/watch?v=7Ab498c2Ndg
youtube_url: https://www.youtube.com/watch?v=7Ab498c2Ndg
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# A Developer’s Guide to Attention in vLLM - Lucas Wilkinson & Matthew Bonanni

**Lucas Wilkinson, Matthew Bonanni**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=7Ab498c2Ndg) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

A Developer’s Guide to Attention in vLLM - Lucas Wilkinson & Matthew Bonanni

Attention is no longer just “standard attention.” As models push toward longer context windows, attention has become one of the most active areas of architecture design. New schemes, including sliding windows, sparsity, compression, and linear variants, save KV-cache memory at long contexts, and nearly all modern state-of-the-art models now use hybrid attention, mixing patterns across layers to balance quality with memory use.

This talk will give developers a practical guide to how vLLM represents, serves, and optimizes this growing diversity of attention schemes. We will start by reviewing the schemes used in recent models, and then walk through the core vLLM abstractions that make them possible, including attention backends, KV-cache connectors, and the hybrid memory allocator. Together, these allow vLLM to support a wide range of attention implementations while maintaining a unified serving path, efficient batching, and high-performance memory management.

Finally, we will cover the recent overhaul of vLLM’s attention abstractions: what changed, why the old assumptions no longer hold, and how the new design makes it easier and cleaner to support emerging architectures.
