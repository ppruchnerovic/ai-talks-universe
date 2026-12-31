---
id: _m6nJPdty1k
title: "Keeping GPUs Busy: High-Speed Storage for PyTorch via fsspec - Ankita Luthra & Trinadh Kotturu"
slug: keeping-gpus-busy-high-speed-storage-for-pytorch-via-fsspec
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ankita Luthra", "Trinadh Kotturu"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:41:29Z
video_id: _m6nJPdty1k
url: https://www.youtube.com/watch?v=_m6nJPdty1k
youtube_url: https://www.youtube.com/watch?v=_m6nJPdty1k
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Keeping GPUs Busy: High-Speed Storage for PyTorch via fsspec - Ankita Luthra & Trinadh Kotturu

**Ankita Luthra, Trinadh Kotturu**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=_m6nJPdty1k) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Keeping GPUs Busy: High-Speed Storage for PyTorch via fsspec - Ankita Luthra & Trinadh Kotturu

As PyTorch models scale to billions of parameters, the bottleneck has quietly shifted from compute to storage. Modern GPU clusters often sit idle, "starving" for data while waiting on legacy REST-based protocols. This talk introduces Rapid Storage: a fundamental architectural shift bringing Google’s Colossus stateful protocol (that powers many Google’s products) to PyTorch via fsspec , a common Pythonic file interface used by many frameworks within PyTorch ecosystem.
By bypassing REST APIs entirely via persistent gRPC streams to the storage layer, we significantly reduced PyTorch Lightning training and checkpointing times. In this talk, we also dive into how Rapid achieves 1ms random read/write latency, 20x faster data access, and a massive 6 TB/s of aggregate throughput with 10x lower tail latency for random I/O that often stall distributed training jobs.
Beyond raw speed, we will deconstruct the integration with gcsfs and the broader fsspec ecosystem. This ensures that high-performance I/O is available across the entire data stack including Dask, Ray, HF Datasets and vLLM etc. Join us to learn how to stop wasting GPU cycles and achieve linear scaling in the cloud.
