---
id: vKT0E_CcVXI
title: "Open Source Reinforcement Learning with Agent Harnesses - Ben Burtenshaw"
slug: open-source-reinforcement-learning-with-agent-harnesses-ben
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ben Burtenshaw"]
channel: "PyTorch Foundation"
duration_min: 21
published_at: 2026-11-12T15:41:30Z
video_id: vKT0E_CcVXI
url: https://www.youtube.com/watch?v=vKT0E_CcVXI
youtube_url: https://www.youtube.com/watch?v=vKT0E_CcVXI
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Open Source Reinforcement Learning with Agent Harnesses - Ben Burtenshaw

**Ben Burtenshaw**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=vKT0E_CcVXI) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Open Source Reinforcement Learning with Agent Harnesses - Ben Burtenshaw

I maintain OpenEnv, an interoperability layer that standardizes how reinforcement learning environments are published, deployed, and consumed. It is co-owned by Hugging Face, Meta, Unsloth, Prime Intellect, Modal, Nvidia, and Mercor, and others.

An RL environment is the system an agent acts in and gets feedback from. Like a terminal, a browser, a game, an API. Frontier labs train models with their harness, so the two fit together like hand and glove. The open ecosystem is way more diverse. Model, harness, and trainer are vendored separately, with no shared way to publish an environment and run it against an arbitrary trainer and harness combination.

OpenEnv fills that gap. Environments expose a consistent API, serve over HTTP or WebSocket, package with Docker, and speak MCP. Harness, trainer, evals, and reward definitions stay in their respective libraries, such as TRL, verifiers, and harbor.

This talk shows the interface end to end, why it stops short of reward, and how it lowers the barrier to RL. A developer with one GPU can fork an environment, run it locally, train against it, and contribute it back.

You will leave this talk able to do the same, with a demo to try out.
