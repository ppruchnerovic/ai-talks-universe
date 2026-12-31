---
id: -Oo_ukwOJgE
title: "Accelerating RL With AgentCube: Cloud Native Multi-Agent Collaboration - Zhencheng Lee"
slug: accelerating-rl-with-agentcube-cloud-native-multi-agent
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Zhencheng Lee"]
channel: "PyTorch Foundation"
duration_min: 19
published_at: 2026-09-24T20:34:59Z
video_id: -Oo_ukwOJgE
url: https://www.youtube.com/watch?v=-Oo_ukwOJgE
youtube_url: https://www.youtube.com/watch?v=-Oo_ukwOJgE
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: false
---

# Accelerating RL With AgentCube: Cloud Native Multi-Agent Collaboration - Zhencheng Lee

**Zhencheng Lee**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=-Oo_ukwOJgE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Reinforcement learning workloads often require multiple agents to start concurrently, interact with environments, evaluate rewards, and iteratively update policies. However, Pod cold starts, runtime isolation, and lifecycle management can become bottlenecks for large-scale agent collaboration.

This demo shows how AgentCube provides Kubernetes-native runtime infrastructure for RL workflows. An RL controller creates multiple agent sessions through a unified API, while AgentCube rapidly provisions isolated Pod-based sandboxes using warm pools. The agents then collaborate to perform inference, tool invocation, code execution, and result processing before returning data for reward calculation and policy updates.

The demo will highlight fast startup, multi-agent coordination, session routing, elastic scaling, resource reuse, secure isolation, and automatic cleanup. By integrating with Kubernetes and Volcano scheduling, AgentCube enables high-concurrency, short-lived RL agent workloads with a serverless-like experience.

In order to facilitate networking and business relationships at the event, you may choose to visit a third party’s booth or access sponsored content. You are never required to visit third party booths or to access sponsored content. When visiting a booth or participating in sponsored activities, the third party will receive some of your registration data. This data includes your first name, last name, title, company, address, email, standard demographics questions (i.e. job function, industry), and details about the sponsored content or resources you interacted with. If you choose to interact with a booth or access sponsored content, you are explicitly consenting to receipt and use of such data by the third-party recipients, which will be subject to their own privacy policies.
