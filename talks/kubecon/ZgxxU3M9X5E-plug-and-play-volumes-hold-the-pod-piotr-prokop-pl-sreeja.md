---
id: ZgxxU3M9X5E
title: "Plug and Play Volumes, hold the Pod - Piotr Prokop PL & Sreeja Varnam, NVIDIA"
slug: plug-and-play-volumes-hold-the-pod-piotr-prokop-pl-sreeja
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 14
published_at: 2026-11-20T20:06:08Z
video_id: ZgxxU3M9X5E
url: https://www.youtube.com/watch?v=ZgxxU3M9X5E
youtube_url: https://www.youtube.com/watch?v=ZgxxU3M9X5E
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Plug and Play Volumes, hold the Pod - Piotr Prokop PL & Sreeja Varnam, NVIDIA

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=ZgxxU3M9X5E) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Plug and Play Volumes, hold the Pod - Piotr Prokop PL & Sreeja Varnam, NVIDIA

KubeVirt's Volume hotplug currently operates as a monolithic, tightly coupled lifecycle, making it difficult to customize or replace individual stages of the workflow. VEP-293 splits hotplug into three composable steps (delivery, attach, detach), enabling custom integrations that skip the per-volume pod and replace any step with an out-of-tree implementation.

NVIDIA's platform team has applied this model in interactive cloud gaming by extending its CSI plugin with a node-local API, allowing an on-node component to attach NVMe-over-Fabric or local volumes into a running VMI without a helper pod or Kubernetes API server traffic. The same operation can fan out a read-only PVC-backed dataset, such as an AI model, to multiple eligible VMs at once.

This talk will introduce attendees to a design using per-PV checkpoints, libvirt attach-device via virt-handler, to provide measured outcomes and will finalize by discussing open gaps and contribution opportunities.
