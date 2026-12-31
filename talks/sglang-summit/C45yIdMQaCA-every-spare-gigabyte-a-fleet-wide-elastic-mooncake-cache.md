---
id: C45yIdMQaCA
title: "Every Spare Gigabyte: A Fleet-Wide Elastic Mooncake Cache | Kastan Day | SGLang Summit 2026"
slug: every-spare-gigabyte-a-fleet-wide-elastic-mooncake-cache
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-08T17:39:24Z
video_id: C45yIdMQaCA
url: https://www.youtube.com/watch?v=C45yIdMQaCA
youtube_url: https://www.youtube.com/watch?v=C45yIdMQaCA
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Every Spare Gigabyte: A Fleet-Wide Elastic Mooncake Cache | Kastan Day | SGLang Summit 2026

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=C45yIdMQaCA) · [Conference site](https://www.lmsys.org/)

## Description

When a serving pod shuts down, its cached prefixes can disappear just as users need them again. Kastan Day explains how Cloudflare pools spare host memory with Mooncake and SGLang HiCache, which KV blocks it moves before removing a node, and how Kubernetes gives that memory back to other workloads.

Chapters
00:00 The cost of losing a warm prefix
01:01 How each conversation turn reuses the prefix
01:43 What happens when a pod scales down
02:41 Sharing KV across the fleet
04:21 The Mooncake cluster architecture
06:19 Choosing which keys to drain
08:35 Running the cache on Kubernetes
10:53 Lessons from production

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.
