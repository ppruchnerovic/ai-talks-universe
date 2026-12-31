---
id: N9yVL4Aqq4Q
title: "Training on AWS Trainium via TorchNeuron: TorchTitan and... - Maen Suleiman & Michael Benayoun"
slug: training-on-aws-trainium-via-torchneuron-torchtitan-and
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Maen Suleiman", "Michael Benayoun"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:40:49Z
video_id: N9yVL4Aqq4Q
url: https://www.youtube.com/watch?v=N9yVL4Aqq4Q
youtube_url: https://www.youtube.com/watch?v=N9yVL4Aqq4Q
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: false
---

# Training on AWS Trainium via TorchNeuron: TorchTitan and... - Maen Suleiman & Michael Benayoun

**Maen Suleiman, Michael Benayoun**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=N9yVL4Aqq4Q) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Training on AWS Trainium via TorchNeuron: TorchTitan and Hugging Face Transformers v5 - Maen Suleiman & Michael Benayoun

TorchNeuron, the native PyTorch backend for AWS Trainium, makes Trainium a PyTorch device, so PyTorch training libraries run on it.

TorchTitan, PyTorch's native distributed training framework, runs on Trainium through TorchNeuron. We show how TorchNeuron enabled that integration and the work it took to enable TorchTitan on Trainium. We then cover what TorchTitan supports there today (eager mode and torch.compile, FSDP, tensor parallelism, distributed checkpointing) and the training use cases it enables, from pre-training to post-training.

Hugging Face Transformers v5 trains on Trainium through its standard APIs. We show how to fine-tune a Hub model with Transformers, TRL and PEFT, and how kernels from the Hugging Face kernel hub apply through kernelize().

We close on what hardware-portable training means when you actually try it.
