---
id: soyzLXy4CGw
title: "PyTorch-Native Feature Transformation and Training Framework for Uber... P. Zhang, K. Chen & X. Zhu"
slug: pytorch-native-feature-transformation-and-training
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:43:26Z
video_id: soyzLXy4CGw
url: https://www.youtube.com/watch?v=soyzLXy4CGw
youtube_url: https://www.youtube.com/watch?v=soyzLXy4CGw
tags: []
topics: ["Data engineering & MLOps", "Enterprise adoption & strategy", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# PyTorch-Native Feature Transformation and Training Framework for Uber... P. Zhang, K. Chen & X. Zhu

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=soyzLXy4CGw) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

PyTorch-Native Feature Transformation and Training Framework for Uber Eats Recommendation - Peng Zhang, ex-Uber; Ke Chen & Xandra Zhu, Uber

Modern ML systems need preprocessing pipelines that are scalable, GPU-friendly, and consistent across training and serving. In this talk, we share how Uber migrated the Eats recommendation model stack from TensorFlow/Horovod to PyTorch/DDP/DeepSpeed and built a PyTorch-native feature transformation framework on Ray to replace legacy Spark-based preprocessing. With a unified PyTorch-first architecture, we achieved a 5x speedup and 90% lower memory usage for data transformation, along with a 20x improvement in training throughput.

We’ll cover how declarative transform DAGs are compiled into reusable PyTorch modules, how Ray Data enables distributed feature-stat computation and zero-copy batch transformations, and how preprocessing graphs can be fused directly with model inference for Triton serving. We’ll also discuss how we enable model parallelism and GPU optimization techniques, and lessons from running multi-billion-row production workloads, including performance improvements, reduced resource overhead, and simplified developer workflows.

This session is designed for ML platform engineers and practitioners building scalable PyTorch and distributed ML pipelines."
