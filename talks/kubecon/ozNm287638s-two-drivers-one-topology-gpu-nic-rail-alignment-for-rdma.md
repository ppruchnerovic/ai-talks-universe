---
id: ozNm287638s
title: "Two Drivers, One Topology: GPU:NIC Rail Alignment for RDMA VMs... Jian Li, Alay Patel & Kazuki Sato"
slug: two-drivers-one-topology-gpu-nic-rail-alignment-for-rdma
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 21
published_at: 2026-11-20T20:10:28Z
video_id: ozNm287638s
url: https://www.youtube.com/watch?v=ozNm287638s
youtube_url: https://www.youtube.com/watch?v=ozNm287638s
tags: []
topics: ["Governance, ethics & regulation", "Inference, serving & GPU infra"]
transcript: false
---

# Two Drivers, One Topology: GPU:NIC Rail Alignment for RDMA VMs... Jian Li, Alay Patel & Kazuki Sato

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=ozNm287638s) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Two Drivers, One Topology: GPU:NIC Rail Alignment for RDMA VMs with KubeVirt DRA - Jian Li, SK Telecom, Alay Patel, Nvidia & Kazuki Sato, NTT DOCOMO BUSINESS, Inc

A VM can receive the four GPUs and four RDMA NICs it asked for and still get a fraction of the RDMA bandwidth it paid for. What matters is the pairing: each GPU needs a NIC on its own rail, under the same PCIe root. For multi-site GPU clouds on KubeVirt, this alignment is mandatory for every RDMA-accelerated VM running distributed training, disaggregated inference, or GPUDirect Storage. Device plugins allocate GPUs and SR-IOV VFs separately and cannot express that one device must be chosen relative to another.

With a demo from our production GPU cloud, this talk shows how KubeVirt's DRA support can request a VM with GPU and NIC aligned on the PCIe root attribute, served by two drivers in a single ResourceClaim. The same path surfaces gaps in Multus DRA networking; we cover them and a proposed fix that keeps the existing CNI chain intact.
