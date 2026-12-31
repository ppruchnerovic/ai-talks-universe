---
id: viupYS-HSUE
title: "Accelerating Sequential Recommender Models in the PyTorch Ecosystem - Zan Huang & Jiayu Sun, NVIDIA"
slug: accelerating-sequential-recommender-models-in-the-pytorch
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Zan Huang", "Jiayu Sun"]
channel: "PyTorch Foundation"
duration_min: 34
published_at: 2026-09-24T20:34:22Z
video_id: viupYS-HSUE
url: https://www.youtube.com/watch?v=viupYS-HSUE
youtube_url: https://www.youtube.com/watch?v=viupYS-HSUE
tags: []
topics: ["Classic ML & data science", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Accelerating Sequential Recommender Models in the PyTorch Ecosystem - Zan Huang & Jiayu Sun, NVIDIA

**Zan Huang, Jiayu Sun**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `34 min`

[Watch the recording](https://www.youtube.com/watch?v=viupYS-HSUE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Accelerating Sequential Recommender Models in the PyTorch Ecosystem - Zan Huang & Jiayu Sun, NVIDIA

Sequential recommendation models share a natural connection with large language models in use of self-attention, yet production recommendation systems introduce meaningful differences that are often underappreciated.

We begin with SASRec, one of the earliest Transformer decoder-based sequential recommenders, walking through its rewrite from TensorFlow to PyTorch - highlighting how PyTorch reduced modeling complexity and surfacing the gaps between academic prototypes and production systems.

We then examine HSTU, an attention operator for sequential recommendation at scale: what makes its attention pattern structurally different from standard Transformer attention, and key GPU insights - kernel fusion, variable-length sequences, and PyTorch integration via FBGEMM.

We close with a reflection on sequential recommendation and LLMs from modeling and systems perspectives, sharing observations on emerging trends and optimization strategies across recommendation workloads.
