---
id: dBsV0xjwXWU
title: "Agile Readiness: Leveraging CI Relay and Full-Scale Test Reuse - Jiawei Li & Jingwei Huang, Huawei"
slug: agile-readiness-leveraging-ci-relay-and-full-scale-test
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Jiawei Li", "Jingwei Huang"]
channel: "PyTorch Foundation"
duration_min: 30
published_at: 2026-09-24T20:35:47Z
video_id: dBsV0xjwXWU
url: https://www.youtube.com/watch?v=dBsV0xjwXWU
youtube_url: https://www.youtube.com/watch?v=dBsV0xjwXWU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Agile Readiness: Leveraging CI Relay and Full-Scale Test Reuse - Jiawei Li & Jingwei Huang, Huawei

**Jiawei Li, Jingwei Huang**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=dBsV0xjwXWU) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Adapting to PyTorch’s rapid bi-monthly release cycle is a challenge for heterogeneous accelerators. This session shares Ascend’s practices in maintaining high quality while achieving stable releases within one month of upstream updates.

Test Refactoring & Device-Agnostic Reuse:Learn how we use instantiate_device_type_tests and dynamic skipping to decouple tests from hardware. This allows seamless reuse of 580K+ existing community test cases, ensuring full API semantic parity and feature validation at minimal cost.

Cross-Repo CI Relay (CRCR) & Quality Gates:We introduce the CRCR mechanism, enabling real-time co-compilation and testing between PyTorch PRs and accelerator code. By intercepting regressions during the PR stage, we mitigate version adaptation pressure and ensure rapid post-release stability.

Through automated test reuse and cross-repo CI, Ascend NPU delivers high-quality releases within 30 days, significantly enhancing user experience.
