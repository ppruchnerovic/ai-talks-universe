---
id: noevEaH5PUQ
title: "Rethinking Model Loading: safetensors, Portability, and IBM Spyre - Takeshi Yoshimura, IBM Research"
slug: rethinking-model-loading-safetensors-portability-and-ibm
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["Takeshi Yoshimura"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-12-14T00:14:40Z
video_id: noevEaH5PUQ
url: https://www.youtube.com/watch?v=noevEaH5PUQ
youtube_url: https://www.youtube.com/watch?v=noevEaH5PUQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Rethinking Model Loading: safetensors, Portability, and IBM Spyre - Takeshi Yoshimura, IBM Research

**Takeshi Yoshimura**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=noevEaH5PUQ) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Rethinking Model Loading: safetensors, Portability, and IBM Spyre - Takeshi Yoshimura, Research scientist, IBM Research

safetensors is widely used to distribute model checkpoints, especially through Hugging Face. fastsafetensors is a high-performance loader that reduces loading overhead through optimized file access and device transfers. The speaker is a maintainer of fastsafetensors, which is integrated with PyTorch systems including vLLM and SGLang.

Portable checkpoints do not always match the tensor formats accelerators need. Loading may require data-type and memory-layout conversions in addition to I/O and transfers, and these conversions can remain a bottleneck even after I/O is optimized.

Using IBM Spyre as a case study, this talk presents extensions to fastsafetensors. Converted weights are written directly into output files in parallel across shards, reducing intermediate copies. Later loads reuse cached weights when the source weights, conversion settings, and environment remain compatible.

We discuss cache validation, creation cost, storage overhead, and the boundary between generic file handling and device-specific conversion. Attendees will learn how to preserve portable model distribution while efficiently preparing tensors for accelerator execution.
