---
id: SskirQctaWs
title: "Scaling PyTorch on Intel XPU: Field Notes From AI for Science on... S. Foreman, P. Kourdis, & T. Dey"
slug: scaling-pytorch-on-intel-xpu-field-notes-from-ai-for
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 31
published_at: 2026-11-12T15:43:56Z
video_id: SskirQctaWs
url: https://www.youtube.com/watch?v=SskirQctaWs
youtube_url: https://www.youtube.com/watch?v=SskirQctaWs
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Scaling PyTorch on Intel XPU: Field Notes From AI for Science on... S. Foreman, P. Kourdis, & T. Dey

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=SskirQctaWs) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Scaling PyTorch on Intel XPU: Field Notes From AI for Science on Aurora - Sam Foreman, Argonne National Laboratory; Panagiotis Kourdis, Intel; Tanima Dey, Intel Corporation

Bringing a new accelerator up as a first-class PyTorch backend at scale takes more than vendor patches. It requires reproducible benchmarking, portable training code, and operational machinery that survives long-running jobs. This lightning talk shares experiences from training scientific foundation models in production on 63K+ XPUs on ALCF's Aurora system.

We cover three things:

- What was needed: the XPU integration path (torch.xpu, the IPEX-to-xccl transition, distributed primitives, collective tuning) and the cross-vendor abstractions that let identical training code run on Intel, NVIDIA, and AMD hardware.

- What was accomplished: migrating our production training stack from a Megatron-DeepSpeed fork to torchtitan + DTensor + FSDP2, with optimization and testing at every layer; from fused kernels and collectives up through distributed orchestration.

- What remains: fused kernels, async checkpointing, fault tolerance, and the operational layer long jobs require (silent-hang detection, bad-node failover, layered restart loops), plus what the next accelerator team should expect.

The takeaway: Patterns for anyone running PyTorch at scale on a new accelerator.
"
