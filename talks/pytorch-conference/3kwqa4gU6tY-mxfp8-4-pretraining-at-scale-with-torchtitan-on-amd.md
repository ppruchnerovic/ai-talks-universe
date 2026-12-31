---
id: 3kwqa4gU6tY
title: "MXFP8/4 pretraining at scale with Torchtitan on AMD Instinct GPUs - Liz Li & Shekhar Pandey"
slug: mxfp8-4-pretraining-at-scale-with-torchtitan-on-amd
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Liz Li", "Shekhar Pandey"]
channel: "PyTorch Foundation"
duration_min: 23
published_at: 2026-11-12T15:43:27Z
video_id: 3kwqa4gU6tY
url: https://www.youtube.com/watch?v=3kwqa4gU6tY
youtube_url: https://www.youtube.com/watch?v=3kwqa4gU6tY
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# MXFP8/4 pretraining at scale with Torchtitan on AMD Instinct GPUs - Liz Li & Shekhar Pandey

**Liz Li, Shekhar Pandey**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=3kwqa4gU6tY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

MXFP8/4 pretraining at scale with Torchtitan on AMD Instinct GPUs - Liz Li & Shekhar Pandey

MXFP8 is emerging as a key low-precision format for large-scale foundation model training, delivering higher throughput while maintaining model quality. As adoption grows within the PyTorch ecosystem, enabling portable and scalable implementations across accelerator platforms becomes increasingly important.

In this talk, we present our work enabling MXFP8 training on MI355X through contributions to TorchAO and TorchTitan. MI355X provides hardware support for OCP microscaling formats, including E8M0 blockwise scaling and dedicated MFMA instructions for MXFP8 computation. We also share experiences with MXFP4 and discuss its performance and accuracy tradeoffs.

We describe the optimization of MXFP8 kernels in TorchAO, including scaled GEMM/grouped GEMM, quantization, etc. We compare Triton and FlyDSL implementations and discuss tradeoffs in programmability, portability, and performance.

Finally, we demonstrate end-to-end TorchTitan pretraining using upstream TorchAO kernels and share lessons learned in numerical validation, convergence, and performance tuning. Attendees will gain practical insights into deploying scalable low-precision LLM training with the upstream PyTorch stack.
