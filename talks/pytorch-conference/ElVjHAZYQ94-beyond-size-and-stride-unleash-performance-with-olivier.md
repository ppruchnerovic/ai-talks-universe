---
id: ElVjHAZYQ94
title: "Beyond Size and Stride: Unleash Performance with... - Olivier Tardieu & Avery Blanchard"
slug: beyond-size-and-stride-unleash-performance-with-olivier
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Olivier Tardieu", "Avery Blanchard"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:41:31Z
video_id: ElVjHAZYQ94
url: https://www.youtube.com/watch?v=ElVjHAZYQ94
youtube_url: https://www.youtube.com/watch?v=ElVjHAZYQ94
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond Size and Stride: Unleash Performance with... - Olivier Tardieu & Avery Blanchard

**Olivier Tardieu, Avery Blanchard**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=ElVjHAZYQ94) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Beyond Size and Stride: Unleash Performance with Device-Aware Tensor Layouts - Olivier Tardieu & Avery Blanchard

In this talk, we review the many ways, both obvious and less obvious, that tensor layouts affect performance — spanning cache locality, memory bandwidth utilization, NUMA effects, and hardware-specific tiling constraints. PyTorch tensors encode only minimal information about these physical considerations — size, stride, and storage offset — which is insufficient to capture the hardware layouts required by modern accelerators.

To address this, we introduce a tensor layout extension that enables device-aware specialization of tensor layouts, including tiling and NUMA-aware placement. This lightweight extension preserves standard PyTorch tensor semantics by introducing a separate, more expressive physical layout, allowing precise control over these layouts without modifying existing PyTorch code.

Finally, we report our experiences using this approach in practice. We demonstrate how torch.compile (Inductor) leverages these controls to automatically adapt layouts to the target device and transparently adjust computations. We discuss the resulting performance benefits, limitations, and lessons learned.
