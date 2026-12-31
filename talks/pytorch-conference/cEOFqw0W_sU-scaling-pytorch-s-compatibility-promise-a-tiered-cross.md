---
id: cEOFqw0W_sU
title: "Scaling PyTorch's Compatibility Promise: A Tiered Cross-Repository CI... - Subin George & Jewel K M"
slug: scaling-pytorch-s-compatibility-promise-a-tiered-cross
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Subin George", "Jewel K M"]
channel: "PyTorch Foundation"
duration_min: 13
published_at: 2026-11-12T15:40:18Z
video_id: cEOFqw0W_sU
url: https://www.youtube.com/watch?v=cEOFqw0W_sU
youtube_url: https://www.youtube.com/watch?v=cEOFqw0W_sU
tags: []
topics: ["Classic ML & data science", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Scaling PyTorch's Compatibility Promise: A Tiered Cross-Repository CI... - Subin George & Jewel K M

**Subin George, Jewel K M**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=cEOFqw0W_sU) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Scaling PyTorch's Compatibility Promise: A Tiered Cross-Repository CI Relay for Out-of-Tree Backends - Subin George & Jewel K M

The proliferation of hardware accelerators— NPUs, RISC-V processors, custom silicon— has expanded PyTorch far beyond its original foundation. Out-of-tree (OOT) backends maintain independent CI yet depend on upstream interface stability. Breaking changes are discovered only post-merge, imposing costly bisection and delayed releases. We present the Cross-Repository CI Relay (CRCR), a system that forwards PyTorch PR and push events to downstream repos in real time via a GitHub App, enabling compatibility validation before merge. A four-tier trust model (L1–L4) governs integration depth: event dispatch (L1), HUD-visible observability (L2), non-blocking PR checks (L3), and blocking merge prerequisites (L4). The architecture comprises a relay with allowlist-governed dispatch, an ingestion pipeline (DynamoDB, ClickHouse), and a Next.js visualization layer with per-backend dashboards and PR status panels. Security employs OIDC authentication, timing-safe token validation, and relay-verified trusted envelopes. Deployment with Ascend NPU and RISC-V backends reduces breakage detection from days to minutes. This pattern generalizes to any open-source ecosystem with growing out-of-tree plugins.
