---
id: 9956-jGTMUI
title: "DFlash and Beyond: How Inco Runs the Fastest Open-Model Endpoints | Zhijian Liu | SGLang Summit 2026"
slug: dflash-and-beyond-how-inco-runs-the-fastest-open-model
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhijian Liu"]
channel: "LMSYS Org Official"
duration_min: 17
published_at: 2026-12-08T17:37:57Z
video_id: 9956-jGTMUI
url: https://www.youtube.com/watch?v=9956-jGTMUI
youtube_url: https://www.youtube.com/watch?v=9956-jGTMUI
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# DFlash and Beyond: How Inco Runs the Fastest Open-Model Endpoints | Zhijian Liu | SGLang Summit 2026

**Zhijian Liu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=9956-jGTMUI) · [Conference site](https://www.lmsys.org/)

## Description

Zhijian Liu shows why a speculative decoder can stall even when its draft model predicts the right tokens. He compares the parallel block drafter in DFlash with DFlash 2’s search over candidate sequences, then follows the design into Inco’s hosted endpoints and its Splash engine for Apple silicon.

Chapters
00:00 Speculative decoding for open models
03:04 Drafting and verifying several tokens per pass
04:08 Why serial drafters hit a ceiling
04:32 How DFlash drafts a block in parallel
06:36 When the right token ranks second
08:08 How DFlash 2 chooses a sequence
10:38 Deploying the drafter in production
14:32 Splash on Apple silicon

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.
