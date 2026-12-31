---
id: JnrlYu__I9Y
title: "From Fragmented AI to End-to-End Radiology Reports:... - J Deonarine, Khushboo Rathi & Eric Karl"
slug: from-fragmented-ai-to-end-to-end-radiology-reports-j
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["J Deonarine"]
channel: "PyTorch Foundation"
duration_min: 21
published_at: 2026-11-12T15:40:18Z
video_id: JnrlYu__I9Y
url: https://www.youtube.com/watch?v=JnrlYu__I9Y
youtube_url: https://www.youtube.com/watch?v=JnrlYu__I9Y
tags: []
topics: ["Science, healthcare & applied ML"]
transcript: false
---

# From Fragmented AI to End-to-End Radiology Reports:... - J Deonarine, Khushboo Rathi & Eric Karl

**J Deonarine**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=JnrlYu__I9Y) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

From Fragmented AI to End-to-End Radiology Reports: Scalable Clinical LLMs with TorchTitan - J Deonarine, Khushboo Rathi & Eric Karl

Hundreds of FDA-cleared deep learning models assist radiologists, yet many clinicians report these tools increase workload and diagnostic uncertainty by producing fragmented outputs. As one clinician noted, “Now I have to review the X-ray and multiple AI outputs—this adds time and confusion.”

We present an alternative paradigm: generating a complete radiology report draft end-to-end to directly augment clinical workflow. Our initial system, a long-sequence (~500K context) ViT–RoBERTa encoder–decoder, is deployed in clinical practice with peer-reviewed validation.

We describe our transition to a decoder-only architecture built on TorchTitan, improving inference efficiency and enabling scalable training via model/data parallelism, robust checkpointing, and fault tolerance (TorchFT). By replacing image tokens with DINO-based embeddings and eliminating the encoder, we achieve comparable performance while reducing training time on tightly-optimized Dell infrastructure from ~6 weeks on 32 H100s to ~1 week on 4 H100s.

We share practical lessons on scaling multimodal training, and demonstrate improved workflow, reduced diagnostic ambiguity, and real-world clinical impact
