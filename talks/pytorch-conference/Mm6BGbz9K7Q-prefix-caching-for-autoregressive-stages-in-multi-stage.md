---
id: Mm6BGbz9K7Q
title: "Prefix Caching for Autoregressive Stages in Multi-Stage Pipelines - Ricardo Noriega & Alex Brooks"
slug: prefix-caching-for-autoregressive-stages-in-multi-stage
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ricardo Noriega", "Alex Brooks"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:43:26Z
video_id: Mm6BGbz9K7Q
url: https://www.youtube.com/watch?v=Mm6BGbz9K7Q
youtube_url: https://www.youtube.com/watch?v=Mm6BGbz9K7Q
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics"]
transcript: false
---

# Prefix Caching for Autoregressive Stages in Multi-Stage Pipelines - Ricardo Noriega & Alex Brooks

**Ricardo Noriega, Alex Brooks**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=Mm6BGbz9K7Q) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Prefix Caching for Autoregressive Stages in Multi-Stage Pipelines - Ricardo Noriega & Alex Brooks

In autoregressive generation, caching is critical to avoid redundant computation. Transformer-based models benefit greatly from the KV cache, which has since been extended for multi-request serving systems, such as prefix caching in vLLM.

However, these approaches are largely designed to support transformer-based models that generate outputs autoregressively. Integrating such approaches into systems generating multimodal outputs, e.g., vLLM-Omni, is nontrivial, since models may be composed of multi-stage pipelines, and prefix caching may not be directly applicable to all approaches (e.g., diffusion).

This talk explores "Automatic Prefix Caching for Stage Outputs" in vLLM-Omni, a non-invasive approach for extending vLLM's prefix caching in the context of multi-stage models while minimizing GPU memory cost. This is done by aligning external CPU tensor caches with vLLM's native block management. We also show how vLLM-Omni dynamically discovers cacheable tensors, removing the need for manual configurations.

Attendees will gain insights into multi-stage inference memory management and how prefix caching of autoregressive stage outputs can accelerate multi-stage pipelines.
