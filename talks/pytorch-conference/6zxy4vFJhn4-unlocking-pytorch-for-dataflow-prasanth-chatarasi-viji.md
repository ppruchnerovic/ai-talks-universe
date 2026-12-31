---
id: 6zxy4vFJhn4
title: "Unlocking PyTorch for Dataflow... - Prasanth Chatarasi, Viji Srinivasan & Swagath Venkataramani"
slug: unlocking-pytorch-for-dataflow-prasanth-chatarasi-viji
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Prasanth Chatarasi"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:41:28Z
video_id: 6zxy4vFJhn4
url: https://www.youtube.com/watch?v=6zxy4vFJhn4
youtube_url: https://www.youtube.com/watch?v=6zxy4vFJhn4
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Unlocking PyTorch for Dataflow... - Prasanth Chatarasi, Viji Srinivasan & Swagath Venkataramani

**Prasanth Chatarasi**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=6zxy4vFJhn4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Unlocking PyTorch for Dataflow Accelerators: An Open-Source Kernel Tile IR and Dataflow Scheduler - Prasanth Chatarasi, Viji Srinivasan & Swagath Venkataramani

Programmable dataflow accelerators — IBM's Spyre, Meta's MTIA, Google's TPU, and Amazon's Trainium — are emerging as the dominant paradigm for AI inference. Existing tile-based IRs and schedulers lack support for distributed scratchpads, inter-tile communications, and provide no first-class model for pipelined execution across distributed, asynchronous engines — leaving teams to build custom, non-reusable solutions along with no open-source path from PyTorch's TorchInductor.

We present KTIR (Kernel Tile IR), an open-source, MLIR-based tile IR extending data-parallel abstractions with support for distributed scratchpads, inter-tile communication, and also serving as a compilation target from Triton and Helion with extensions for kernel authoring. We then introduce an open-source dataflow kernel scheduler lowering KTIR into a dataflow representation where pipelined execution across asynchronous engines is first-class. The scheduler is architecture-agnostic, driven by an architecture specification, targeting any dataflow accelerator.

KTIR and the Scheduler are being open-sourced and integrated with PyTorch via TorchInductor, powering IBM Spyre accelerator deployed in IBM's systems.
