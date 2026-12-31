---
id: tC-V_edgPu0
title: "DynamoDB: the database designed for trillion-scale vector search"
slug: dynamodb-the-database-designed-for-trillion-scale-vector
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 breakouts"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 52
published_at: 2026-12-12T23:11:48Z
video_id: tC-V_edgPu0
url: https://www.youtube.com/watch?v=tC-V_edgPu0
youtube_url: https://www.youtube.com/watch?v=tC-V_edgPu0
tags: ["#amazon", "#aws", "#awsreinvent", "#awsreinvent2026", "400 – expert", "abhinav duggal", "agentic ai", "amazon dynamodb", "artificial intelligence", "dat441", "databases", "developer / engineer", "it executive", "rashmi krishnaiah setty", "re:invent 2026", "solution / systems architect"]
topics: ["RAG, retrieval & knowledge"]
transcript: false
---

# DynamoDB: the database designed for trillion-scale vector search

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 breakouts` · `2026` · `52 min`

`##amazon` `##aws` `##awsreinvent` `##awsreinvent2026` `#400 – expert` `#abhinav duggal` `#agentic ai` `#amazon dynamodb` `#artificial intelligence` `#dat441` `#databases` `#developer / engineer` `#it executive` `#rashmi krishnaiah setty` `#re:invent 2026` `#solution / systems architect`

[Watch the recording](https://www.youtube.com/watch?v=tC-V_edgPu0) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

As vector search becomes a standard component of AI applications, scaling to billions or even trillions of vectors while maintaining single-digit millisecond latency and high recall remains a significant challenge. In this session, deep dive into the decisions made when building vector indexes for DynamoDB, including how vector indexes shard alongside table data, the scatter-gather query mechanism that keeps latencies tight, and the filtering that avoids recall degradation at scale. Learn how the partition key in DynamoDB maps naturally to multi-tenant workloads, enabling per-tenant index isolation without operational overhead. Discover the trade-offs between recall, latency, and cost in production for real-time vector search.
