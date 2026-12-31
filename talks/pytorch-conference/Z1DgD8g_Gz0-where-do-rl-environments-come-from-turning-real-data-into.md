---
id: Z1DgD8g_Gz0
title: "Where Do RL Environments Come From? Turning Real Data into Tasks, Rewards... - S. Blanco & A. Kolavi"
slug: where-do-rl-environments-come-from-turning-real-data-into
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["S. Blanco", "A. Kolavi"]
channel: "PyTorch Foundation"
duration_min: 21
published_at: 2026-12-14T00:14:44Z
video_id: Z1DgD8g_Gz0
url: https://www.youtube.com/watch?v=Z1DgD8g_Gz0
youtube_url: https://www.youtube.com/watch?v=Z1DgD8g_Gz0
tags: []
topics: ["Evals, observability & reliability", "Training, fine-tuning & model building"]
transcript: false
---

# Where Do RL Environments Come From? Turning Real Data into Tasks, Rewards... - S. Blanco & A. Kolavi

**S. Blanco, A. Kolavi**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=Z1DgD8g_Gz0) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Where Do RL Environments Come From? Turning Real Data into Tasks, Rewards and Training - Sergio Paniego Blanco, Machine Learning Engineer, Hugging Face & Adithya S Kolavi, Research Engineer, Hugging Face

Frontier labs post-train models across thousands of RL environments. At their core, these environments expose two things: tasks for models to solve and verifiers that determine whether they succeed. The challenge is scaling both: generating diverse, high-quality tasks from real-world data and building robust verifiers that provide reliable rewards. Yet very little of this work is being done openly at scale.
We walk through four key decisions in building RL environments: choosing domains with real, verifiable data; turning that data into tasks with controlled difficulty; designing robust rewards that resist hacking; and packaging everything with OpenEnv and Harbor for scalable training and evaluation.
We then explore how these environments integrate with TRL for GRPO training, including agents running behind a proxy, and share practical examples across coding, games, multilingual OCR and speech, design, biology, and more, highlighting how the environments were built and what training showed.
All environments and recipes are open in FineEnvs: https://huggingface.co/FineEnvs
