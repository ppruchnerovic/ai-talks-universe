---
id: yQIrBIzmeBU
title: "Five Bottlenecks, Five Fixes: Systematic Performance... - Paulo Aragao & Aravind Neelakantan"
slug: five-bottlenecks-five-fixes-systematic-performance-paulo
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Five Bottlenecks", "Paulo Aragao", "Aravind Neelakantan"]
channel: "PyTorch Foundation"
duration_min: 20
published_at: 2026-11-12T15:41:30Z
video_id: yQIrBIzmeBU
url: https://www.youtube.com/watch?v=yQIrBIzmeBU
youtube_url: https://www.youtube.com/watch?v=yQIrBIzmeBU
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Five Bottlenecks, Five Fixes: Systematic Performance... - Paulo Aragao & Aravind Neelakantan

**Five Bottlenecks, Paulo Aragao, Aravind Neelakantan**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=yQIrBIzmeBU) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Five Bottlenecks, Five Fixes: Systematic Performance Diagnosis for PyTorch Distributed Training - Paulo Aragao & Aravind Neelakantan

Performance tuning distributed PyTorch training shouldn't be dark art. We present a systematic diagnostic methodology backed by five real case studies: (1) DataLoader delivering 1.2% GPU utilization — 83x gain by switching to memory-mapped indexed binary format; (2) unnecessary pipeline stages in torchtitan causing 28% throughput loss; (3) why 0.4% network utilization with MoE expert parallelism is a pipeline bubble, not a network problem; (4) communication-compute overlap analysis comparing FSDP2 vs pipeline parallelism producing completely different torch.profiler traces on identical hardware; (5) achieving 6.8x end-to-end improvement through structured profiling for a production autonomous driving model.

Each case study maps to our diagnostic decision framework: compute-bound, memory-bound, communication-bound, or I/O-bound — with specific torch.profiler signatures, NCCL debug patterns, and targeted PyTorch-level fixes. You leave with a repeatable checklist applicable to any distributed training workload.
