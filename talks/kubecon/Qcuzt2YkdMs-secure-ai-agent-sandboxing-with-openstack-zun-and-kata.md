---
id: Qcuzt2YkdMs
title: "Secure AI Agent Sandboxing With OpenStack Zun and Kata Container - Wenjie Bao, ZTE"
slug: secure-ai-agent-sandboxing-with-openstack-zun-and-kata
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Wenjie Bao"]
channel: "PyTorch Foundation"
duration_min: 28
published_at: 2026-09-24T20:35:02Z
video_id: Qcuzt2YkdMs
url: https://www.youtube.com/watch?v=Qcuzt2YkdMs
youtube_url: https://www.youtube.com/watch?v=Qcuzt2YkdMs
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Secure AI Agent Sandboxing With OpenStack Zun and Kata Container - Wenjie Bao, ZTE

**Wenjie Bao**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=Qcuzt2YkdMs) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

AI Agents are moving to production, but executing LLM-generated code securely at scale remains a critical gap for OpenStack-native environments. Rather than bolting on external services or accepting inadequate isolation, this session presents a secure sandbox built natively on OpenStack.
We’ll share how we combined Zun’s orchestration agility with Kata’s hardware-level isolation to run hundreds of ephemeral, untrusted execution environments, and how this security layer integrates with our broader Agent infrastructure for heterogeneous GPU scheduling and dynamic skill discovery.
This talk will walk through our end-to-end flow: how we leverage OpenStack Glance for sandbox image management, Neutron for isolated tenant networking, and Zun for container lifecycle orchestration; how Kata’s lightweight virtualization provides the hardware-level security boundary between untrusted agent code and the host.
