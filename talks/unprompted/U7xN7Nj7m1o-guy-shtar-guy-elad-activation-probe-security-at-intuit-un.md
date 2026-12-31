---
id: U7xN7Nj7m1o
title: "Guy Shtar & Guy Elad - Activation-Probe Security at Intuit | [un]prompted 2, 2026"
slug: guy-shtar-guy-elad-activation-probe-security-at-intuit-un
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Guy Shtar", "Guy Elad"]
channel: "unprompted"
duration_min: 24
published_at: 2026-11-24T20:04:06Z
video_id: U7xN7Nj7m1o
url: https://www.youtube.com/watch?v=U7xN7Nj7m1o
youtube_url: https://www.youtube.com/watch?v=U7xN7Nj7m1o
tags: []
topics: ["Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: false
---

# Guy Shtar & Guy Elad - Activation-Probe Security at Intuit | [un]prompted 2, 2026

**Guy Shtar, Guy Elad**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=U7xN7Nj7m1o) · [Conference site](https://unpromptedcon.org/)

## Description

Guy Shtar, AI Security & Safety Architect, GenAI Security, Threat Modeling, and AI-Assisted Risk Assessment, Intuit & Guy Elad, AI Science Tech Lead, AI Security, Intuit, speak at [un]prompted 2, 2026 on: Reading the Residual Stream: Productizing Activation-Probe Security at Intuit.

Production guardrails come in two flavors: LLM judges — a full autoregressive pass per check, and a judge that can itself be prompt-injected — and trained text classifiers: cheap, but blind to paraphrase, obfuscation, and image-borne attacks. This talk makes the case for a third path: generation-free guardrails. One forward pass through a small (2–4B) open-weight model, read its internal activations, classify them with lightweight probes — no tokens generated, no prompt to inject into, and the signal is what the model understood, not what the text says. We show how to build one: which signals to read, training probes with modest labeled data, and the engineering that makes it production-grade — activation extraction with early exit, cross-request GPU batching (~4.1s to under 820ms, bit-exact), calibration at sub-0.1% FPR. We compare against open detectors and frontier judges on 20+ public datasets, and share what broke on the way to production at a large fintech.
