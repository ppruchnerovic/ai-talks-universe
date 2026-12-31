---
id: w6RNO3uxw1g
title: "Advancing torch.compile for Verifiable Precision & Dynamic Shapes - Xiyuan Wang"
slug: advancing-torch-compile-for-verifiable-precision-dynamic
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Xiyuan Wang"]
channel: "PyTorch Foundation"
duration_min: 27
published_at: 2026-11-12T15:43:26Z
video_id: w6RNO3uxw1g
url: https://www.youtube.com/watch?v=w6RNO3uxw1g
youtube_url: https://www.youtube.com/watch?v=w6RNO3uxw1g
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Advancing torch.compile for Verifiable Precision & Dynamic Shapes - Xiyuan Wang

**Xiyuan Wang**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=w6RNO3uxw1g) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Advancing torch.compile for Verifiable Precision & Dynamic Shapes - Xiyuan Wang

This talk presents our work on two challenges for torch.compile with LLMs and multimodal models: precision verification — ensuring numerical consistency with eager execution over long training — and dynamic shape compilation — multimodal models use variable-length text, image, and audio inputs. We share our Ascend NPU benchmarks.
When torch.compile fuses and lowers operators, numerical differences can degrade model quality. Our three-level toolchain catches them: at the kernel level, we reconstruct fused kernels' FX graphs for bitwise comparison; at the module level, we instrument nn.Module hierarchies; at the full-model level, we support online training comparison. The toolchain auto-generates minimal reproducing test cases, cutting debugging from days to under a person-day. Dynamic shapes pervade multimodal models. On GPU, Inductor uses a single compilation pass with runtime dispatch. We integrate a Dynamic Virtual Machine (DVM) into Inductor: it compiles operators into compact bytecode at runtime in microseconds while preserving operator fusion. This allows multimodal models and LLMs with varying input lengths to enjoy full torch.compile optimization.
