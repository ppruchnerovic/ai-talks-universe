---
id: QgdF_NUEzmE
title: "I Rebuilt Agent Memory Three Times. The Third Time I Treated It Like Data. - Artur Ciocanu, Adobe"
slug: i-rebuilt-agent-memory-three-times-the-third-time-i-treated
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Artur Ciocanu"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 31
published_at: 2026-11-20T01:43:31Z
video_id: QgdF_NUEzmE
url: https://www.youtube.com/watch?v=QgdF_NUEzmE
youtube_url: https://www.youtube.com/watch?v=QgdF_NUEzmE
tags: []
topics: ["Agents & orchestration", "RAG, retrieval & knowledge"]
transcript: false
---

# I Rebuilt Agent Memory Three Times. The Third Time I Treated It Like Data. - Artur Ciocanu, Adobe

**Artur Ciocanu**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `31 min`

[Watch the recording](https://www.youtube.com/watch?v=QgdF_NUEzmE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

I Rebuilt Agent Memory Three Times. The Third Time I Treated It Like Data. - Artur Ciocanu, Adobe

Show a data engineer your agent's memory layer and the questions start: retention policy? eviction past a million rows? backups? when two records disagree, who wins? Most agent memory is a vector store with a timestamp, and it fails all of them. I shipped that, then rebuilt it twice.

First attempt: store everything, retrieve by similarity, expire by timestamp. It scaled and recalled garbage, because embedding proximity is not relevance. Second attempt: the cognitive-science taxonomy, episodic, semantic, procedural. Nicer categories, same open questions: when does a memory go stale, and how do you catch two facts that now contradict?

Third attempt: treat memory as what it is, a stateful data management problem. Retention and acquisition rules, compaction and TTL, indexing, and provenance you can audit and roll back. None of this is new; it runs on Kubernetes like any datastore. MCP, or plain REST, is just delivery. I will demo a system built this way, and the discipline behind it.
