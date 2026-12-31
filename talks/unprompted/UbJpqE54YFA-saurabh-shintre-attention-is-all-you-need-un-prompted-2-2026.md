---
id: UbJpqE54YFA
title: "Saurabh Shintre - Attention Is All You Need | [un]prompted 2, 2026"
slug: saurabh-shintre-attention-is-all-you-need-un-prompted-2-2026
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Saurabh Shintre"]
channel: "unprompted"
duration_min: 25
published_at: 2026-11-24T20:06:34Z
video_id: UbJpqE54YFA
url: https://www.youtube.com/watch?v=UbJpqE54YFA
youtube_url: https://www.youtube.com/watch?v=UbJpqE54YFA
tags: []
topics: ["Enterprise adoption & strategy", "Evals, observability & reliability"]
transcript: false
---

# Saurabh Shintre - Attention Is All You Need | [un]prompted 2, 2026

**Saurabh Shintre**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=UbJpqE54YFA) · [Conference site](https://unpromptedcon.org/)

## Description

Saurabh Shintre, Founder & CEO, Realm Labs Inc & Akash Mukherjee, Co-Founder, Realm Labs Inc, speak at [un]prompted 2, 2026 on: Attention Is All You Need (to Catch Hallucinations & Prompt Injections).

Two of the biggest trust and security challenges of LLM: hallucinations (ungrounded facts) and indirect prompt injections (unauthorized instructions) are often believed to be unrelated.
Existing blackbox methods for detecting these problems are distinct, often too slow, expensive, and unreliable.
This talk highlights a major breakthrough in whitebox analysis that shows that these problems are actually related and can be solved with the same approach simultaneously. Our key insight is that LLMs are incapable of permanently storing specific facts or instructions. Instead, when they need a fact or instruction, they “look back” to the relevant part of the input. By observing these hidden states during these token generation, we can identify exactly which input tokens the model relied on for each factual statement or instruction it follows.
Our solution works in real time, requires no additional LLM calls, and outperforms state of the art on multiple benchmarks.
