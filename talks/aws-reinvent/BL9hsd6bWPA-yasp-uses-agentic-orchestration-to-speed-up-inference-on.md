---
id: BL9hsd6bWPA
title: "Yasp uses agentic orchestration to speed up inference on AWS Trainium"
slug: yasp-uses-agentic-orchestration-to-speed-up-inference-on
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 17
published_at: 2026-12-14T10:23:21Z
video_id: BL9hsd6bWPA
url: https://www.youtube.com/watch?v=BL9hsd6bWPA
youtube_url: https://www.youtube.com/watch?v=BL9hsd6bWPA
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "aim3335", "re:invent 2026", "reza rahimi"]
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: false
---

# Yasp uses agentic orchestration to speed up inference on AWS Trainium

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `17 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#aim3335` `#re:invent 2026` `#reza rahimi`

[Watch the recording](https://www.youtube.com/watch?v=BL9hsd6bWPA) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Porting a model to AWS Trainium is straightforward with TorchNeuron. Making it fast and deployable means connecting model-level decisions with kernel-level optimization. In this lightning talk, Yasp shows how an agentic, compiler-inspired orchestrator handles both. Starting from an AWS Neuron baseline, it converts the model’s graph into an intermediate representation. Agents generate a whole-graph megakernel where feasible, or split the graph into specialized NKI kernels. Each candidate is compiled, verified, benchmarked, and profiled on Trainium, with results steering the next iteration. The optimized kernels are reassembled into a PyTorch model, validated end to end, and prepared for inference engines.
