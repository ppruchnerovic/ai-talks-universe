---
id: JWFr9IxkV9Y
title: "Understanding Modern Vision Language Models - Aastha Jhunjhunwala & Mark Moyou"
slug: understanding-modern-vision-language-models-aastha
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Aastha Jhunjhunwala", "Mark Moyou"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:40:18Z
video_id: JWFr9IxkV9Y
url: https://www.youtube.com/watch?v=JWFr9IxkV9Y
youtube_url: https://www.youtube.com/watch?v=JWFr9IxkV9Y
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: false
---

# Understanding Modern Vision Language Models - Aastha Jhunjhunwala & Mark Moyou

**Aastha Jhunjhunwala, Mark Moyou**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=JWFr9IxkV9Y) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Understanding Modern Vision Language Models - Aastha Jhunjhunwala & Mark Moyou

Are you using vision-language models in your agentic applications without really understanding how they work under the hood: why two models with nearly identical benchmark scores behave nothing alike, how training and inference actually differ, or how to fine-tune them efficiently across multiple GPUs?

In this talk, we deconstruct the architectures of five distinct open source models, walking through:
- How images are encoded into tokens
- How vision and language are fused inside the model, and why that choice drives serving cost more than parameter count does
- How models differ at training and inference time
- Fine-tuning efficiently: which layers to freeze and how to scale training across GPUs
- Serving in production: image-token blow-up, KV-cache pressure, throughput, and where tools like vLLM fit

Every design is grounded in real PyTorch. Drawing on our combined experience building, fine-tuning, and deploying these models in production, we share what the papers and model cards leave out about making VLMs work end to end.

You will leave with a solid understanding of modern vision-language models: how they work, how to customize them, and how to serve them in production.
