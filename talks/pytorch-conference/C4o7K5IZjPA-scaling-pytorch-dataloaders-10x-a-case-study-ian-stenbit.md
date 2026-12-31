---
id: C4o7K5IZjPA
title: "Scaling PyTorch Dataloaders 10x: A Case Study - Ian Stenbit, Christine Cheng & Dylan Doblar"
slug: scaling-pytorch-dataloaders-10x-a-case-study-ian-stenbit
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ian Stenbit"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-11-12T15:43:26Z
video_id: C4o7K5IZjPA
url: https://www.youtube.com/watch?v=C4o7K5IZjPA
youtube_url: https://www.youtube.com/watch?v=C4o7K5IZjPA
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Scaling PyTorch Dataloaders 10x: A Case Study - Ian Stenbit, Christine Cheng & Dylan Doblar

**Ian Stenbit**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=C4o7K5IZjPA) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Scaling PyTorch Dataloaders 10x: A Case Study - Ian Stenbit, Christine Cheng & Dylan Doblar

The autonomous vehicles team at NVIDIA is using PyTorch for training end-to-end models on thousands of GPUs across heterogenous training clusters.

In this talk, we'll discuss how we scaled out what started as a research project to full production scale, and what we learned about optimizing large-scale throughput of distributed dataloaders. We'll touch on topics including
- Profiling training and dataloading performance with torch profiling, Nsight, and cprofiler
- Dealing with distributed filesystems
- Pipelining CUDA operations between the dataloader and the model
- Efficiently scaling video decoding
- Identifying sources of tail latency in a large distributed setting

Over the course of two years, we've sped up training throughput by 10x, and we're eager to share what we've learned along the way.
