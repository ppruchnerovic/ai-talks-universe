---
id: pVKqTxIDZcw
title: "DisaggregatedSet Meets Multi-EPP:... Mathis Felardos & Lucas Fernandes Martins, Mistral AI"
slug: disaggregatedset-meets-multi-epp-mathis-felardos-lucas
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 16
published_at: 2026-11-20T19:59:47Z
video_id: pVKqTxIDZcw
url: https://www.youtube.com/watch?v=pVKqTxIDZcw
youtube_url: https://www.youtube.com/watch?v=pVKqTxIDZcw
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# DisaggregatedSet Meets Multi-EPP:... Mathis Felardos & Lucas Fernandes Martins, Mistral AI

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=pVKqTxIDZcw) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

DisaggregatedSet Meets Multi-EPP: Coordinating llm-d at Scale in production - Mathis Felardos & Lucas Fernandes Martins, Mistral AI

At Mistral, we run llm-d at scale for our users, powering disaggregated serving with control flow and KV Cache-aware routing across multiple EPPs. We share how this works in production and the challenges we solved along the way. Making this work starts with the workloads themselves. DisaggregatedSet, built with the LWS maintainers in Kubernetes SIG-Apps, manages the whole disaggregated stack as one logical unit: coordinated rollouts, lockstep upgrades and per-role autoscaling. It recently went GA and is already powering production traffic at Mistral. The routing layer must scale just as well. High availability and horizontal scaling call for an active-active mode, where multiple EPPs serve requests simultaneously. To enable this, we developed the CrossReplicaSyncer interface, which lets plugins opt in to cross-replica syncing. Users can define their own syncing mechanism via a custom syncer plugin; as an example, we present our Redis-based syncing mechanism.
