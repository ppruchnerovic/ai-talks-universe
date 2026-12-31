---
id: HBMGH4uaKKo
title: "Beyond One Model per ... Weiqi Sun, Ratnopam Chakrabarti, Ajay Vohra, Vivek Kolasani & Felipe Garcia"
slug: beyond-one-model-per-weiqi-sun-ratnopam-chakrabarti-ajay
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 79
published_at: 2026-11-20T20:10:36Z
video_id: HBMGH4uaKKo
url: https://www.youtube.com/watch?v=HBMGH4uaKKo
youtube_url: https://www.youtube.com/watch?v=HBMGH4uaKKo
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond One Model per ... Weiqi Sun, Ratnopam Chakrabarti, Ajay Vohra, Vivek Kolasani & Felipe Garcia

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `79 min`

[Watch the recording](https://www.youtube.com/watch?v=HBMGH4uaKKo) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Beyond One Model per GPU: Agent-Driven Placement for Maximum GPU Utilization on Kubernetes - Weiqi Sun, NVIDIA, Ratnopam Chakrabarti, AWS, Ajay Vohra, AWS, Vivek Kolasani, NVIDIA & Felipe Garcia, NVIDIA

Inference clusters today waste expensive accelerators by handing each LLM a whole GPU, even when many models could safely share one. Runtimes such as vLLM and TensorRT-LLM happily run multiple workloads on the same device, but deciding which workloads belong together is a combinatorial decision that depends on each model's configuration and the traffic it actually sees.

This tutorial shows attendees how to delegate that decision to a closed-loop system. A long-running agent profiles each candidate workload in isolation under its target runtime and emits a typed characterization. A constraint solver consumes those characterizations and proposes a co-location plan. A Helm chart turns the plan into a fleet of pods served by whichever runtime each model prefers. Prometheus and DCGM watch the result and trigger re-planning when drift appears.

Attendees follow the chart end to end on a live cluster and leave with a reusable open-source pattern they can fork.
