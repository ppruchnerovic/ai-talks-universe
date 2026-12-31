---
id: z9Zks3Iv6MA
title: "When Rollout and Training Disagree: Lessons from Building a... - Neiwen Ling & Tianle Zhong"
slug: when-rollout-and-training-disagree-lessons-from-building-a
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Neiwen Ling", "Tianle Zhong"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:43:26Z
video_id: z9Zks3Iv6MA
url: https://www.youtube.com/watch?v=z9Zks3Iv6MA
youtube_url: https://www.youtube.com/watch?v=z9Zks3Iv6MA
tags: []
topics: ["Enterprise adoption & strategy", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# When Rollout and Training Disagree: Lessons from Building a... - Neiwen Ling & Tianle Zhong

**Neiwen Ling, Tianle Zhong**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=z9Zks3Iv6MA) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

When Rollout and Training Disagree: Lessons from Building a Mismatch-Free RL Engine - Neiwen Ling & Tianle Zhong

Modern LLM reinforcement learning systems often split rollout generation and policy optimization across different execution stacks: inference engines generate samples, while training stacks such as FSDP recompute log-probabilities and update the policy. This separation improves throughput, but it can introduce Training–Inference Mismatch (TIM), where rollout and training paths assign different token probabilities to the same sequence under the same model weights.

In this talk, we share lessons from building VeXact, an open-source, a mismatch-free rollout backend used by verl-based LLM RL training to align rollout log-probabilities with the training path. Using VeXact as a diagnostic baseline, we show that small token-level numerical disagreements are not benign: they can independently destabilize LLM RL, alter the effective PPO/GRPO optimization objective. We will discuss practical takeaways for developers building RL post-training systems, including how to reason about numerical consistency, batch-invariant kernels, rollout/training alignment, and the limits of post-hoc algorithmic fixes.
