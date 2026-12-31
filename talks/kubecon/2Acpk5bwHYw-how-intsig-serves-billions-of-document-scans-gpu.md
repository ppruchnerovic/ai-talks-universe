---
id: 2Acpk5bwHYw
title: "How Intsig Serves Billions of Document Scans: GPU Virtualization at... Mengxuan Li & Walter Duan"
slug: how-intsig-serves-billions-of-document-scans-gpu
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-09-24T20:34:17Z
video_id: 2Acpk5bwHYw
url: https://www.youtube.com/watch?v=2Acpk5bwHYw
youtube_url: https://www.youtube.com/watch?v=2Acpk5bwHYw
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# How Intsig Serves Billions of Document Scans: GPU Virtualization at... Mengxuan Li & Walter Duan

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=2Acpk5bwHYw) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

How Intsig Serves Billions of Document Scans: GPU Virtualization at Scale with HAMi Mengxuan Li, Dynamia.ai & Walter Duan, intsig information co. ltd

Intsig built CamScanner (300M downloads) and runs one of China's busiest document processing platforms. Their GPU problem is unusual: they don't juggle dozens of models — they run one thing (OCR) at absurd concurrency across ~1,000 cards. The bottleneck isn't placement, it's queue time. People waiting in line.

They moved from Tencent QGPU to HAMi, the CNCF Sandbox project, and got virtualization, scheduling, and monitoring in one package. Queue times dropped. Utilization went up.

This isn't just an Intsig talk. HAMi runs in production at SF Express (GPU fleet cut from 1,400 to 1,000 cards), China Merchants Bank (10,000+ GPUs, utilization 20%→80%), NIO (10x CI efficiency), and ICBC (utilization 20%→70%). We'll share patterns that work and anti-patterns that waste money — like why slicing GPUs below 1/6 backfires.

A quick Chaterm demo closes the talk — Intsig's open-source AI terminal for GPU cluster ops in plain language.
