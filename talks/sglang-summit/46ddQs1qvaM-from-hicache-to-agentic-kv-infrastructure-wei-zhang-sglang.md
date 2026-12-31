---
id: 46ddQs1qvaM
title: "From HiCache to Agentic KV Infrastructure | Wei Zhang | SGLang Summit 2026"
slug: from-hicache-to-agentic-kv-infrastructure-wei-zhang-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Wei Zhang"]
channel: "LMSYS Org Official"
duration_min: 18
published_at: 2026-12-08T17:39:39Z
video_id: 46ddQs1qvaM
url: https://www.youtube.com/watch?v=46ddQs1qvaM
youtube_url: https://www.youtube.com/watch?v=46ddQs1qvaM
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: true
---

# From HiCache to Agentic KV Infrastructure | Wei Zhang | SGLang Summit 2026

**Wei Zhang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=46ddQs1qvaM) · [Conference site](https://www.lmsys.org/)

## Description

Wei Zhang explains how SGLang decides whether a cached prefix is worth restoring as requests move across memory tiers and serving workers. He walks through HiCache, HiSparse and the unified radix cache, then shows how Alibaba connects them to Tair KVCache and tests serving policies for Bailian.

Full agenda title: From HiCache to Agentic KV Infrastructure: Evolving SGLang’s Hierarchical Memory and Unified Caching at Production Scale

Chapters
00:00 KV cache as inference infrastructure
03:16 Five stages of SGLang KV caching
05:30 One reuse path across three tiers
07:26 How HiSparse frees decode memory
09:06 Separating prefix identity from reuse
10:46 Restoring KV in parallel and disaggregated serving
12:08 HiCache and Tair KVCache at Alibaba
14:14 Testing production policies with HiSim
15:38 Next steps for agentic KV

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,386 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=46ddQs1qvaM&t=7s)** Thank you. Wow, what a summit. Yeah. Hello everyone. My name is Way Jang. Yeah. Today I'm going to share our journey in the past two years, you know community. Our talk is about from high cache to the agent KV infrastructure. So you know in the past two years Alibaba and community have worked very closely together to build a broader KV cache ecosystem. The biggest change today is that KV cache is no longer just a local prefix cache optimization. As context becomes longer the model architects become more heterogeneous and the agent workflows span multiple requests and engines. Kikach is becoming the data plan of the inference platform.

**[0:56](https://www.youtube.com/watch?v=46ddQs1qvaM&t=56s)** So today I'm going to work through our work, including Kache, Highspars, Unified Radics Cache, Distribut Serving, and our work. I will also cover our deployment related work, which is Care Cache and the Alibaba Cloud by inference platform. And finally, our goals: I will introduce the future of Aentic K infrastructure. So, let's start with the challenges that we're facing. So today, you know, the workload are changing. The models now combine full attention spent state space components, agent, introduce, you know, branches to cost long running sessions, and also we see the context length come

**[1:47](https://www.youtube.com/watch?v=46ddQs1qvaM&t=107s)** reaches tens or even hundreds thousands of tokens, with some workload, you know, that moving toward 1 million under the agent workload. So, under these conditions, finding the same prefix does not mean the state is immediately reusable. The system must make four connected decisions. The first is the index as you can see on the left right. So to solve the index problem you have to answer does the token sequence and the component state really match. And the second problem is the placement. You have to answer is the state on GPU host or shared back end and which ranks owns it which device

**[2:36](https://www.youtube.com/watch?v=46ddQs1qvaM&t=156s)** right and third problem is the movement. Should the system know the store, prefetch or demoted and through which path and the final is scheduling. When can the state be admitted, pinned, evicted or used by a branch. So combine all this together, a production cache hit must also satisfy the serving topology, storage location, ordering and the validity rules. A logical match becomes useful only when the placement, validation, transfer and the scheduling agree. So here you know we would summarize the SAN KV cash journey in five stages which we come through in the past two years. Uh

**[3:25](https://www.youtube.com/watch?v=46ddQs1qvaM&t=205s)** this is more than just official timeline. Each stage explains the contract of a caching system according to the change of the workload. The very first stage the problem we want to solve is just capacity right because HBM is too small right for K cach. So we begin with high cache and high radish tree that move the reusable state beyond the GPU memory into larger tiers. Then, the second stage you can see is a working set, because when models start to adopt different attention mechanisms, we start to develop high cache that keeps the state needed by the current computation host. And uh, you know, instead of treating

**[4:12](https://www.youtube.com/watch?v=46ddQs1qvaM&t=252s)** the entire history as equally important or, you only keep the very important hot entries right in HBM. Then the third stage is a semantics. We begin the work of unified rad cache to give full attention sliding window attention and a member a shared token identity while preserving different validity rules. Next the fourth stage is correctness. Yeah. So, with, you know, content parallelism, you know, uh, and other parallelism or, ego, you know, working mode, especially with disagregated prefill and decode reuse, must respect distributed ownership, right? In the distributed system, each system component must acknowledge

**[5:01](https://www.youtube.com/watch?v=46ddQs1qvaM&t=301s)** their order and the failure cleanup, and the last stage we call the workflow. We think that future cache state must understand sessions, branches, two intent and a checkpoints. [clears throat] The C begins to serve an agent treasury. Um you know the agent trace not just one request but the full trace in the lifetime. So first let's look into high cache. Yeah. Right. This is how everything starts. We developed high cache started project about a year and a half ago. High cache first address the capacity and the bandwidth. The top tier you can see is the GPU HBM for the hottest pages. The host DM

**[5:50](https://www.youtube.com/watch?v=46ddQs1qvaM&t=350s)** provides a largest local tier and faster restoration and a shared third tier can connect to systems such like moon cake 3FS or other based you know back ends. The key is not to simply adding a offload location. Each tier has a different role in this system. GPU access needs minimum latency. Host restore need page first behavior. So computation can start as soon as useful pages arrive. Right. The shared tier needs direct IO asynchronous movement and explicit life cycle management. So in the published evaluations you know high cache after we wrote it out it

**[6:38](https://www.youtube.com/watch?v=46ddQs1qvaM&t=398s)** reaches up to roughly six times higher throughput and and up to 80% reduction in the TTFT. The GPU assist IO reaches about three times compared to the baseline and the page first IO reaches about two times of the throughput. But to summarize the main lesson that we learned here is that capacity helps only when data movement overlaps with computation. This is the difference compared you know to other traditional you know data systems right you have to move it really fast and over overlapped with the GP computation. So more storage by itself is not enough. Next let's look at high sports.

**[7:27](https://www.youtube.com/watch?v=46ddQs1qvaM&t=447s)** So hierarchical capacity is still not sufficient for sparse attention, right? When the model start to evolve, the history may be extremely long when only a small portion of its participants in the current computation, right? So with more and more advanced attention mechanism changed your data access to the KV cach, so HighSpar makes KV residency follows the attention working set rather than full history length. It identify active pages, prefetches the state that will soon to be used, and demotes inactive pages to lower tiers. GPU and host memory therefore hold what the current computation needs instead of mechanically keep every recent token. There's an important

**[8:17](https://www.youtube.com/watch?v=46ddQs1qvaM&t=497s)** constraint here: offloading itself does not automatically improve performance at low concurrency; here, you know, the transfer latency may be fully exposed. At higher concurrency, the scheduleuler has more opportunities to hide the IO behind computation and other requests. So as the concurren at concurrency of 256, we can see that high spars you know exceed three times the baseline and under high pressure long context workloads. So the peak pro improvement reaches about five times. The result shows that working set policy, scheduling, batching and data movement must be designed together. Next, we will enter the field of unified

**[9:07](https://www.youtube.com/watch?v=46ddQs1qvaM&t=547s)** Rex cache. Hybrid models today introduce a more fundamental problem. Different components do not share the same definition of reusable state. Full attention can usually reuse a complete prefix. Steady window attention only depends on the active window and member and other state space models include recurrent state with different variety constraints. So maintain a separate cache tree for every component would duplicate the existing mechanism like indexing memory management and the life cycle logic. So unified radius cache separate two concerns here. The first is token identity. Components share one token key radics tree to answer whether input

**[9:55](https://www.youtube.com/watch?v=46ddQs1qvaM&t=595s)** sequence matches. The second is component validity. Anchor sidecards component specific rules determines whether each state object can be safely reused. So with this design the full attention side window attention member and other attention mechanism can therefore share the token pages and the life cycle management without losing their semantic boundaries. This give us a composable state management model rather than one large cache class. So that distinction is also important for agent KV. Future reusable state may include other things like tool result checkpoints B branch state and the other recoverable components. So shared identity with a separate value rules is a foundation for composing them safely.

**[10:44](https://www.youtube.com/watch?v=46ddQs1qvaM&t=644s)** The next step is the most important one. maintaining correctness across parallel and disagregated serving topologies in the um context parallelism pages from one logical um prefix may belong to different owner ranks. A local hit online rank is not enough. The system must compute the common logical prefix confirmed by odd owners. So for example in the pipeline parallelism every stage must consume the same order acknowledged prefix reuse is unsafe even the earlier stage advance while a later stage is not ready and even more for disagregated preill and decode. We also avoid retransmitting state that decodes already owns. decode reports decode pre prefix length back to

**[11:34](https://www.youtube.com/watch?v=46ddQs1qvaM&t=694s)** the prefill and the prefill sends only the missing surface. So we have a example showing, you know, what had really happens when you, you know, you run our distrib caching with dis aggregate serving. Um, but our time is limited I guess, but overall the lesson we learned here is the main point is not simply to maximize hits; the system must restore the correct state, remove only the missing state and the include acknowledgement order, and the failure to clean up in the program. Okay. Oh, so this slides you know they summarize a public architecture which I believe is probably first time to be shown in the public about Alibaba's bin inference platform. So

**[12:21](https://www.youtube.com/watch?v=46ddQs1qvaM&t=741s)** this is just a abstraction but it shows from the left side um you can see the bin uh inference platform which can access the inference API which primary the chainway model and other open source models but in the middle is our you know serving layer right. Yeah. So um as long I high cache in the middle you know first handle the local reuse. L1 there is the GPU HBM for hot pages and L2 is the host DM for local restoration. Unified radics provides a consistent identity model and the high cache connector links the inference engine to the global KV cache service and in the deployment we develop a um a system called Terra KV cache. Uh, Ter Cafe cache has two distinct path. The upper, we call a KIC cache manager,

**[13:09](https://www.youtube.com/watch?v=46ddQs1qvaM&t=789s)** which manage the metadata, uh, um so and also the policy, include the prefix or window matching, location, clap, quota, reclaim nation, and two-phase rights. And the lower side is the cable catch pool, which means the storage or data plan, right, that provides a direct data path to memory, SSD, and remote storage back end. The connected ctor queries KBCM for a hit location or a regular allocation, then move the KV pages directly to or from the selected back end. The buck data does not pass through the KVCM. So the metadata plan and the data plan can scale independently. This connects the engine local GPU and host hierarchy to a cloud scale shared

**[13:59](https://www.youtube.com/watch?v=46ddQs1qvaM&t=839s)** pool. So binding workloads can rediscover and restore long prefix state across elastic replicas while the inference engine still you know prioritize the lowest latency local path and uh as a configuration space growth pre online trial and error becomes too expensive. This is why we develop high seam for production deployment simulation right because it will be too expensive for you to try out different sort you know configurations for different model and workload. So highim is a you know hierarch simulator that integrate very closely with s to allow the deployment to be simulated to get the you know optimal configuration. It preserved the very latest scheduling,

**[14:47](https://www.youtube.com/watch?v=46ddQs1qvaM&t=887s)** batching, prefix reviews and catch state logic while using a virtual block clock to model expensive computation and tier transfers. So online TTFT TPOT throughput and cache bottlenecks you know then calibrate in the next simulation cycle. You can as you can see uh in the referenced scaled practice this loop can you know in our practice can you improve this heat rate by about 7% while improve our overall dep deployment evaluation uh time by t efficiency by 10x but you know remember simulation does not replace production validation. It narrows the search space, reduce the low, you know, value experiments and makes each online result improve in the next decision.

**[15:37](https://www.youtube.com/watch?v=46ddQs1qvaM&t=937s)** And last is our final slide that which we start to look into the future on the left is the target control loop. You can see the system receives signals from sessions, branches, sub aent and tool cost. It orchestrate prefetch, pin, demotion, eviction and checkpointing. So we call signals and then we have sher node that share the state across prefield and decode engines TTFT throughput misses and divergence and the failure completes the feedback loop. On the right side you can see our view t agentic k infrastructure um that we think it contains four key capabilities. First is the um the workflow identity. We want to handle sessions, branches, tool intent and the checkpoints need a unified life

**[16:25](https://www.youtube.com/watch?v=46ddQs1qvaM&t=985s)** cycle beyond the token prefixes. And next is the portable state. The reusable state must move across tiers and engines without reconstruction. The third property is you know policy autonomy. The system should make placement, prefetch and eviction decisions using you know reuse probability, latency, cost and correct constraints. And the last problem we call it you know close loop proof. Every policy updates should be continuously validated through high scene the online traces and the field signals. Our target state here is very simple. We want the correct reusable agent state follows the workflow across the storage tiers inference engines and agent

**[17:14](https://www.youtube.com/watch?v=46ddQs1qvaM&t=1034s)** workflows turns the KV state becomes a workflow resource not an engine local side effect. So to summarize we believe that KV cache is evolving from a local prefix you know optimization into a workflow aware inference data plan. High cache expands capacity. Highspars manages the dynamic working set. Unified radius tree um separates the shared identity from components validity and the distributed protocols preserve correctness across serving topologies and finally high seam and the production feedback drive the continuous improvement. So our next step which we want to continue working together with the the great excellent community uh is to bring

**[18:03](https://www.youtube.com/watch?v=46ddQs1qvaM&t=1083s)** these capabilities together as agent cave infrastructure. Thank you. [applause]
