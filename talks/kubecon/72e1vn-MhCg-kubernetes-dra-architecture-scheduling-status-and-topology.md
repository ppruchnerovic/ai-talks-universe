---
id: 72e1vn-MhCg
title: "Kubernetes DRA Architecture: Scheduling, Status, and Topology at Scale - Paco Xu & Kang Zhang"
slug: kubernetes-dra-architecture-scheduling-status-and-topology
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Paco Xu", "Kang Zhang"]
channel: "PyTorch Foundation"
duration_min: 34
published_at: 2026-09-24T20:34:16Z
video_id: 72e1vn-MhCg
url: https://www.youtube.com/watch?v=72e1vn-MhCg
youtube_url: https://www.youtube.com/watch?v=72e1vn-MhCg
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Kubernetes DRA Architecture: Scheduling, Status, and Topology at Scale - Paco Xu & Kang Zhang

**Paco Xu, Kang Zhang**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `34 min`

[Watch the recording](https://www.youtube.com/watch?v=72e1vn-MhCg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

AI/HPC workloads need more than “two GPUs”: they need GPUs, NICs, NUMA locality, and PCIe/fabric relationships. This session presents Kubernetes Dynamic Resource Allocation (DRA) in v1.36 as one architecture across entry points, resource modeling, scheduler allocation, binding, kubelet preparation, status, health, and access boundaries. One diagram shows how the main DRA KEPs(**14 DRA-related KEPs** were updated in v1.36 release cycle) fit together.

The focus is topology-aware scheduling for supernode systems, where NUMA, PCIe, NVLink, or fabric placement determines performance. We will also present an IMEX daemon/channel assignment case study: the design evolved from distributed status updates with conflicts, to centralized updates, and finally to distributed updates on a topology-aligned state object, reducing assignment latency from minutes to seconds at thousand-device scale.
