---
id: yGBaxXyJII4
title: "DeepSpeed at the Frontier: Community-Driven Optimizations for State-of-the-Art Train... - M. Tanaka"
slug: deepspeed-at-the-frontier-community-driven-optimizations
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["M. Tanaka"]
channel: "PyTorch Foundation"
duration_min: 16
published_at: 2026-12-14T00:12:30Z
video_id: yGBaxXyJII4
url: https://www.youtube.com/watch?v=yGBaxXyJII4
youtube_url: https://www.youtube.com/watch?v=yGBaxXyJII4
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: false
---

# DeepSpeed at the Frontier: Community-Driven Optimizations for State-of-the-Art Train... - M. Tanaka

**M. Tanaka**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=yGBaxXyJII4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

DeepSpeed at the Frontier: Community-Driven Optimizations for State-of-the-Art Training Performance - Masahiro Tanaka, DeepSpeed team

DeepSpeed is a pioneering distributed training framework built on top of PyTorch, combining performance and scalability with ease of use. It has over 43,000 GitHub stars and one million+ monthly PyPI downloads. DeepSpeed now delivers performance competitive with other state-of-the-art frameworks on frontier models, with just a configuration change. This talk presents the key recent optimizations and benchmark results.
Best known for ZeRO, DeepSpeed has since added expert, sequence, and tensor parallelism (AutoEP, AutoSP, AutoTP) that compose with ZeRO and work with a wide range of models, including many Hugging Face models. Much of this progress has come from contributions by researchers and engineers across many organizations. AutoEP, for instance, brings optimized kernels and communication to large-scale MoE training, while DeepCompile optimizes communication scheduling and memory offloading at the compiler level using torch.compile. This success reflects DeepSpeed's open development, which draws a wide variety of contributions, including experimental and research-oriented features.
