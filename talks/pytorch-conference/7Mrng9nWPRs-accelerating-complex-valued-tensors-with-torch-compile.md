---
id: 7Mrng9nWPRs
title: "Accelerating Complex-Valued Tensors With Torch.compile - Hameer Abbasi, OpenTeams Inc."
slug: accelerating-complex-valued-tensors-with-torch-compile
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Hameer Abbasi"]
channel: "PyTorch Foundation"
duration_min: 13
published_at: 2026-04-20T20:21:00Z
video_id: 7Mrng9nWPRs
url: https://www.youtube.com/watch?v=7Mrng9nWPRs
youtube_url: https://www.youtube.com/watch?v=7Mrng9nWPRs
tags: []
topics: ["Science, healthcare & applied ML"]
transcript: false
---

# Accelerating Complex-Valued Tensors With Torch.compile - Hameer Abbasi, OpenTeams Inc.

**Hameer Abbasi**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=7Mrng9nWPRs) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Accelerating Complex-Valued Tensors With Torch.compile - Hameer Abbasi, OpenTeams Inc.

torch.compile has been invaluable in accelerating many machine learning and scientific computing workflows. It has become a one-shot way to get free performance for many kinds of programs and models.

However, it comes with its own set of limitations. One of these limitations is that, for a long time, torch.compile didn't accept complex-valued tensors. These tensors have many uses, from quantum mechanics to simplifying the physics for world models. Support for such tensors would accelerate many of these workflows.

In this talk, we will take a journey into the current progress for supporting such tensors in torch.compile; some of the encountered challenges and what we hope to achieve, including some side-benefits for reducing binary size by JIT-ing kernels on demand.
