---
id: 6d2BbUK9l7A
title: "Torchtitan RL: A Unified and Extensible Training Framework for... - Felipe Mello & Jiani Wang"
slug: torchtitan-rl-a-unified-and-extensible-training-framework
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Felipe Mello", "Jiani Wang"]
channel: "PyTorch Foundation"
duration_min: 20
published_at: 2026-11-12T15:43:26Z
video_id: 6d2BbUK9l7A
url: https://www.youtube.com/watch?v=6d2BbUK9l7A
youtube_url: https://www.youtube.com/watch?v=6d2BbUK9l7A
tags: []
topics: ["Agents & orchestration", "Training, fine-tuning & model building"]
transcript: false
---

# Torchtitan RL: A Unified and Extensible Training Framework for... - Felipe Mello & Jiani Wang

**Felipe Mello, Jiani Wang**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=6d2BbUK9l7A) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Torchtitan RL: A Unified and Extensible Training Framework for Agentic Tasks - Felipe Mello & Jiani Wang

Asynchronous RL is fundamental for training agents to invoke tools, execute code, and learn over long horizons. Yet such systems are notoriously unstable at frontier scale. The instability stems from two systemic problems: keeping training and generation numerically aligned, and keeping this sophisticated distributed stack easy to reason about and experiment with.

For numerical mismatch, TorchTitan RL starts from first principles: one model definition for training and generation. Many RL stacks decouple them into separate implementations with different parallelism, kernels and definitions; even synchronized weights can produce different token probabilities. A shared definition enables an on-policy, bitwise-reproducible mode, so researchers can isolate reward and task design from system artifacts.

To address infrastructure complexity, TorchTitan RL provides a hackable, forkable stack. Grounded in the expertise from TorchTitan’s large-scale trainer, we design for cleanness and extensibility. This improves research velocity by making it easier to focus on the task at hand.

In this talk, we will cover the system design, results and evaluation methodology.
