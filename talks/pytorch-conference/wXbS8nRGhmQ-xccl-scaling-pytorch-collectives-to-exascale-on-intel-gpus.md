---
id: wXbS8nRGhmQ
title: "XCCL: Scaling PyTorch Collectives to Exascale on Intel GPUs... - Panagiotis Kourdis & Tanima Dey"
slug: xccl-scaling-pytorch-collectives-to-exascale-on-intel-gpus
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Panagiotis Kourdis", "Tanima Dey"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:41:28Z
video_id: wXbS8nRGhmQ
url: https://www.youtube.com/watch?v=wXbS8nRGhmQ
youtube_url: https://www.youtube.com/watch?v=wXbS8nRGhmQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# XCCL: Scaling PyTorch Collectives to Exascale on Intel GPUs... - Panagiotis Kourdis & Tanima Dey

**Panagiotis Kourdis, Tanima Dey**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=wXbS8nRGhmQ) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

XCCL: Scaling PyTorch Collectives to Exascale on Intel GPUs with TorchComms - Panagiotis Kourdis & Tanima Dey

At the 2025 PyTorch Conference, TorchComms was introduced as a next-generation distributed communication library for scalable, fault-tolerant, heterogeneous AI training. XCCL extends that vision with native Intel GPU support through a new in-tree backend built on Intel’s oneCCL library. This talk covers XCCL’s journey from backend integration to validation on Aurora, Argonne National Laboratory’s exascale supercomputer. Running TorchTitan and other AI workloads, XCCL achieved over 90% scaling efficiency across thousands of nodes, demonstrating reliable large-scale PyTorch training on Intel GPUs. We will highlight key engineering innovations, including a stream-ordered asynchronous execution model that overlaps computation and communication for improved scalability and utilization. We will also discuss bridging gaps between PyTorch collective semantics and oneCCL, plus the CI and testing strategies combining mock-based validation with real Intel hardware testing.  Attendees will gain practical insight into building a production-grade PyTorch accelerator backend. We will also compare XCCL with NCCL and RCCL and share lessons learned from deploying XCCL at exascale on Aurora.
