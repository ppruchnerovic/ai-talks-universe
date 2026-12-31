---
id: IrNXmd61Dnk
title: "Who's Governing the GPU Lane? Policy as Code for AI... Ciara Stacke & Alessandro Fael Garcia, F5"
slug: who-s-governing-the-gpu-lane-policy-as-code-for-ai-ciara
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T20:13:15Z
video_id: IrNXmd61Dnk
url: https://www.youtube.com/watch?v=IrNXmd61Dnk
youtube_url: https://www.youtube.com/watch?v=IrNXmd61Dnk
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Who's Governing the GPU Lane? Policy as Code for AI... Ciara Stacke & Alessandro Fael Garcia, F5

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=IrNXmd61Dnk) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Who's Governing the GPU Lane? Policy as Code for AI Inference Traffic in Kubernetes - Ciara Stacke & Alessandro Fael Garcia, F5

Platform teams running AI on Kubernetes face a governance gap most tooling ignores. GPU-backed models get traffic they shouldn't. Tenant isolation breaks silently. Failover bypasses policy. Cost attribution doesn't exist. Nobody notices until the bill arrives, or the wrong model serves the wrong customer.

The culprit is the inference infrastructure layer: Gateway API and Inference Extension resources that route AI traffic, control which models are reachable, and isolate tenants.

This session shows platform engineers how to close the gap with Kubernetes-native policy-as-code. A technical demo walks through reusable admission-time patterns that transfer to any Gateway API implementation and policy engine.

Attendees leave with reusable governance patterns: tenant isolation guardrails for InferencePool and InferenceObjective, safe failover and model access controls, cost-aware GPU routing, and defense in depth that combines admission-time policy with runtime controllers.
