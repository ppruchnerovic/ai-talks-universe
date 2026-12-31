---
id: MODUbCmtxZY
title: "Making SGLang More Resource-Efficient: Explorations from Tencent TACO | Xibo Sun"
slug: making-sglang-more-resource-efficient-explorations-from
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Xibo Sun"]
channel: "LMSYS Org Official"
duration_min: 19
published_at: 2026-12-10T22:29:39Z
video_id: MODUbCmtxZY
url: https://www.youtube.com/watch?v=MODUbCmtxZY
youtube_url: https://www.youtube.com/watch?v=MODUbCmtxZY
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Making SGLang More Resource-Efficient: Explorations from Tencent TACO | Xibo Sun

**Xibo Sun**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=MODUbCmtxZY) · [Conference site](https://www.lmsys.org/)

## Description

Xibo Sun presents four changes Tencent TACO explored to make better use of inference memory and compute. Sharding the attention work alone can still leave a copy of the KV cache on every rank. Sun starts with that duplication, then looks at when a decode worker should take on prefill, how workers can share cached prefixes in DRAM, and what interface SGLang needs between compute and storage.

Chapters
00:00 Four resource bottlenecks in serving
01:44 Why context parallelism can still replicate KV
02:36 Fully sharded context parallelism
05:34 Matching prefill and decode capacity to traffic
06:30 Running selected prefill work on a decode worker
08:42 Protecting decode latency with feedback
10:12 FlexKV and a shared DRAM pool
13:42 Tracking KV copies across memory tiers
15:36 A common interface for engines and backends

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,092 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=MODUbCmtxZY&t=6s)** And hello everyone. My name is from Tencent Tacco Team. And Tacco here denotes to Tencent Accelerated Compute Optimizer. So today I will share some of our optimizations in inference. So here and I'm a AI infra engineer in Tencent Tacco Team. And our team designs and develops softwares for deploying models is on Tencent Cloud. And we use to serve different large language models. And the key part of our work is to reduce the deployment cost and improving performance and resource use. So as a SGLang partner, we also explore

**[0:56](https://www.youtube.com/watch?v=MODUbCmtxZY&t=56s)** improvements to the inference stack. So today I will share four areas of our ongoing work. The first one is FSCP, which distributes KV storage across racks, saving GPU memory to so we can cache more tokens. And second, P+ PD allows the controlled prefill on the decode nodes to make better use of a fixed prefill-to-decode ratio. And third, Flash KV and the Redis ShareMem helps local and shared cache to reuse memory and reduce duplicate operations. And finally, we explore a common interface between frameworks and backends so policies can be reused without forcing one physical layout. And our first optimization concerns

**[1:46](https://www.youtube.com/watch?v=MODUbCmtxZY&t=106s)** context parallelism, that is CP distributes a long sequence across several racks, and each rack computes attention for its assigned query tokens. And to produce the correct result, uh those queries must see all required keys and values with the correct causal mask. The attention output then retains the their original token positions. And in this full rank example, uh each rank contains attention for one quarter of the tokens. However, native CP still keeps the full KV cache on each rank. In other words, compute is divided while storage is not. So this replicate copies leave less GPU memory for cache tokens, especially for

**[2:33](https://www.youtube.com/watch?v=MODUbCmtxZY&t=153s)** long contexts. To reduce this repeated storage, we propose F CP that is fully shared context parallelism. F CP distributes a attention KV size. So rank zero owns token zero and token one, token zero and token four, and rank one owns token one and token five. The grid on the right shows this interleaved shards. Own the position receive actual KV storage, while other positions use minus one as a placeholder without allocating a KV slot. And before attention, one all gather

**[3:21](https://www.youtube.com/watch?v=MODUbCmtxZY&t=201s)** reconstructs the full KV view on each rank. Attention therefore sees the required keys and values. Read and write use the same ownership rules. So we treat this communication and temporal buffer space for lower persistent KV storage, KV memory usage. For F CP to be correct, we need three consistency rules. Read and write must agree on ownerships. And attention must cover every shard once. Also, non-owned the position must be clearly marked. And these rules prevent missing or duplicate KV data. The lower part separates three choices,

**[4:10](https://www.youtube.com/watch?v=MODUbCmtxZY&t=250s)** the ownership, the storage granularity, and the attention strategy. The key is the A and B classification in the middle. Class A is per token KV, so its storage can be divided across racks. Well, class B is fixed per request, so it is not divided. So a new model identifies state A or B, then reuses the allocator and the communication logic rather than rebuilding them. And we test this on a DeepSeek model with 8 way CP. And this chart compares the the native CP on the right on the left side and a baseline with state ring buffer redundancy fixed in the middle and our F SCP on the right.

**[4:59](https://www.youtube.com/watch?v=MODUbCmtxZY&t=299s)** So we can see that F SCP provides over eight times the original token capacity and over three times the fixed baseline. And there is still a gap between the dash line, which is the ideal scaling and our implementation because temporal or gather buffers and the fixed per request states explain the remaining gap. And today this part support prefill and we are continuing to improve performance and plan to support decode as well. And our second optimization focuses on the prefill to decode ratio in the disaggregated server. Prefill is mainly compute bound while decode is memory bound, so it's nature to separate

**[5:48](https://www.youtube.com/watch?v=MODUbCmtxZY&t=348s)** use separate pools to deploying them. But their capacity ratio is usually fixed. Real requests have different input and locked output lengths and the mixed change over time. The left diagram shows one possible situation where prefill prefill request Q will decode capacity is idle. Also short request face another issue that is KV transfer as additional overhead. So we therefore propose the P + PD which use which use spare decode capacity for controlled local prefill. Our P + PD proposal provides two routes from the router. The first one goes to the dedicated P

**[6:37](https://www.youtube.com/watch?v=MODUbCmtxZY&t=397s)** pool for prefill. Its KV is transferred to D with explicit layout mapping. KV redistribution place the states on the target replica which then decodes the request. And the second route bypass P. [clears throat] The D pool performs local prefill, restores request ownership and then follows the same decode process as the first pass. Prefill prefill and decode share D resources but request ownership remains clear. To maintain P + PD performance, we follow the principle on the right. That is balance request across replicas, validate KV layout and ownership, and limit prefill tokens and transfer

**[7:25](https://www.youtube.com/watch?v=MODUbCmtxZY&t=445s)** bandwidth. So far we have validated the D P E P pass and we are adapting other parallel strategy and plan to support them as well. And to support controlled local prefilling S tree long, our design as an opt-in switch and a request request level split. Bootstrap metadata selects the existing PD pass. Without metadata enabling the switch, allow local prefill. Leaving it disabled preserve rejection. The switch is disabled by default, so existing PD requests keep their behavior. The bottom timeline explain the scheduling. A tick includes the selecting a tick includes selecting the

**[8:14](https://www.youtube.com/watch?v=MODUbCmtxZY&t=494s)** batch and running its forward pass. Prebuild requests already have KV, so they enter the running batch immediately. Local extend requests must first complete a prefill forward pass. They join the running batch on the next tick. This separates KV ready request from requests still preparing KV without adding new fields or queues. However, local prefill can slow down the decode and increase T P O T, so we need admission control. The aim is to balance T T F T and T P O T. Use V to set the weight of T T F T saving and Q provides an adaptive penalty so decode T P O T violation.

**[9:04](https://www.youtube.com/watch?v=MODUbCmtxZY&t=544s)** We compare V times the the saving and Q times the interference. If the weight benefit is larger, prefill runs on D, otherwise it runs on P. The number flow on the right shows the feedback. After making a route decision, we observe decode T P O T and update Q. If T P O T exceeds the target, Q raise and making the next admission stricter. Fewer local prefill can reduce interference. When latency stays below the target, Q can raise and allow more local prefill. Another key benefit of T P plus P B is a longer prefix heat on decode nodes because V R P only the prompt is reused,

**[9:54](https://www.youtube.com/watch?v=MODUbCmtxZY&t=594s)** while D can reuse both the prompt and the response, so fewer token need prefill computation. Because multiple turns, the saving can grow. And on the right are listed validation test passed it. And our third area of work focused on the KV management system. Flex KV is an open source KV cache management system lead by Tencent Taco team. It supports large scale LM inference through prefix reuse, greater cache capacity and KV uploading. On the right, the inference engine access the cache through Flex KV. Here, L1 is the GPU memory, L2 is local CPU memory, and L3 is the shared cache.

**[10:47](https://www.youtube.com/watch?v=MODUbCmtxZY&t=647s)** And our first idea is to combine L2 and L3. In a simple design, block A may be stored twice, once in local L2 and once in shared L3. This duplicate copies re re reduce usable capacity. The right diagram combines both rules in one DRAM pool. When the prefix is needed, local process query the Redis shared mem index through shared memory, while peer nodes create through RDMA. The lookup retains the location of block A, allowing local process to access the data directly. Remote nodes instead fetch the KV data through a transfer engine such as Ink

**[11:35](https://www.youtube.com/watch?v=MODUbCmtxZY&t=695s)** So. This separation lets one stored copies serve both cache rules, without confusing lookup with data movement. We also propose to reduce the transfer between L1 and L2. The top links the the top box links the GPU and CPU copies to the same object identity A. When GPU needs A, the valid CPU copies is loaded into GPU memory along the blue arrow in the middle. And later if A is unchanged and the CPU copy is still valid, there's no need to write it back. So the cross out sign represents the path that we can skip. Useful copies can remain in both tier,

**[12:23](https://www.youtube.com/watch?v=MODUbCmtxZY&t=743s)** preserving fast GPU reuse while avoiding an unnecessary transfer to CPU memory. The label below defines the matching conditions. They should be the same model, compatible layout, and same namespace. And beyond reducing duplicated copies, we also explore spare resources on decode nodes. The prefill pool needs reusable KV prefix to avoid repeated computation that is local cache capacity is usually limited. The decode pool may have spare CPU memory and network bandwidth. Its decode workload remains the priority. The spare the spare resource block connects the shared KV cache through

**[13:13](https://www.youtube.com/watch?v=MODUbCmtxZY&t=793s)** memory and bandwidth limit. Prefill can then fetch cache prefix from its shared pool. When decode load arises, cache traffic should decrease to protect latency. This supports prefill through cache reuse rather than explicitly running prefill computation on decode pool and make better use of the existing resource. And the these ideas leads to the unified management of L1, L2, and L3. In the top box, one object identity links valid copies across GPU memory, local DRAM, and shared cache. These connections below

**[14:00](https://www.youtube.com/watch?v=MODUbCmtxZY&t=840s)** uh represents the coordinated decisions, where to read KV, when to transfer it, and which copies to keep or evict. On the right, spare decode resources can add capacity to the shared tier. The aim is to reuse existing copies before moving data again and choose a suitable source rather than always passing through every tier. The goal um more reuse more more usable cache capacity, less data movement and better resource use. And finally our fourth direction is to decouple S G Long from compute, transfer and storage engine. S G Long already provides useful

**[14:47](https://www.youtube.com/watch?v=MODUbCmtxZY&t=887s)** abstractions, for example, unified cache, unified Redis cache combines tree call with state specific components. And high cache storage provides L 3 read write and query interface. And for S W A member and set class represents different state types. These abstractions are starting point but cache operation still depend on scheduling, pool allocation and physical layout. The red panel highlights these remaining dependencies. We should build on the existing abstractions and a shared contract must cover semantics, layout, ownership and life cycles without requiring every backend to use one single tensor layout. So we propose a framework independent KV

**[15:40](https://www.youtube.com/watch?v=MODUbCmtxZY&t=940s)** and state contract in the middle. Where identity defines the model, version, tenant, prefix and component. And layout defines the storage format and shared ownerships. Life cycle defines the defines the validity, reference and completion events. Above it, thin adapter maps S G Long to a and other engine object to this contract. The policy call use it for lookup, shading, deduplication, migration and lifecycle management. Below it, pluggable adapters connects existing a compute, transfer, and storage modules.

**[16:30](https://www.youtube.com/watch?v=MODUbCmtxZY&t=990s)** Physical layout can remain different. Compatible compatibility negotiation, explicit conversion and consistency test defines the boundary. Also, unsupported case are rejected or fallback to a supported backend. So to conclude, Tensor Tacle X is exploring four ways to use interface resource more efficiently. Reduce attention KV replication with FSDP. Balancing serving with P + PD. Reuse shared cache with Flex KV and separate framework from backend details. And this includes both our current results and ongoing directions.

**[17:19](https://www.youtube.com/watch?v=MODUbCmtxZY&t=1039s)** And we will continuing to improve the efficiency and integration with S result. So that's all for my presentation. Thank you. [applause] >> Yeah, it's it's it's in CPU layer. Yeah uh but but DRAM is connect to CPU. DRAM is

**[18:07](https://www.youtube.com/watch?v=MODUbCmtxZY&t=1087s)** in our case DRAM is managed management by CPU. Right. >> It's KB
