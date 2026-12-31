---
id: aaqYVR_fems
title: "OptimizationJob: Hyperparameter... Aniket Shaha, Nutanix & Ricardo Aravena, CNCF / Nunchux AI"
slug: optimizationjob-hyperparameter-aniket-shaha-nutanix-ricardo
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 17
published_at: 2026-11-20T20:06:08Z
video_id: aaqYVR_fems
url: https://www.youtube.com/watch?v=aaqYVR_fems
youtube_url: https://www.youtube.com/watch?v=aaqYVR_fems
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# OptimizationJob: Hyperparameter... Aniket Shaha, Nutanix & Ricardo Aravena, CNCF / Nunchux AI

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=aaqYVR_fems) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

OptimizationJob: Hyperparameter Optimization at Scale with Kubeflow Trainer - Aniket Shaha, Nutanix & Ricardo Aravena, CNCF / Nunchux AI

Hyperparameter optimization (HPO) is often what unlocks a model's real performance but as training scales to distributed, multi-node, tuning it efficiently becomes a real bottleneck. OptimizationJob is a new CRD that brings HPO to Kubeflow Trainer by running each trial as a TrainJob. So each trial is a full distributed training job - multi-node, multi-GPU, any framework (PyTorch, DeepSpeed, JAX), gang-scheduled on shared clusters. You define your search space, algorithm, and budget in one resource and the best trial surfaces right in the job's status. With multi-objective optimization, pruning, and early stopping on the roadmap, this talk goes deeper into the design decisions and tradeoffs behind OptimizationJob so you leave knowing both what it offers and how to build modern HPO on Kubernetes.
