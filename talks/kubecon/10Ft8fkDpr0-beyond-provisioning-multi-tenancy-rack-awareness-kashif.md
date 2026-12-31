---
id: 10Ft8fkDpr0
title: "Beyond Provisioning: Multi-Tenancy, Rack Awareness,... Kashif Khan & Sunnatillo Samadov, Ericsson"
slug: beyond-provisioning-multi-tenancy-rack-awareness-kashif
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:08:58Z
video_id: 10Ft8fkDpr0
url: https://www.youtube.com/watch?v=10Ft8fkDpr0
youtube_url: https://www.youtube.com/watch?v=10Ft8fkDpr0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: false
---

# Beyond Provisioning: Multi-Tenancy, Rack Awareness,... Kashif Khan & Sunnatillo Samadov, Ericsson

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=10Ft8fkDpr0) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Beyond Provisioning: Multi-Tenancy, Rack Awareness, and Declarative Networking in Metal3 - Kashif Khan & Sunnatillo Samadov, Ericsson

Metal3 manages baremetal host lifecycle declaratively through Kubernetes APIs. This session introduces three extensions covering tenancy, placement, and physical network automation, and demonstrates each.
Multitenancy lets teams share a common hardware pool. Workload owners select hosts by capability, while management credentials and hardware details stay with infrastructure admins. No per-team hardware silos, no credential leakage across namespaces.
Failure domain support spreads control plane nodes across racks using Cluster API semantics. Losing a rack does not lose quorum.
Top-of-rack (ToR) switch automation declares switch inventory and VLAN intent as Kubernetes resources. LLDP discovery maps hosts to physical switch ports. Metal3 configures port VLANs during provisioning and reverts them on decommission — no manual switch configuration.
The result: isolated, rack-aware, network-automated clusters for many teams on one fleet — for AI, edge, and sovereign cloud platforms.
