---
id: t4rv3AYPYQY
title: "From PyTorch to the Edge: Agentic Synthesis of Inference Runtimes for... - Thomas Cottenier"
slug: from-pytorch-to-the-edge-agentic-synthesis-of-inference
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Thomas Cottenier"]
channel: "PyTorch Foundation"
duration_min: 33
published_at: 2026-11-12T15:43:26Z
video_id: t4rv3AYPYQY
url: https://www.youtube.com/watch?v=t4rv3AYPYQY
youtube_url: https://www.youtube.com/watch?v=t4rv3AYPYQY
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# From PyTorch to the Edge: Agentic Synthesis of Inference Runtimes for... - Thomas Cottenier

**Thomas Cottenier**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `33 min`

[Watch the recording](https://www.youtube.com/watch?v=t4rv3AYPYQY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

From PyTorch to the Edge: Agentic Synthesis of Inference Runtimes for Heterogeneous Hardware - Thomas Cottenier

For years we have built LLM inference runtimes as general-purpose infrastructure: a single stack, hand-tuned over many engineer-years, meant to serve every model and every target. This talk takes the opposite bet for the edge. We present an agentic harness that synthesizes bespoke runtimes per target, transforming PyTorch models through whatever pipeline the target requires: torch.export and ExecuTorch backends where they fit, torchao quantization and direct kernel generation where they do not. Each experiment is logged and reused, building a knowledge base that accelerates subsequent runs. We validate on Apple silicon, a heterogeneous CPU+GPU+NPU platform with strong optimized references (llama.cpp, MLX) to compare against. Agent-generated runtimes prove competitive across inference phases on Qwen 3; reproducing on Gemma 4 confirms the pipeline generalizes across models and lands faster using accumulated logs. We then target Arm hardware lacking any baseline, including Vulkan ML paths. Frameworks remain the substrate agents lower through, and bespoke generated runtimes reach targets specialization never could.
