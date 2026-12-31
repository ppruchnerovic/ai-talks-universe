---
id: gzga1kARmxI
title: "Pods Are Not Enough for AI Agents, Meet Agent-substrate - Christian Posta, Solo.io"
slug: pods-are-not-enough-for-ai-agents-meet-agent-substrate
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Christian Posta"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:04:24Z
video_id: gzga1kARmxI
url: https://www.youtube.com/watch?v=gzga1kARmxI
youtube_url: https://www.youtube.com/watch?v=gzga1kARmxI
tags: []
topics: ["Agents & orchestration"]
transcript: false
---

# Pods Are Not Enough for AI Agents, Meet Agent-substrate - Christian Posta, Solo.io

**Christian Posta**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=gzga1kARmxI) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Pods Are Not Enough for AI Agents, Meet Agent-substrate - Christian Posta, Solo.io

Kubernetes is not the right platform, out of the box, to run AI agents. AI agents are bursty, they are asynchronous, pause for LLM, user, and other agents, and resume potentially across workloads. Kubernetes needs a runtime layer on top to manage this unique set of characteristics. That's where the agent-substrate project comes in.

Agent-substrate is a layer that runs on top of Kubernetes that can dynamically schedule "actors" like AI agents to workloads and evict them when they pause thus making the workload reusable. The workloads that agent-substrate uses are hardened sandboxes like gvisor or FirecrackerVM. Agent-substrate can run on any Kubernetes distribution. This talk will deep dive agent-substrate and show how it can be used to run agents safely at scale in an agentic Kubernetes runtime like the CNCF kagent project.
