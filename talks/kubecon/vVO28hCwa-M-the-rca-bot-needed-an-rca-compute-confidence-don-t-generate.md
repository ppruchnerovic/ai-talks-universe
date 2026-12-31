---
id: vVO28hCwa-M
title: "The RCA Bot Needed an RCA: Compute Confidence, Don't Generate It - Madhu Patel & Sudhanshu Sah"
slug: the-rca-bot-needed-an-rca-compute-confidence-don-t-generate
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: ["Madhu Patel", "Sudhanshu Sah"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 25
published_at: 2026-11-20T01:39:48Z
video_id: vVO28hCwa-M
url: https://www.youtube.com/watch?v=vVO28hCwa-M
youtube_url: https://www.youtube.com/watch?v=vVO28hCwa-M
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# The RCA Bot Needed an RCA: Compute Confidence, Don't Generate It - Madhu Patel & Sudhanshu Sah

**Madhu Patel, Sudhanshu Sah**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=vVO28hCwa-M) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

The RCA Bot Needed an RCA: Compute Confidence, Don't Generate It - Madhu Patel & Sudhanshu Sah, Adobe

Every postmortem now ends with the same footnote: automate the RCA. Our agents got faster at investigations but worse at answers, and each root cause came with a confidence the model wrote about itself.

This talk shows how an inference platform on Kubernetes can compute confidence instead. One request scores every candidate cause from token probabilities, calibration corrects overconfidence, and conformal prediction returns a short list that holds the true cause at a chosen rate. Confident, systematic misses survive calibration, so each suspect is checked in a forked Firecracker microVM on Agent Sandbox, running in under a second instead of a 10 second boot.

Then we serve the traffic this creates with NVIDIA Dynamo: cache-first routing for 12x faster follow-ups, a CPU cache tier the router can see, and severity as request priority. Every number is reproducible with open source code.
