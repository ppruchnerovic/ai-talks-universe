---
id: BvM0j-4-quY
title: "DeepSpeed Is Not Just ZeRO: Tensor, Sequence, and Expert Parallelism with... - Masahiro Tanaka"
slug: deepspeed-is-not-just-zero-tensor-sequence-and-expert
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Masahiro Tanaka"]
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-11-12T15:41:28Z
video_id: BvM0j-4-quY
url: https://www.youtube.com/watch?v=BvM0j-4-quY
youtube_url: https://www.youtube.com/watch?v=BvM0j-4-quY
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: false
---

# DeepSpeed Is Not Just ZeRO: Tensor, Sequence, and Expert Parallelism with... - Masahiro Tanaka

**Masahiro Tanaka**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=BvM0j-4-quY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

DeepSpeed Is Not Just ZeRO: Tensor, Sequence, and Expert Parallelism with ZeRO-Level Usability - Masahiro Tanaka

DeepSpeed is widely used for the memory efficiency and usability provided by ZeRO. While ZeRO is one of DeepSpeed's most recognized contributions, DeepSpeed also supports a broader set of parallelism techniques beyond data parallelism, including tensor, sequence, and expert parallelism.
In this talk, we will introduce DeepSpeed's AutoTP, AutoSP, and AutoEP capabilities for tensor, sequence, and expert parallelism. Like ZeRO, these features are designed to be usable with existing model implementations, including many Hugging Face models, without requiring users to rewrite the model code around a specialized parallelism stack. They can also be combined with ZeRO, allowing users to add tensor, sequence, or expert parallelism while retaining ZeRO's memory efficiency and usability. We will explain how to enable these features, how they work under the hood, and where each parallelism strategy fits. We will also share benchmark results from representative use cases, including large dense models, long-context training, and MoE workloads.
