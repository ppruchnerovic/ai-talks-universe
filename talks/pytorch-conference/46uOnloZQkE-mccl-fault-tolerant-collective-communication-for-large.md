---
id: 46uOnloZQkE
title: "MCCL: Fault-Tolerant Collective Communication for Large-Scale GPU Training - Ben Carver"
slug: mccl-fault-tolerant-collective-communication-for-large
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ben Carver"]
channel: "PyTorch Foundation"
duration_min: 27
published_at: 2026-11-12T15:43:26Z
video_id: 46uOnloZQkE
url: https://www.youtube.com/watch?v=46uOnloZQkE
youtube_url: https://www.youtube.com/watch?v=46uOnloZQkE
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# MCCL: Fault-Tolerant Collective Communication for Large-Scale GPU Training - Ben Carver

**Ben Carver**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=46uOnloZQkE) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

MCCL: Fault-Tolerant Collective Communication for Large-Scale GPU Training - Ben Carver

As AI training workloads scale to tens of thousands of GPUs, hardware failure has become a routine operating condition rather than an exception. Traditional collective communication libraries, which rely on static communicator membership, force costly, full-job restarts whenever a failure occurs. This talk introduces the topic of large-scale training using the Meta Collective Communication Library (MCCL), an open-source, fault-tolerant C++ library designed and developed at Meta to address these challenges.

MCCL redefines the communication lifecycle by treating hardware failure as a first-class design principle, enabling dynamic communicator reconfiguration (shrinking and growing as ranks fail or recover) without interrupting the overall training job. We will demonstrate how MCCL integrates with Torchcomms to provide production-grade, fault-tolerant collective operations, including AllReduce and Send/Recv, while maintaining performance parity with industry standards like NCCL. Attendees will learn about MCCL’s architecture and how to implement robust training loops that recover gracefully from infrastructure instability.
