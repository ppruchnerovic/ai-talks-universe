---
id: tkfbQBJ6nSA
title: "TorchTitan for Post-Training: RL, Multimodal, and Small Open Models - Tianyu Liu, Meta"
slug: torchtitan-for-post-training-rl-multimodal-and-small-open
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["Tianyu Liu"]
channel: "PyTorch Foundation"
duration_min: 17
published_at: 2026-12-14T00:14:48Z
video_id: tkfbQBJ6nSA
url: https://www.youtube.com/watch?v=tkfbQBJ6nSA
youtube_url: https://www.youtube.com/watch?v=tkfbQBJ6nSA
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: false
---

# TorchTitan for Post-Training: RL, Multimodal, and Small Open Models - Tianyu Liu, Meta

**Tianyu Liu**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=tkfbQBJ6nSA) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

TorchTitan for Post-Training: RL, Multimodal, and Small Open Models - Tianyu Liu, Research Scientist, Meta

English with Bilingual English/Japanese Slides
Most teams don’t train from scratch: they take an open checkpoint and continue pretraining, fine-tune and run RL on it. TorchTitan is PyTorch’s native stack for all of these steps, with one model definition from Hugging Face checkpoint to RL.

This talk shows what that buys you: agentic RL where the trainer and the vLLM or SGLang engine run the same model code; LoRA, activation offload and MXFP8/NVFP4 training that fit an 816B model on an 8-GPU trainer; vision and audio models in the same loop, ending with multimodal LoRA RL on medical images. It closes with the other end of the scale, Megatron-level speed and a one-GPU way to plan 512-GPU runs, on whatever hardware you have.
