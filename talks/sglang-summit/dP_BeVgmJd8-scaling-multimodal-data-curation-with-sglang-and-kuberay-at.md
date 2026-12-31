---
id: dP_BeVgmJd8
title: "Scaling Multimodal Data Curation with SGLang and KubeRay at Hark | Kai-Hsun Chen, Cindy Zhang"
slug: scaling-multimodal-data-curation-with-sglang-and-kuberay-at
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 10
published_at: 2026-12-10T22:38:45Z
video_id: dP_BeVgmJd8
url: https://www.youtube.com/watch?v=dP_BeVgmJd8
youtube_url: https://www.youtube.com/watch?v=dP_BeVgmJd8
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: false
---

# Scaling Multimodal Data Curation with SGLang and KubeRay at Hark | Kai-Hsun Chen, Cindy Zhang

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=dP_BeVgmJd8) · [Conference site](https://www.lmsys.org/)

## Description

How does Hark turn raw recordings, documents, and text into training data without leaving GPUs idle while a new replica starts? Kai-Hsun Chen and Cindy Zhang trace a request through Ray Serve, KubeRay, and the cluster scheduler. They show which parts of a cold start can be shortened by changing how images are unpacked, how weights reach the first GPU, and how later replicas reuse them. Examples include speech training data, embedding-based selection, and OCR for documents.

Chapters
00:00 Multimodal data curation at Hark
01:24 Coordinating a pipeline or calling a model endpoint
02:56 Scaling replicas across Kubernetes clusters
04:40 Where container image loading spends its time
05:56 Loading model weights into first and subsequent replicas
08:32 Speech, embeddings, and document OCR in production

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
