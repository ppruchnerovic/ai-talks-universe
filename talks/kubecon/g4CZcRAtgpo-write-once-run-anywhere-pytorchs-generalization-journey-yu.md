---
id: g4CZcRAtgpo
title: "Write Once, Run Anywhere: PyTorch’s Generalization Journey - Yu Guangye & Eikan Wang, Intel"
slug: write-once-run-anywhere-pytorchs-generalization-journey-yu
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Write Once", "Yu Guangye", "Eikan Wang"]
channel: "PyTorch Foundation"
duration_min: 31
published_at: 2026-09-24T20:34:20Z
video_id: g4CZcRAtgpo
url: https://www.youtube.com/watch?v=g4CZcRAtgpo
youtube_url: https://www.youtube.com/watch?v=g4CZcRAtgpo
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Write Once, Run Anywhere: PyTorch’s Generalization Journey - Yu Guangye & Eikan Wang, Intel

**Write Once, Yu Guangye, Eikan Wang**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=g4CZcRAtgpo) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

As AI hardware continues to diversify, PyTorch faces a growing challenge: many of its APIs, runtime interface, and test infrastructures remain fragmented and backend-specific, making it difficult for users to write portable code and for developers to support new hardware consistently.
This talk presents our ongoing generalization effort to make PyTorch truly “write once, run anywhere.” We cover three key areas: unifying module-level APIs such as Autocast, Inductor, and Graph to lower the cost of supporting new hardware; introducing torch.accelerator, a unified runtime API for device, stream, and memory management; and restructuring test infrastructure to validate correctness across multiple backends.
Together, these efforts reduce per-backend maintenance burden, improve test coverage uniformity, and establish a scalable foundation for integrating new hardware into PyTorch with significantly less effort and greater confidence.
