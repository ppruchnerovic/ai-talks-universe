---
id: MfQW3NgI_E0
title: "Petr Simecek - Stochastic False Negatives in LLM Vulnerability Detection | [un]prompted 2, 2026"
slug: petr-simecek-stochastic-false-negatives-in-llm
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Petr Simecek"]
channel: "unprompted"
duration_min: 20
published_at: 2026-11-24T20:05:33Z
video_id: MfQW3NgI_E0
url: https://www.youtube.com/watch?v=MfQW3NgI_E0
youtube_url: https://www.youtube.com/watch?v=MfQW3NgI_E0
tags: []
topics: ["Security, safety & red teaming"]
transcript: false
---

# Petr Simecek - Stochastic False Negatives in LLM Vulnerability Detection | [un]prompted 2, 2026

**Petr Simecek**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=MfQW3NgI_E0) · [Conference site](https://unpromptedcon.org/)

## Description

Petr Simecek, AI Researcher, AISLE, speaks at [un]prompted 2, 2026 on: The Scanner Said Clean. We Ran It Again: Stochastic False Negatives in LLM Vulnerability Detection.

An LLM vulnerability scanner can miss a real bug on one run and find it on the next without signaling uncertainty.
We measured this failure in 25,000 trials across 50 models on a benchmark selected for on-and-off detection. A separate 7,600-run study tested rediscovery of 95 disclosed CVEs in OpenSSL, curl, GnuTLS and five other heavily audited projects.
The results challenge the usual "pick the strongest model" strategy: repeated passes help, but diverse inexpensive models cover complementary blind spots and outperform a costlier single model. We will show our open-source scanner finding - and missing - the same bug, reveal which intuitive pipeline additions failed to justify their cost, and examine the gap between broadly detectable JS and PHP bugs and stubbornly hard stateful C vulnerabilities. Attendees will learn how to measure cumulative detection, compare complementary coverage and identify cases needing other techniques, using the public benchmark, harness and scanner.
