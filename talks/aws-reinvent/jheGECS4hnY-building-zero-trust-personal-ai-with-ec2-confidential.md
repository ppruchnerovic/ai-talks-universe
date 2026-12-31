---
id: jheGECS4hnY
title: "Building zero-trust personal AI with EC2 confidential computing"
slug: building-zero-trust-personal-ai-with-ec2-confidential
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 19
published_at: 2026-12-14T10:31:28Z
video_id: jheGECS4hnY
url: https://www.youtube.com/watch?v=jheGECS4hnY
youtube_url: https://www.youtube.com/watch?v=jheGECS4hnY
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "advisor / consultant", "agentic ai", "amazon ec2", "arvind raghu", "aws kms", "cmp352", "compute", "developer / engineer", "ethan sutin", "re:invent 2026", "solution / systems architect"]
topics: ["Governance, ethics & regulation", "Security, safety & red teaming"]
transcript: false
---

# Building zero-trust personal AI with EC2 confidential computing

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `19 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#advisor / consultant` `#agentic ai` `#amazon ec2` `#arvind raghu` `#aws kms` `#cmp352` `#compute` `#developer / engineer` `#ethan sutin` `#re:invent 2026` `#solution / systems architect`

[Watch the recording](https://www.youtube.com/watch?v=jheGECS4hnY) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Learn how Bee built a personal AI assistant whose privacy protections are technically enforced and cryptographically verifiable, not just promised in policy. Bee processes user data only on Amazon EC2 instances built on the AWS Nitro System, which by design gives AWS operators no way to access instance memory or customer data. Bee launches these instances from Attestable AMIs. We’ll show how NitroTPM attestation documents let user devices check which software a server is running before they release any keys, how Sigstore transparency logs make every deployed build publicly auditable, how mutual TLS carries attestation evidence into each connection, and how keys are created, used, and destroyed without leaving the attested instance. You’ll leave with a practical blueprint for building verifiable, zero-operator-access AI workloads on EC2.
