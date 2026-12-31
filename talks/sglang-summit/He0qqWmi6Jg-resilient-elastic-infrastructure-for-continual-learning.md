---
id: He0qqWmi6Jg
title: "Resilient, Elastic Infrastructure for Continual Learning | Linden Li | SGLang Summit 2026"
slug: resilient-elastic-infrastructure-for-continual-learning
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 26
published_at: 2026-12-03T21:13:55Z
video_id: He0qqWmi6Jg
url: https://www.youtube.com/watch?v=He0qqWmi6Jg
youtube_url: https://www.youtube.com/watch?v=He0qqWmi6Jg
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Resilient, Elastic Infrastructure for Continual Learning | Linden Li | SGLang Summit 2026

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=He0qqWmi6Jg) · [Conference site](https://www.lmsys.org/)

## Description

How do you keep a reinforcement learning run going when a grader goes down or a GPU fails mid-rollout? Linden Li of Applied Compute explains how his team uses stateless components, adds inference capacity during a run, and restarts workers using weights from nearby GPUs or NVMe storage.

Li then asks whether a model can learn from the requests it serves in production. He shows why the team records the tokens the model actually generated and compares methods for keeping training stable as the deployed model and the training model drift apart.

Chapters
00:00 Building models that improve through use
01:35 Larger models and longer agent rollouts
04:47 Failures across tools, graders and GPUs
08:31 The cost of training failures and restarts
11:03 Stateless systems and elastic inference capacity
12:44 Fast restarts, storage tiers and flexible placement
16:16 Learning directly from live deployments
17:59 Recording tokens to avoid training mismatch
19:42 Policy staleness and deployment importance sampling
21:44 Score centering and KL penalties for stable RL

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.
