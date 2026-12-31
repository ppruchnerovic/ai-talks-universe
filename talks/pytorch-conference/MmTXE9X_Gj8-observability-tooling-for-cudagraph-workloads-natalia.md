---
id: MmTXE9X_Gj8
title: "Observability Tooling for Cudagraph Workloads - Natalia Gimelshein & Driss Guessous"
slug: observability-tooling-for-cudagraph-workloads-natalia
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Natalia Gimelshein", "Driss Guessous"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:41:31Z
video_id: MmTXE9X_Gj8
url: https://www.youtube.com/watch?v=MmTXE9X_Gj8
youtube_url: https://www.youtube.com/watch?v=MmTXE9X_Gj8
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: false
---

# Observability Tooling for Cudagraph Workloads - Natalia Gimelshein & Driss Guessous

**Natalia Gimelshein, Driss Guessous**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=MmTXE9X_Gj8) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Observability Tooling for Cudagraph Workloads - Natalia Gimelshein & Driss Guessous

CPU overheads have become a particularly urgent problem with the Blackwell generation of GPU hardware. One of the most common ways of alleviating it is using cudagraphs. Pytorch has been working on improving overall UX with cudagraphs, this talk will focus on observability improvements.

Cudagraph profilea look bare - just the kernels, no detailed information present in regular profiles

Cudagraphs exacerbate already existing visualization inconveniences - overlapping kernels get dropped from profiles, stream assignments are garbled. Tracking memory used by cudagraphs is inconvenient because it goes to a separate pool and existing visualizations don’t handle it properly.

Cudagraphs also have one important advantage - we replay the same captured work. If we capture enough information during graph capture time, we will be able to cross reference it later to the runtime information collected during replay.

We will discuss what utilities pytorch provides to make profiling and monitoring runtime performance and memory usage of cudagraph workloads as information-rich as possible, with as low overhead as possible, including nearly zero-overhead always on monitoring.
