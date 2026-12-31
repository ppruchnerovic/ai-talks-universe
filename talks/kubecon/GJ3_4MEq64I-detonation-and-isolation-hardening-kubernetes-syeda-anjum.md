---
id: GJ3_4MEq64I
title: "Detonation and Isolation: Hardening Kubernetes... - Syeda Anjum, Kaslin Fields & Kavitha Rajendran"
slug: detonation-and-isolation-hardening-kubernetes-syeda-anjum
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Syeda Anjum"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 23
published_at: 2026-11-20T01:43:31Z
video_id: GJ3_4MEq64I
url: https://www.youtube.com/watch?v=GJ3_4MEq64I
youtube_url: https://www.youtube.com/watch?v=GJ3_4MEq64I
tags: []
topics: ["Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Detonation and Isolation: Hardening Kubernetes... - Syeda Anjum, Kaslin Fields & Kavitha Rajendran

**Syeda Anjum**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `23 min`

[Watch the recording](https://www.youtube.com/watch?v=GJ3_4MEq64I) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Detonation and Isolation: Hardening Kubernetes Runtimes for Agents - Syeda Anjum, Kaslin Fields, Google & Kavitha Rajendran, Google Cloud

Giving an AI agent access to terminal environments and code execution tools is mathematically necessary for advanced reasoning, yet systems-wise terrifying. A model capable of generating Python scripts to verify its own logic can accidentally drop production databases, exfiltrate environment credentials, or be exploited by prompt injection attacks. This session addresses the security mechanics of ‘The Secure Runtime’, illustrating how to safely isolate, govern, and audit code-executing agents on Kubernetes.

We detail the complete container security boundary designed for "untrusted" model execution. We explore the deployment of sandboxes to run the tool executions, redirecting and filtering application-level system calls in user space to block access to the underlying host kernel. Solve the cold-start challenge for pods with heavy libraries to re-initialized sandboxes instantly. Finally, we will showcase how to implement least-privilege principles by filtering agent intent dynamically.
