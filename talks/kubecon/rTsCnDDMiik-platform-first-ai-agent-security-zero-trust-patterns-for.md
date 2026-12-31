---
id: rTsCnDDMiik
title: "Platform-First AI Agent Security: Zero-Trust Patterns for Kubernetes - Carlos Santana, AWS"
slug: platform-first-ai-agent-security-zero-trust-patterns-for
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Carlos Santana"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:03:00Z
video_id: rTsCnDDMiik
url: https://www.youtube.com/watch?v=rTsCnDDMiik
youtube_url: https://www.youtube.com/watch?v=rTsCnDDMiik
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Platform-First AI Agent Security: Zero-Trust Patterns for Kubernetes - Carlos Santana, AWS

**Carlos Santana**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=rTsCnDDMiik) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Platform-First AI Agent Security: Zero-Trust Patterns for Kubernetes - Carlos Santana, AWS

Every platform team faces the same challenge: securely running AI agents that execute arbitrary code with shell access. Most teams use ad-hoc containers with overprivileged secrets—a security nightmare.

This talk presents a production-validated zero-trust architecture using kubernetes-sigs/agent-sandbox with gVisor/Kata runtime enforcement, KRO for declarative abstractions, and GitOps provisioning. Security is layered: kernel-level syscall interception prevents escape even with root access; credential proxies eliminate secret exposure; NetworkPolicy blocks metadata endpoints; warm pools deliver sub-second startup without weakening boundaries.

Platform teams learn to define KRO-based CRDs that abstract consumers from rapid AI framework changes—when the underlying agentic stack evolves, the platform interface remains stable. Attendees discover why treating AI agents as untrusted tenants—not trusted services—is the only scalable security pattern. Built entirely on CNCF projects.
