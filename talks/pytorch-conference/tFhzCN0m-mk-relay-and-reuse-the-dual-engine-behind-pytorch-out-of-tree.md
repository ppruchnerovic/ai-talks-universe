---
id: tFhzCN0m-mk
title: "Relay and Reuse: The Dual Engine Behind PyTorch Out-of-Tree Release Readiness - Zesheng Zong"
slug: relay-and-reuse-the-dual-engine-behind-pytorch-out-of-tree
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Zesheng Zong"]
channel: "PyTorch Foundation"
duration_min: 19
published_at: 2026-11-12T15:41:28Z
video_id: tFhzCN0m-mk
url: https://www.youtube.com/watch?v=tFhzCN0m-mk
youtube_url: https://www.youtube.com/watch?v=tFhzCN0m-mk
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Relay and Reuse: The Dual Engine Behind PyTorch Out-of-Tree Release Readiness - Zesheng Zong

**Zesheng Zong**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=tFhzCN0m-mk) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Relay and Reuse: The Dual Engine Behind PyTorch Out-of-Tree Release Readiness - Zesheng Zong

For heterogeneous accelerators, keeping pace with PyTorch's fast bi-monthly release cycle is a constant uphill battle. This session shares how we sustain high quality while shipping stable releases within a month of each upstream update.
Test Refactoring & Device-Agnostic Reuse: We show how instantiate_device_type_tests and dynamic skipping break the tie between tests and hardware. The payoff: 580K+ community test cases become reusable out of the box, giving full API semantic parity at almost no extra cost.
Cross-Repo CI Relay (CRCR) & Quality Gates: CRCR wires every PyTorch PR directly to accelerator code, co-compiling and testing both in real time. By validating upstream changes against the backend before they merge, it catches regressions at the source, easing adaptation and locking in post-release stability.
Together, reuse and cross-repo CI let an out-of-tree backend ship high-quality releases within 30 days.
Benefits: this blueprint lowers the barrier to hardware integration, while CRCR doubles as an early-warning system for PyTorch Core — flagging regressions before they spread, so every user gets the newest features at once, with no fragmentation.
