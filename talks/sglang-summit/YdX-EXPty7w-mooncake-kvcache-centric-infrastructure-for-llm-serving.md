---
id: YdX-EXPty7w
title: "Mooncake: KVCache-Centric Infrastructure for LLM Serving | Shangming Cai | SGLang Summit 2026"
slug: mooncake-kvcache-centric-infrastructure-for-llm-serving
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Shangming Cai"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-10T22:40:05Z
video_id: YdX-EXPty7w
url: https://www.youtube.com/watch?v=YdX-EXPty7w
youtube_url: https://www.youtube.com/watch?v=YdX-EXPty7w
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Mooncake: KVCache-Centric Infrastructure for LLM Serving | Shangming Cai | SGLang Summit 2026

**Shangming Cai**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=YdX-EXPty7w) · [Conference site](https://www.lmsys.org/)

## Description

When prefill and decode run on separate machines, the serving system has to move KV-cache data quickly and decide where to keep it. Shangming Cai traces that path through Mooncake’s Transfer Engine and distributed store, then explains their roles in SGLang disaggregation and HiCache. He closes with changes in Mooncake 0.3.14, including faster transfers, a Rust store, and collectives that can recover from failed ranks.

Chapters
00:00 Mooncake and the serving platform behind Kimi
03:12 The Transfer Engine’s zero-copy API
04:48 The distributed KV-cache store
06:28 Prefill/decode transfers and the HiCache L3 tier
11:40 Faster same-host and remote transfers
13:04 Store-RS, memory pooling, and storage tiers
14:24 Elastic collectives and accelerator support

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,942 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=YdX-EXPty7w&t=8s)** Hi everyone. Uh I'm Showming Tsai and I'm the Okay. Can can I take this? Okay. Uh I'm the maintainer of Sglang's PD disaggregation and I'm also one of the Mooncake maintainers. Uh today my topic is about Mooncake. Uh Mooncake is an open source infrastructure layer for large language model serving uh that is built around one idea. Treat the KV cache as a as a first class cluster wide resource. In the next 15 uh minutes, I will explain what Mooncake is and how its pieces fit together and show where it sits inside Sglang today and walk through what landed uh in the

**[0:56](https://www.youtube.com/watch?v=YdX-EXPty7w&t=56s)** latest version. Okay, uh three parts again. First, Mooncake uh overview for the potential uh potential new user today. Yeah. And second, uh Mooncake inside Sglang. Uh the PD transfer backend, the high cache L3 tier and RDMA weight update. If you run Sglang, this is the part you will use. Okay. The third is what uh what is new in the latest version V0.3.14 version. The core idea of Mooncake is trading more storage for less computation. A chatbot or an agent re-reads the same prefix over and over. Recomputing that prefix is the most expensive thing a GPU

**[1:47](https://www.youtube.com/watch?v=YdX-EXPty7w&t=107s)** does. Why every node in the fleet has DRAM and SSD sitting mostly idle? So Mooncake split prefill from decode and pull that idle memory uh into one distributed KV cache that any instance can hit. The fast 2025 paper, which won best paper, measured 59 to 498% more effective request capacity under SLOs on real trace. Today the project is uh the storage and the transfer layer under SG LAN, Dynamo and Tensor RTLM with about 7,000 stars, 400 contributors and 67,000 Python wheel downloads per month. On the right is the component

**[2:39](https://www.youtube.com/watch?v=YdX-EXPty7w&t=159s)** uh map. Uh the transfer engines, uh the inference engines and IO framework uh at the top. In the middle, the three component they call uh P2P, P2P four-way update and checkpoint and the EP and process group uh backend for collectives and the store for KV cache. All of them sits on the transfer engine, which speaks every fabric at the bottom. Uh let me go through those layer from the bottom up. Transfer engine is the data plane. Everything else is built on it. It is an in-process library. The two abstraction that matter are the segment, a remotely addressable piece of memory, DRAM or accelerator memory.

**[3:27](https://www.youtube.com/watch?v=YdX-EXPty7w&t=207s)** And a batch transfer which move many slice in one call, uh strip across all the necks on the node. Okay. One API cover every fabric. That is the core idea of Mooncake transfer engine. It covers RDMA over rocket, InfiniBand, ERDMA and EFA, TCP, MVLink and multinode MVLink. And also shared memory, CXL, uh non-volatile memory over fabric, GDS and the vendor fabrics on Ascend, Higon, Intel and others. Metadata can live in ETCD, Redis or HTTP or be exchanged peer to peer with no centered service at all. The chart is the benchmark uh in uh in

**[4:18](https://www.youtube.com/watch?v=YdX-EXPty7w&t=258s)** Mooncake Repo with me uh a 40 gigabytes KV transfer on 4 byte 200 gigabytes rocket. 87 gigabytes per second we can achieve on 8 byte uh 400 gigabytes uh we can achieve like 190 gigabytes per second. That is 2.4 and 4.6 times faster than TCP. Uh Mooncake store is the distributed KV cache pool on top of the transport engine shared by uh okay. Share uh okay shared by every engine in the cluster. The design rule is control plane versus data plane. The master service is control plane only. It owns

**[5:07](https://www.youtube.com/watch?v=YdX-EXPty7w&t=307s)** the object directory, lease allocation and evict eviction, tenant quarters and segment membership and it has a standby for high availability through leader election. It never carries payload and client move bytes peer to peer, a pre-fill client, a decode client and a high cash client each talks to the master only to lease and locate and then reads or writes the segment directly over RDMA and link or TCP uh zero copy. Storage tiers go from DRAM and VRAM segments through a non-volatile memory over fabric and local SSD to DFS shared such as three uh 3FS at 3 compatible object storage and CXL.

**[5:59](https://www.youtube.com/watch?v=YdX-EXPty7w&t=359s)** On G uh on GB 200 with agentic trace, hit rate uh hit rate from 1.7% to 92%, 3.8 uh times the throughput and for uh 46 times lower 50 59 uh TTFT and above 95% hit rate skating near linear ly to 60 GPU. Uh now where this sits inside Sllang, there are two integration points and both are uh are like uh Okay. Both are uh like implement with the help of Mooncake community and Sllang community. The first is PD disaggregation.

**[6:47](https://www.youtube.com/watch?v=YdX-EXPty7w&t=407s)** Mooncake is the default KV uh transfer backend. Prefill writes KV pages out, uh the tail read them in over the transfer engine on like uh such as RDMA, TCP or NVLink. On a 1P1D 3 275 uh uh 35 billion setup with four uh 400 gigabytes NICs, it picks at 164 gigabytes per second. 82% of line rate in practice, uh 32k token prompts about uh 12.6 gigabytes of KV moves in 77 milliseconds, roughly 2% of TTFT. Compare with a non-disaggregated

**[7:35](https://www.youtube.com/watch?v=YdX-EXPty7w&t=455s)** deployment, inter-token latency drops about 30%. The second is high cache Mooncake store is the L3 tier under uh GPU HBM and host DRAM for both pool. In the LMC's uh multi-turn benchmark on DeepSeek V4 Flash with a 500 gigabytes external store tier, the hit rate in later turns stay near 98% and effective input throughput reach 145,000 per second versus 5,000 uh 9,000 with L1 alone. And for uh RL and model up the way uh model updates, RDMA uh peer-to-peer weight transfer took a

**[8:24](https://www.youtube.com/watch?v=YdX-EXPty7w&t=504s)** trillion parameter K2 updates from uh 53 seconds to 7.2 seconds. Tent stand for transfer engine next. It exists because of of the limitation in the classic Mooncake transfer engine. Uh yeah. A classic uh transfer engine binds a process to one transport, a strip across next uh statistically, and when a link degrades or fault happens, it throw the arrow back at the applications. Uh that is stay blind stripping. It ignore uh congestion and great failures. And it stand uh and it strains band wide. So, Tent turn the request around. The application say what to move uh with an intent such as for guard get

**[9:15](https://www.youtube.com/watch?v=YdX-EXPty7w&t=555s)** background prefetch, migration or weight loading plus a priority and a deadline. The runtime decide the transport and the path personalize. The core mechanism is like spraying. Transfer are cut into 64 kilobyte slice and sprayed across rail uh weighted by live band wise telemetry. A rail can be healthy, degrade at halfway or pass with the half open trial. If a transport uh if a transport fail, the runtime resubmit on the next one up to three attempts with whole staging when there is no direct packs. Uh force are uh healed not thrown away. So uh in high cash on 3 uh 235

**[10:06](https://www.youtube.com/watch?v=YdX-EXPty7w&t=606s)** billion 1.36 times the input throughput and 26% lower P90 TTFT versus classic transfer engine. Checkpoint engine weight update are 20 to 26% faster. A NIC lost all uh a NIC lost show up as a sub 50 millisecond dip. And over GB200 multinode NVLink, it picks at 782 gigabytes per second. It is all in today. Uh you can set a mooncake use hand equals to one or true uh behind the same API. Uh but it you need to build with uh use hand on with mooncake and the new new release will already include this. At SG side, uh you can also use this in

**[10:57](https://www.youtube.com/watch?v=YdX-EXPty7w&t=657s)** the latest main now. I just uh like merge that integration PR uh one hour ago, so it is support now. So, uh what trans recently? Yeah, uh there are four area. Uh faster transfer engine, uh shared memory, uh transport, a learner RDM hot pass and high performance TCP intent. The store plus a brand new masterless implementation called store RS uh and the EP and process group backends and platform uh more uh hardware and more distribution. I will take them in that order. Quickly. Okay. Three groups of work on the transfer layer. Same host, a Pox

**[11:47](https://www.youtube.com/watch?v=YdX-EXPty7w&t=707s)** shared memory transport. Also a DRAM to DRAM copy on one node never touch a NIC and the store use it for local copies. The RDMA hot hot pass slice uh preparation is now pipelined with posting uh completion as a signaled once every end work uh request with the per queue pair first in first out instead of every request. Notification on native RDMA and there's an up in adaptive congestion controller. To caveat the pipeline in and the congestion control both landed days before the release, so treat them as new. Tense high performance TCP, it is now a real fallback rather than a slow

**[12:38](https://www.youtube.com/watch?v=YdX-EXPty7w&t=758s)** pass. A thing chronously, we will like offload send and receive a land across rail, large read strip across rail per peer land rotation and idle connection retired. Underneath more Prometheus metric, a serialize the RDMA endpoint life cycle and checksum that survive high availability promotion compute with CRC. On the store side, the headline is store RS, a masterless implementation in Rust. There is no master on the route hot pass. A client hashes the keys with weighted hashing over the life list to pick a primary route authority plus mirrors. Updates with compare and swipe

**[13:26](https://www.youtube.com/watch?v=YdX-EXPty7w&t=806s)** swap and the metadata backend Redis or ETCD hosts only these segments and policy. It keeps the mooncake programming model and reuse the transfer engine data path, but it has its own API. It is a parallel implementation, not a job in replacement for the C++ store. So you can choose one. Second, extended GPU memory pooling. Host memory is exported over multi-node NVLink so that peers GPU read it directly. Today that is GB 200 and GB 300 NVO 72 up in and technical it is a tensor transport feature. Uh third, Tennessee. Tennessee namespace is the master, a quota policy

**[14:16](https://www.youtube.com/watch?v=YdX-EXPty7w&t=856s)** and a peer tenant watermark that evicts instead of rejecting uh rise under pressure. Okay. Mooncake EP is a DBP style dispatch and combine that uh know which ranks are live. The elastic buffer router around a dead ring and a replacement join the same slot. And this release as an NCCL device API backend recovery after rank replacement and an all-in elastic peer uh lifecycle. Okay, since uh there is uh no time is crossed, so I will like speed it up. And as for platform, uh the metrics show depths honestly. Orange is the native fabric pace uh path. Dark orange, a delicate transport. Gray is host stages

**[15:06](https://www.youtube.com/watch?v=YdX-EXPty7w&t=906s)** all experimental. Intel XPU is new across the whole stack. Uh PCIe peer-to-peer, GPU direct RDMA through DMA buffer, uh GDS through a cool file compatible library and hall staging in transfer engine store and EP. Internode is still TCP or DMA. Uh a send gain the memory fabric transport and a native UB point HCCL HCCS alignment and AS rocket host segments. Then the long tail, high-gone DCU with high link, meta X with IB GDA, more thread Musa Byron Super AWS Tranium over EFA and Cambricon MLA, which is hot stage TCP today. TPU is experimental. On distribution,

**[15:55](https://www.youtube.com/watch?v=YdX-EXPty7w&t=955s)** we're up to Python 3.14 with Cuda, Musa and memory fabric variants, uh Docker image and build for Mac OS, Mac Mac OS, killing OS and risk five. 67,000 Python wheel downloads per month, so. Uh so that is Mooncake. Thank you. >> Yeah.
