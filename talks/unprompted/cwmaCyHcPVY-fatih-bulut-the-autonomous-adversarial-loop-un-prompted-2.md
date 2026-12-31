---
id: cwmaCyHcPVY
title: "Fatih Bulut - The Autonomous Adversarial Loop | [un]prompted 2, 2026"
slug: fatih-bulut-the-autonomous-adversarial-loop-un-prompted-2
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Fatih Bulut"]
channel: "unprompted"
duration_min: 26
published_at: 2026-11-24T20:06:39Z
video_id: cwmaCyHcPVY
url: https://www.youtube.com/watch?v=cwmaCyHcPVY
youtube_url: https://www.youtube.com/watch?v=cwmaCyHcPVY
tags: []
topics: ["Security, safety & red teaming"]
transcript: false
---

# Fatih Bulut - The Autonomous Adversarial Loop | [un]prompted 2, 2026

**Fatih Bulut**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `26 min`

[Watch the recording](https://www.youtube.com/watch?v=cwmaCyHcPVY) · [Conference site](https://unpromptedcon.org/)

## Description

Fatih Bulut, Principal Applied Scientist, Microsoft, speaks at [un]prompted 2, 2026 on: The Autonomous Adversarial Loop: Fully Automating an Octo Tempest Purple-Team Simulation.

We are Microsoft Security Research's Purple Team. Every simulation replays a real adversary end-to-end against production-grade defenses, then measures what our detections caught and missed. It is high signal, but slow: each run takes a skilled operator days end-to-end.
So, we automated the whole loop. An infrastructure agent stands up the target environment, an autonomous red agent runs the full Octo Tempest (Scattered Spider) kill chain, and a blue agent correlates every attack step against Defender XDR to score what was detected and missed.
It worked better than we expected, and it got things wrong in ways that matter. The red agent executed all 10 phases in about 45 minutes with roughly 77% verified success and zero interventions.
This talk is the engineering reality of a fully autonomous purple-team loop: the architecture, the run, the metrics, and the failure modes you hit, plus the verification patterns we are adding to fix it.
