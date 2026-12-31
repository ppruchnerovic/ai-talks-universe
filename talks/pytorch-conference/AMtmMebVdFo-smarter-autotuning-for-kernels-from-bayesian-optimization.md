---
id: AMtmMebVdFo
title: "Smarter Autotuning for Kernels: From Bayesian Optimization to... - Jongsok Choi & Ethan Che"
slug: smarter-autotuning-for-kernels-from-bayesian-optimization
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Jongsok Choi", "Ethan Che"]
channel: "PyTorch Foundation"
duration_min: 26
published_at: 2026-11-12T15:40:19Z
video_id: AMtmMebVdFo
url: https://www.youtube.com/watch?v=AMtmMebVdFo
youtube_url: https://www.youtube.com/watch?v=AMtmMebVdFo
tags: []
topics: ["Classic ML & data science", "Inference, serving & GPU infra"]
transcript: false
---

# Smarter Autotuning for Kernels: From Bayesian Optimization to... - Jongsok Choi & Ethan Che

**Jongsok Choi, Ethan Che**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=AMtmMebVdFo) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Smarter Autotuning for Kernels: From Bayesian Optimization to LLM-Guided Search in Helion DSL - Jongsok Choi & Ethan Che

Autotuning is the backbone of Helion — PyTorch's DSL for authoring performant and portable ML kernels. Every Helion kernel is tuned across a vast, high-dimensional configuration space to achieve peak performance on heterogeneous hardware. This talk presents two major leaps in autotuning that have transformed Helion's compile-time story:

LFBO (Likelihood-Free Bayesian Optimization): A machine-learning-guided search that uses a lightweight Random Forest classifier trained on-the-fly to intelligently filter candidate configurations, reducing autotuning time by 36.5% while improving kernel performance by 2.6% on NVIDIA B200.

LLM-Guided Autotuning: A novel approach that leverages LLMs' knowledge of GPU programming to propose high-quality configurations in seconds, achieving up to 10X faster tuning time on NVIDIA B200. We combine the best of both worlds with the LLM-Seeded Hybrid Search, which uses the LLM to quickly get to a performant configuration, then uses the LFBO Search for the fine-grained search.

We share the evolution from Random Search, LFBO Search, to LLM-Guided searches, with concrete results across kernel families tested on H100 and B200 GPUs.
