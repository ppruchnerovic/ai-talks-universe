---
id: 0OCPyTOcsl0
title: "How Far Are Open-Source LLMs from Running Real Kubernetes Operations? A... Hoon Jo, KubernetesLab"
slug: how-far-are-open-source-llms-from-running-real-kubernetes
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 30
published_at: 2026-11-20T20:10:28Z
video_id: 0OCPyTOcsl0
url: https://www.youtube.com/watch?v=0OCPyTOcsl0
youtube_url: https://www.youtube.com/watch?v=0OCPyTOcsl0
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# How Far Are Open-Source LLMs from Running Real Kubernetes Operations? A... Hoon Jo, KubernetesLab

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `30 min`

[Watch the recording](https://www.youtube.com/watch?v=0OCPyTOcsl0) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

How Far Are Open-Source LLMs from Running Real Kubernetes Operations? A 10-Scenario Benchmark - Hoon Jo, KubernetesLab

Most of the AI conversation in Kubernetes is about running LLMs on top of it. This session asks the opposite. Can an LLM run Kubernetes?

Operations teams now face a choice. They are being asked to bring AI into incident response while keeping cluster state inside the perimeter. A capable open-source LLM now runs on a single workstation, so the option exists. The question is whether the option is real.

This session answers with a published benchmark of 10 Kubernetes incident scenarios (crash loops, OOM kills, HPA misconfigurations), each scored by an Ops_Score where quality and safety gate the result and efficiency only adjusts it. The same benchmark already ran on today's leading agents, giving open-source families such as Gemma, Llama, and Qwen a bar to measure against.

Rather than crown a winner, the session maps the gap to that bar. The results show where open-source models hold up, where they fall short, and where they take unsafe actions an on-call engineer must override.
