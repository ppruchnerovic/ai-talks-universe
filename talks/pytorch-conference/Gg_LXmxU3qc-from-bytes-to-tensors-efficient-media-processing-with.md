---
id: Gg_LXmxU3qc
title: "From Bytes to Tensors: Efficient Media Processing with PyTorch... - Nicolas Hug & Scott Schneider"
slug: from-bytes-to-tensors-efficient-media-processing-with
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Nicolas Hug", "Scott Schneider"]
channel: "PyTorch Foundation"
duration_min: 27
published_at: 2026-11-12T15:43:26Z
video_id: Gg_LXmxU3qc
url: https://www.youtube.com/watch?v=Gg_LXmxU3qc
youtube_url: https://www.youtube.com/watch?v=Gg_LXmxU3qc
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# From Bytes to Tensors: Efficient Media Processing with PyTorch... - Nicolas Hug & Scott Schneider

**Nicolas Hug, Scott Schneider**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=Gg_LXmxU3qc) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

From Bytes to Tensors: Efficient Media Processing with PyTorch in 2026 - Nicolas Hug & Scott Schneider

Multimodal models have become the default: even text-only LLMs are expected to understand images, video, and audio. As a result, efficient media ingestion is a first-class concern for ML practitioners. Images, video, and audio must be decoded and transformed before being passed to a model, and doing this fast is critical for both training throughput and inference latency. Video decoding in particular is frequently a bottleneck that starves GPUs and caps end-to-end performance.

TorchVision, TorchCodec, and TorchAudio together cover the full media preprocessing pipeline from raw encoded bytes to model-ready tensors.

In this talk we'll first map this ecosystem as it has evolved in 2026: what each library owns and how they fit together into an efficient end-to-end pipeline. We'll then show how to squeeze maximum throughput out of the stack with techniques that have landed in the libraries over the past year: including CUDA-accelerated decoding, SIMD-optimized and decoder-native transforms, pre-computed frame indices, and approximate seeking modes.

Attendees will leave with a clear picture of the PyTorch media stack and patterns to eliminate preprocessing bottlenecks.
