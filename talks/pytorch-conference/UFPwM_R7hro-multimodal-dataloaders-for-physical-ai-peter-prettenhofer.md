---
id: UFPwM_R7hro
title: "Multimodal Dataloaders for Physical AI - Peter Prettenhofer"
slug: multimodal-dataloaders-for-physical-ai-peter-prettenhofer
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Peter Prettenhofer"]
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-11-12T15:43:54Z
video_id: UFPwM_R7hro
url: https://www.youtube.com/watch?v=UFPwM_R7hro
youtube_url: https://www.youtube.com/watch?v=UFPwM_R7hro
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics"]
transcript: false
---

# Multimodal Dataloaders for Physical AI - Peter Prettenhofer

**Peter Prettenhofer**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=UFPwM_R7hro) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Multimodal Dataloaders for Physical AI - Peter Prettenhofer

Physical AI requires temporal streams of multi-modal data: mixing image (or video) observations, textual descriptions and scalar measurements. Managing these various data sources and efficiently preparing tensors from them is critical for developing robotics foundations models. PyTorch dataloaders and the surrounding ecosystem provides many utilities to simplify preparing data, however when datasets exceed disk size for a single host balancing network bandwidth, host or accelerator decoding, and various data types there are a larger variety of tradeoffs to consider in the design space.

This talk describes the challenges associated with preparing and loading large robotics datasets.
We’ll walk through:
* Overview of data sources
* Wrangling data into a format usable for training
* Different data access patterns required by various model types (VLAs, World Models)
* Building PyTorch datasets/dataloaders on top of that data to avoid starving your GPUs

This talk is for PyTorch users training large robotics models or developers supporting infrastructure for training large robotics models.
