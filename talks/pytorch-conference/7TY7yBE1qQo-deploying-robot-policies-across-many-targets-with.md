---
id: 7TY7yBE1qQo
title: "Deploying Robot Policies Across Many Targets with ExecuTorch - Anthony Shoumikhin & Jacob Szwejbka"
slug: deploying-robot-policies-across-many-targets-with
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Anthony Shoumikhin", "Jacob Szwejbka"]
channel: "PyTorch Foundation"
duration_min: 28
published_at: 2026-11-12T15:43:48Z
video_id: 7TY7yBE1qQo
url: https://www.youtube.com/watch?v=7TY7yBE1qQo
youtube_url: https://www.youtube.com/watch?v=7TY7yBE1qQo
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: false
---

# Deploying Robot Policies Across Many Targets with ExecuTorch - Anthony Shoumikhin & Jacob Szwejbka

**Anthony Shoumikhin, Jacob Szwejbka**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=7TY7yBE1qQo) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Deploying Robot Policies Across Many Targets with ExecuTorch - Anthony Shoumikhin & Jacob Szwejbka

Robotics teams are rapidly adopting learned policies like ACT, diffusion policies, and compact Vision-Language-Action models. The bottleneck is shifting from training to deployment: getting a PyTorch policy into a real control loop demands predictable latency, bounded memory, and hardware-specific acceleration, and today that usually means custom export scripts, Python services, ROS glue, and per-target rework for every accelerator.
This talk presents ExecuTorch as a production deployment layer for robot policies. You keep policy creation in ecosystems like LeRobot, Physical AI Studio, OpenVLA, and Octo, and use ExecuTorch for portable artifacts, backend delegation, memory planning, and runtime integration. We take one policy end-to-end, then show the same recipe transfers across common robotics hardware through existing backends: TensorRT/CUDA for NVIDIA and Jetson, OpenVINO for Intel edge, XNNPACK for CPU and ARM fallback, and Cortex-M for microcontroller-class components.
The result is a deployment path you can follow without rebuilding the stack for every robot: train or fine-tune, export, run locally, measure real latency and memory, and integrate into the runtime.
