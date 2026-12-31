---
id: vdig9f_P5pI
title: "PyTorch on RISC-V: From Cross-Compilation To Native CI - Ludovic Henry, Meta"
slug: pytorch-on-risc-v-from-cross-compilation-to-native-ci
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Ludovic Henry"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-04-20T20:21:05Z
video_id: vdig9f_P5pI
url: https://www.youtube.com/watch?v=vdig9f_P5pI
youtube_url: https://www.youtube.com/watch?v=vdig9f_P5pI
tags: []
topics: ["Classic ML & data science", "Science, healthcare & applied ML", "Training, fine-tuning & model building"]
transcript: false
---

# PyTorch on RISC-V: From Cross-Compilation To Native CI - Ludovic Henry, Meta

**Ludovic Henry**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=vdig9f_P5pI) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

PyTorch on RISC-V: From Cross-Compilation To Native CI - Ludovic Henry, Meta

As RISC-V matures into a viable architecture for AI and data center workloads, bringing first-class PyTorch support to the ecosystem is a critical milestone. This session provides a technical deep dive into the ongoing efforts to port PyTorch natively to RISC-V, moving beyond experimental cross-compilation toward a stable, tested, and optimized environment. We detail the challenges of reconciling native math library dependencies like OpenBLAS and oneDNN with RISC-V Vector (RVV) extensions, alongside the work required to upstream these accelerations to ensure sustainable, long-term performance.

The talk also addresses the critical "last mile" of the Python ecosystem: ensuring that the broader dependency tree—including NumPy, SciPy, and ONNX—is natively available and performant on the architecture. Finally, we examine the primary bottleneck for official support: CI infrastructure. We outline the roadmap for transitioning from tagged cross-compilation to a native testing pool, discussing the logistics of maintaining a reliable hardware fleet to meet the high-volume validation standards required for the PyTorch master branch and pull request workflows.
