---
id: jz_99PUTwPU
title: "Mitigating prompt injection with structured outputs in Amazon Bedrock"
slug: mitigating-prompt-injection-with-structured-outputs-in
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 code talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 36
published_at: 2026-12-15T09:46:48Z
video_id: jz_99PUTwPU
url: https://www.youtube.com/watch?v=jz_99PUTwPU
youtube_url: https://www.youtube.com/watch?v=jz_99PUTwPU
tags: ["#amazon", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "agentic ai", "amazon bedrock", "aswath ram a srinivasan", "cloud security specialist", "generative ai", "mac stevens", "sec382", "security & identity", "solution / systems architect"]
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: false
---

# Mitigating prompt injection with structured outputs in Amazon Bedrock

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 code talks` · `2026` · `36 min`

`##amazon` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#agentic ai` `#amazon bedrock` `#aswath ram a srinivasan` `#cloud security specialist` `#generative ai` `#mac stevens` `#sec382` `#security & identity` `#solution / systems architect`

[Watch the recording](https://www.youtube.com/watch?v=jz_99PUTwPU) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Prompt injection works because LLM outputs are unconstrained. Structured outputs in Amazon Bedrock compiles a JSON Schema into a grammar and enforces it during decoding so every token the model emits is a valid position in the schema. In this code talk, we live-code defense schemas for sentiment analysis, intent classification, and SQL validation, then attack them with real injection payloads. We cover provider differences between Claude and open-weight models, strict tool use for agentic workflows, and how to combine grammar enforcement with input validation for defense in depth.
