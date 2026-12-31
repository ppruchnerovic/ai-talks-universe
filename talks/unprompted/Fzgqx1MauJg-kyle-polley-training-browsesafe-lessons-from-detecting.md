---
id: Fzgqx1MauJg
title: "Kyle Polley - Training BrowseSafe: Lessons from Detecting Prompt Injection | [un]prompted 2026"
slug: kyle-polley-training-browsesafe-lessons-from-detecting
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2026"
year: 2026
speakers: ["Kyle Polley"]
channel: "unprompted"
duration_min: 29
published_at: 2026-03-25T13:20:52Z
video_id: Fzgqx1MauJg
url: https://www.youtube.com/watch?v=Fzgqx1MauJg
youtube_url: https://www.youtube.com/watch?v=Fzgqx1MauJg
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming", "Training, fine-tuning & model building"]
transcript: false
---

# Kyle Polley - Training BrowseSafe: Lessons from Detecting Prompt Injection | [un]prompted 2026

**Kyle Polley**

`[un]prompted` · `[un]prompted 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=Fzgqx1MauJg) · [Conference site](https://unpromptedcon.org/)

## Description

Kyle Polley, Member of Technical Staff, Security Perplexity, speaks at [un]prompted 2026 on: Training BrowseSafe: Lessons from Detecting Prompt Injection in Production Browser Agents.

Deploying AI agents that browse the web on behalf of users creates a critical security challenge: how do we prevent malicious websites from hijacking agent behavior through embedded prompt injections? This presentation shares our experience training and deploying BrowseSafe, a defense system now protecting browser agents in production.
We'll cover the model training pipeline, including how we built BrowseSafe-Bench—a realistic benchmark with attacks embedded in high-entropy HTML pages that mirror actual web content. Our fine-tuned Mixture-of-Experts model (Qwen-30B) achieves F1 scores of ~0.91 while maintaining sub-100ms latency requirements for production deployment. The training process revealed key insights: attacks using linguistic camouflage, multilingual instructions, and visible text placement proved most challenging to detect, while traditional academic benchmarks significantly overestimate real-world detection accuracy.
More importantly, we'll discuss what we've observed in the wild since deployment. Real-world attack patterns, adversarial evolution, false positive challenges in diverse web content, and the data flywheel approach that continuously improves the model through production feedback all provide lessons for building robust security in agentic systems. This talk offers practical insights for security teams deploying AI agents that interact with untrusted web content at scale.
