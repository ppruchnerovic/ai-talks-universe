---
id: CkP2i1mH3z4
title: "Death by a Thousand Patches: How... Sharik Pahwa, AWS & Hardeep Singh Tiwana, Amazon Web Services"
slug: death-by-a-thousand-patches-how-sharik-pahwa-aws-hardeep
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:07:25Z
video_id: CkP2i1mH3z4
url: https://www.youtube.com/watch?v=CkP2i1mH3z4
youtube_url: https://www.youtube.com/watch?v=CkP2i1mH3z4
tags: []
topics: []
transcript: false
---

# Death by a Thousand Patches: How... Sharik Pahwa, AWS & Hardeep Singh Tiwana, Amazon Web Services

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=CkP2i1mH3z4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Death by a Thousand Patches: How Pod Status Updates Exhaust etcd and What to Do About It - Sharik Pahwa, AWS & Hardeep Singh Tiwana, Amazon Web Services

etcd stores every object update as a full copy. Not a diff - the entire object, every time. A 15KB pod patched once per second generates 15KB/s of etcd writes that compaction can't keep up with. When the database hits its quota, the cluster goes read-only. No new pods. No scaling. No deletes. You can't even clean up because deletion is a write operation.

This isn't theoretical. It's a documented property of etcd's MVCC model that surfaces predictably at scale - usually at 2 AM when a misbehaving controller has been patching status fields for hours. We'll break a cluster live on stage (kind with a small quota), show exactly how the failure cascades, walk through the non-obvious recovery sequence, and then build the guardrails that prevent it: admission policies that cap annotation size, Prometheus alerts on revision growth rate, and architectural patterns that move high-churn metadata out of the critical path.
