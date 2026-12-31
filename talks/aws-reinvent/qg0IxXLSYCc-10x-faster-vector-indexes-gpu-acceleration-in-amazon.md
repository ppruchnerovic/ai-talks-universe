---
id: qg0IxXLSYCc
title: "10x Faster Vector Indexes: GPU Acceleration in Amazon OpenSearch with cuVS (sponsored by NVIDIA)"
slug: 10x-faster-vector-indexes-gpu-acceleration-in-amazon
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 breakouts"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 49
published_at: 2026-12-09T23:41:03Z
video_id: qg0IxXLSYCc
url: https://www.youtube.com/watch?v=qg0IxXLSYCc
youtube_url: https://www.youtube.com/watch?v=qg0IxXLSYCc
tags: ["#amazon", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "amazon opensearch serverless", "amazon opensearch service", "cloud operations", "corey nolet", "cost optimization", "dat318", "data scientist", "databases", "developer / engineer", "devops", "flora huang", "innovation & transformation", "navneet verma", "re:invent 2026", "serverless", "solution / systems architect", "vamshi vijay nakkirtha"]
topics: ["Inference, serving & GPU infra", "RAG, retrieval & knowledge"]
transcript: false
---

# 10x Faster Vector Indexes: GPU Acceleration in Amazon OpenSearch with cuVS (sponsored by NVIDIA)

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 breakouts` · `2026` · `49 min`

`##amazon` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#amazon opensearch serverless` `#amazon opensearch service` `#cloud operations` `#corey nolet` `#cost optimization` `#dat318` `#data scientist` `#databases` `#developer / engineer` `#devops` `#flora huang` `#innovation & transformation` `#navneet verma` `#re:invent 2026` `#serverless` `#solution / systems architect` `#vamshi vijay nakkirtha`

[Watch the recording](https://www.youtube.com/watch?v=qg0IxXLSYCc) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

At billion-vector scale, vector index construction can become a performance and cost bottleneck for retrieval, RAG, and AI workloads. Amazon OpenSearch Service Vector Acceleration uses NVIDIA cuVS to accelerate index construction, delivering up to 10x faster builds at a quarter of the indexing cost while preserving the OpenSearch experience. This 300-level session goes under the hood of the architecture: how eligible builds are offloaded to managed GPU workers, how cuVS and CAGRA accelerate graph construction through the Faiss backend, and how the graph is converted into an HNSW index for CPU-based search. We will examine how segment size, quantization, and ingestion patterns affect GPU utilization, build speed, and efficiency. Attendees will leave with guidance for identifying good-fit workloads, optimizing ingestion, and modeling performance and cost benefits for their own deployments. This presentation is brought to you by NVIDIA, an AWS Partner.
