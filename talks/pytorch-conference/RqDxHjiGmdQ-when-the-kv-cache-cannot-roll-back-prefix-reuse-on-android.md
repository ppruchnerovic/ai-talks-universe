---
id: RqDxHjiGmdQ
title: "When the KV Cache Cannot Roll Back: Prefix Reuse on Android - Alpha Romer Coma & Arjhine Ty"
slug: when-the-kv-cache-cannot-roll-back-prefix-reuse-on-android
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["Alpha Romer Coma", "Arjhine Ty"]
channel: "PyTorch Foundation"
duration_min: 20
published_at: 2026-12-14T00:14:53Z
video_id: RqDxHjiGmdQ
url: https://www.youtube.com/watch?v=RqDxHjiGmdQ
youtube_url: https://www.youtube.com/watch?v=RqDxHjiGmdQ
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# When the KV Cache Cannot Roll Back: Prefix Reuse on Android - Alpha Romer Coma & Arjhine Ty

**Alpha Romer Coma, Arjhine Ty**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=RqDxHjiGmdQ) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

When the KV Cache Cannot Roll Back: Prefix Reuse on Android - Alpha Romer Coma, Co-Founder, Experimental Machines & Arjhine Ty, AI Strategist, MoovSoon

An agent prompt on a phone can open with about 2,050 tokens of harness, 1,700 of them tool definitions. On a Dimensity 9500s, a 1,036-token prefix takes 9.3 s to prefill on LFM2.5-1.2B and 45 s on SmolLM3-3B; faster decode does nothing to that wait. We solved it with prefix reuse, built twice because our open source app ships two runtimes with different cache constraints.

ExecuTorch's Android API exposes prefill and full reset, but no partial rollback. We prefill the shared head at model load, then feed only the unmatched suffix while the prompt is an exact extension. On Qwen3-1.7B, a second turn reused 1,192 tokens and fed 20 new ones, cutting prefill to 215 ms, 27 times faster than the first turn. On our llama.cpp path, LFM2.5's recurrent state cannot rewind without per-token snapshots, so we snapshot the warmed 12 MB state and restore it; that 1,018-token prefix falls from 9,326 ms to 235 ms.

Correctness depends on byte identity. The date is pinned per conversation, history replays the engine's own bytes, changing reasoning mode invalidates the prefix, and truncated replies are never reused. We show cache rules, failures and regression tests; measurements and logs are public.
