---
id: Xp0rZq-SAvk
title: "Integrating the IBM Spyre Accelerator - David Grove, Antoni Viros i Martin & Avery Blanchard"
slug: integrating-the-ibm-spyre-accelerator-david-grove-antoni
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["David Grove"]
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-11-12T15:41:28Z
video_id: Xp0rZq-SAvk
url: https://www.youtube.com/watch?v=Xp0rZq-SAvk
youtube_url: https://www.youtube.com/watch?v=Xp0rZq-SAvk
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Integrating the IBM Spyre Accelerator - David Grove, Antoni Viros i Martin & Avery Blanchard

**David Grove**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=Xp0rZq-SAvk) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Integrating the IBM Spyre Accelerator - David Grove, Antoni Viros i Martin & Avery Blanchard

Torch-Spyre is an open source project that provides a PyTorch PrivateUse1 device with OpenReg, including an Inductor backend, for the IBM Spyre Accelerator. IBM Spyre is a high-performance energy-efficient AI accelerator featuring 32 AI-optimized compute cores each with on-chip interconnect and compiler-managed scratchpad memory.

The IBM Spyre Accelerator can now run thousands of models from Hugging Face and vLLM, thanks to a deep integration with PyTorch enabled via the PrivateUse1 interface and Inductor. The talk will cover the state of the Torch-Spyre project, describe key functional enablement and performance improvements made in 2026 and contributions made back to PyTorch to enable such a tight integration.

Providing the expected PyTorch programming model and user experience on a dataflow accelerator while also achieving our performance goals was challenging.  We will discuss key items such as enabling device-specific tensor layouts and scratchpad optimized tiling, with an emphasis on how our solutions integrate with upstream PyTorch.  We hope this will be of interest to the community and enable other out-of-tree accelerators to more easily achieve deep PyTorch integration.
