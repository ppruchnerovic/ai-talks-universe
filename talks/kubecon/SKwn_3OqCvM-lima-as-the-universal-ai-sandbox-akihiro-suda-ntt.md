---
id: SKwn_3OqCvM
title: "Lima as the Universal AI Sandbox - Akihiro Suda, NTT"
slug: lima-as-the-universal-ai-sandbox-akihiro-suda-ntt
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Akihiro Suda"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T20:15:02Z
video_id: SKwn_3OqCvM
url: https://www.youtube.com/watch?v=SKwn_3OqCvM
youtube_url: https://www.youtube.com/watch?v=SKwn_3OqCvM
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Lima as the Universal AI Sandbox - Akihiro Suda, NTT

**Akihiro Suda**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=SKwn_3OqCvM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Lima as the Universal AI Sandbox - Akihiro Suda, NTT

Lima (Linux Machines) was originally designed in 2021 as ""Linux-on-Mac"" for running containers.
Later it was redesigned to support non-Mac host operating systems and non-container workloads.
In 2026, it even gained support for non-Linux guest operating systems, including macOS and Windows.

Now Lima can run almost any guest OS on any host OS.
This is particularly useful for sandboxing AI agent workloads: even if an agent is deceived by malicious instructions found on the Internet (e.g., fake package installations), any potential damage is confined within the VM or limited to the files explicitly mounted from the host.

Meet us in this session to learn about the use cases and recent updates:

v2.0:
- Plugin infrastructure
- GPU acceleration
- MCP server

v2.1:
- macOS guests
- FreeBSD guests
- Improved CLI UX for running AI agents

v2.2:
- Windows guests

v2.3 (planned):
- Windows-native VM driver

Project website: https://lima-vm.io/
