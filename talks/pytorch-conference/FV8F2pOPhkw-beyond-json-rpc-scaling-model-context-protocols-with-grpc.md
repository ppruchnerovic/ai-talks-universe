---
id: FV8F2pOPhkw
title: "Beyond JSON-RPC: Scaling Model Context Protocols With gRPC in the Py... Ashesh Vidyut & Madhav Bissa"
slug: beyond-json-rpc-scaling-model-context-protocols-with-grpc
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 19
published_at: 2026-04-20T20:21:01Z
video_id: FV8F2pOPhkw
url: https://www.youtube.com/watch?v=FV8F2pOPhkw
youtube_url: https://www.youtube.com/watch?v=FV8F2pOPhkw
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond JSON-RPC: Scaling Model Context Protocols With gRPC in the Py... Ashesh Vidyut & Madhav Bissa

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=FV8F2pOPhkw) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Beyond JSON-RPC: Scaling Model Context Protocols With gRPC in the PyTorch Ecosystem - Ashesh Vidyut & Madhav Bissa, Google

Right now, MCP mostly relies on HTTP and STDIO. That works for simple scripts, but if you’re running high-performance PyTorch models in production, you’re going to hit a wall. When you’re moving large context windows or tensor metadata, the overhead of JSON-RPC starts to hurt.
We’re introducing SEP-1352, which adds gRPC as a native transport for MCP. Since gRPC is already the standard for microservices, it’s a natural fit for the PyTorch ecosystem. By using Protobuf instead of JSON, we get much higher throughput and lower latency—essentially making the communication between models and tools as fast as the models themselves.
In this session, we’ll cover:

Why Protobuf matters: Moving away from bulky JSON to keep bandwidth low and speed high.

Built-in Streaming: How to use gRPC’s streaming to handle long-running model outputs without timeouts.

Production-ready features: Using the same auth, load balancing, and service mesh (mTLS) you already use for your ML microservices.

Upgrading your stack: How to move from PyTorch MCP HTTP services to MCP gRPC services without throwing away your existing infra.
