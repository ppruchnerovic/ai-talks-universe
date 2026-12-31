---
id: nJYQifevuBo
title: "Don't Move That Petabyte! Running Inference Next to the Data - David Aronchick, Expanso"
slug: don-t-move-that-petabyte-running-inference-next-to-the-data
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: ["David Aronchick"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 24
published_at: 2026-11-20T01:39:48Z
video_id: nJYQifevuBo
url: https://www.youtube.com/watch?v=nJYQifevuBo
youtube_url: https://www.youtube.com/watch?v=nJYQifevuBo
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Don't Move That Petabyte! Running Inference Next to the Data - David Aronchick, Expanso

**David Aronchick**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=nJYQifevuBo) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Don't Move That Petabyte! Running Inference Next to the Data - David Aronchick, Expanso

Nearly every enterprise AI architecture looks the same - Pull all the data into one lake, point the GPUs at it, send answers back out. And while it's clean, it also falls apart the second the data is too big, too sensitive, or too spread out to move. If you've worked with real enterprise data, that's most of the time where the lake is the slowest, most expensive, most legally interesting part of the whole system.

In this talk, we'll discuss how to bring the model to the data. We'll walk through what it takes to run inference where the data already lives, across regions and silos that are never going to consolidate no matter how nicely you ask, and what that does to latency, cost, and the conversation with your security team. I'll be straight about what gets harder: getting models out to a fleet, keeping versions from drifting, and seeing what ran where. You'll leave knowing how to decide which direction your problem actually wants: model to data, or data to model.
