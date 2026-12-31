---
id: 2eRFQnneYtc
title: "Deepgram cuts speech-to-text inference costs with AWS Trainium"
slug: deepgram-cuts-speech-to-text-inference-costs-with-aws
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 12
published_at: 2026-12-14T10:22:00Z
video_id: 2eRFQnneYtc
url: https://www.youtube.com/watch?v=2eRFQnneYtc
youtube_url: https://www.youtube.com/watch?v=2eRFQnneYtc
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "aim3334", "andre gomes", "kris eland"]
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics"]
transcript: false
---

# Deepgram cuts speech-to-text inference costs with AWS Trainium

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `12 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#aim3334` `#andre gomes` `#kris eland`

[Watch the recording](https://www.youtube.com/watch?v=2eRFQnneYtc) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Deepgram processes trillions of audio tokens a year, so every accelerator hour counts in high-volume batch workloads like contact-center analytics and medical transcription. In this chalk talk, Deepgram shares how it moved its speech-to-text model to AWS Trainium2, where it now processes 11 to 70% more audio per dollar than its previous compute options. Starting from existing PyTorch code, Deepgram migrated its speech-to-text with TorchNeuron, the native PyTorch backend for Trainium, then tuned it with ready-made and custom kernels. It also explains how it plugged Trainium into its Rust serving stack, and why it migrated first and optimized second.
