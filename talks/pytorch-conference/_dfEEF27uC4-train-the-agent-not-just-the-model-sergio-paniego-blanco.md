---
id: _dfEEF27uC4
title: "Train the Agent, Not Just the Model - Sergio Paniego Blanco"
slug: train-the-agent-not-just-the-model-sergio-paniego-blanco
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Sergio Paniego Blanco"]
channel: "PyTorch Foundation"
duration_min: 33
published_at: 2026-11-12T15:43:26Z
video_id: _dfEEF27uC4
url: https://www.youtube.com/watch?v=_dfEEF27uC4
youtube_url: https://www.youtube.com/watch?v=_dfEEF27uC4
tags: []
topics: ["Agents & orchestration", "Training, fine-tuning & model building"]
transcript: false
---

# Train the Agent, Not Just the Model - Sergio Paniego Blanco

**Sergio Paniego Blanco**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `33 min`

[Watch the recording](https://www.youtube.com/watch?v=_dfEEF27uC4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Train the Agent, Not Just the Model - Sergio Paniego Blanco

Frontier agents are so capable partly because the model was trained using the very harness it runs in. In this talk, we show, hands-on, how to train open agents end-to-end, using SFT and GRPO in agentic settings, with real code and examples for each stage.

We start with SFT on frontier agent traces, focusing on what agent trajectories look like and what a smaller open model learns from them. We then move to GRPO for tool use, where the model learns through real online interaction with an RL environment we run and control, guided by reward signals.

The final and main focus is harness-driven training. Instead of training the model to call tools directly, a full harness runs inside the training environment and owns its internal loop. We show how we manage episode boundaries in TRL, Hugging Face's PyTorch-native post-training library, rewarding the agent on its results.

You will leave knowing when to use each approach and how to apply it to your own agents with open tools.
