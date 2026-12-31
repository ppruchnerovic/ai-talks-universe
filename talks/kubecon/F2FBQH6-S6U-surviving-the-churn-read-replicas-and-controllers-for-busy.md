---
id: F2FBQH6-S6U
title: "Surviving the Churn: Read Replicas and Controllers for Busy Kubernetes... Ryan Brewster, Anthropic"
slug: surviving-the-churn-read-replicas-and-controllers-for-busy
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T20:11:59Z
video_id: F2FBQH6-S6U
url: https://www.youtube.com/watch?v=F2FBQH6-S6U
youtube_url: https://www.youtube.com/watch?v=F2FBQH6-S6U
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Surviving the Churn: Read Replicas and Controllers for Busy Kubernetes... Ryan Brewster, Anthropic

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=F2FBQH6-S6U) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Surviving the Churn: Read Replicas and Controllers for Busy Kubernetes Clusters - Ryan Brewster, Anthropic

Kubernetes scales until it has to synchronize. Every write serializes through one ordered log, and every read funnels through lock-guarded caches: the apiserver's watch cache, and the informer caches inside every controller. Make the cluster busy enough (ceiling: ~10-16k mutations/s) and synchronization becomes the limit: caches lag, watchers get 410 Gone, and controllers reconcile against a world that no longer exists.

This talk is how Anthropic has improved Kubernetes stability by augmenting the control plane: in-cluster read replicas that take LIST and WATCH traffic off the apiserver, and controllers designed to stay functional at high mutation rates. The war story: the same innocuous LIST shape pushed a cluster of tens of thousands of nodes into an apiserver doom spiral twice in two weeks, from two different callers; only a read replica really fixes it. Along the way: what a stock controller does when its informer cache goes stale, and the data structures that avoid the trap.
