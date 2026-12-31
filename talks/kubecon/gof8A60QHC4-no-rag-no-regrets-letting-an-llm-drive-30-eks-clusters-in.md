---
id: gof8A60QHC4
title: "No RAG, No Regrets: Letting an LLM Drive 30 EKS Clusters in Production - Trevor Linton, Mastercard"
slug: no-rag-no-regrets-letting-an-llm-drive-30-eks-clusters-in
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Trevor Linton"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T20:05:54Z
video_id: gof8A60QHC4
url: https://www.youtube.com/watch?v=gof8A60QHC4
youtube_url: https://www.youtube.com/watch?v=gof8A60QHC4
tags: []
topics: ["Inference, serving & GPU infra", "RAG, retrieval & knowledge"]
transcript: false
---

# No RAG, No Regrets: Letting an LLM Drive 30 EKS Clusters in Production - Trevor Linton, Mastercard

**Trevor Linton**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=gof8A60QHC4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

No RAG, No Regrets: Letting an LLM Drive 30 EKS Clusters in Production - Trevor Linton, Mastercard

We gave a bedrock assistant the keys to 30 EKS clusters and the AWS and GitLab control planes behind them. Read only by default, write capable with reviews. We did it without a vector store, without RAG, and without a 200K token prompt.

This talk is the engineering behind that claim. We will walk through some of the techniques behind it. A typed tool catalog the model plans against, server side projection that turns 40 MB of DescribeInstances into 800 bytes of data, an iterative plan loop with a hard token budget, and a consent layer that makes kubectl apply and git push safe to expose to a language model.

Engineers will leave with a concrete pattern for letting an LLM operate a real fleet. One that scales with your control plane instead of your embeddings bill, and that fails closed when it matters. Example source code is open source so everyone can start their own journey.
