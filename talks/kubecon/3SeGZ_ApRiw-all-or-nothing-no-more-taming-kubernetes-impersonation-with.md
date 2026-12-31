---
id: 3SeGZ_ApRiw
title: "All-or-Nothing No More: Taming Kubernetes Impersonation With Granular Controls - Jian Qiu"
slug: all-or-nothing-no-more-taming-kubernetes-impersonation-with
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Jian Qiu"]
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-09-24T20:34:16Z
video_id: 3SeGZ_ApRiw
url: https://www.youtube.com/watch?v=3SeGZ_ApRiw
youtube_url: https://www.youtube.com/watch?v=3SeGZ_ApRiw
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# All-or-Nothing No More: Taming Kubernetes Impersonation With Granular Controls - Jian Qiu

**Jian Qiu**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=3SeGZ_ApRiw) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Kubernetes impersonation lets one identity act as another, but today it's all-or-nothing — an impersonator gains the target's full privileges, often exceeding what's actually needed.
KEP-5284 introduces constrained impersonation, allowing clusters to enforce least-privilege identity delegation by restricting both who can be impersonated and what actions the
impersonator may perform. This unlocks safer patterns for real-world use cases: per-node agents like CSI or CNI plugins that need to impersonate a node but are restricted to only their
required actions, and deputy controllers that securely proxy user operations without inheriting full privileges. Now in beta, we'll walk through the newly introduced authorization
verbs, how constrained impersonation is designed to scale, adoption status from early adopters, and practical guidance for migrating from unrestricted impersonation.
