---
id: kU5tFWsV5Qs
title: "High-Efficiency, Production-Ready Inference | Liangsheng Yin | SGLang Summit 2026"
slug: high-efficiency-production-ready-inference-liangsheng-yin
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Liangsheng Yin"]
channel: "LMSYS Org Official"
duration_min: 17
published_at: 2026-12-04T05:26:26Z
video_id: kU5tFWsV5Qs
url: https://www.youtube.com/watch?v=kU5tFWsV5Qs
youtube_url: https://www.youtube.com/watch?v=kU5tFWsV5Qs
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# High-Efficiency, Production-Ready Inference | Liangsheng Yin | SGLang Summit 2026

**Liangsheng Yin**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=kU5tFWsV5Qs) · [Conference site](https://www.lmsys.org/)

## Description

When two requests share the same prompt, what can an inference engine reuse? Liangsheng Yin of RadixArk traces that question from the original RadixAttention prefix cache to SGLang 1.0’s unified radix tree, which coordinates full attention, sliding-window attention, and recurrent state in hybrid models.

Yin shows how SGLang prepares the next batch while the GPU runs the current one, why breakable CUDA graphs help with prefill, and how speculative decoding verifies multiple candidate tokens in a single pass. He closes with how HiCache and HiSparse manage long contexts and how an opt-in unified memory pool lets hybrid models use space that would otherwise sit idle.

Chapters
00:00 From repeated prompts to RadixAttention
01:43 Scaling out with HiCache, speculative decoding, and disaggregation
03:52 What comes together in SGLang 1.0
04:56 Overlapping CPU scheduling, GPU work, and cache transfers
06:47 CUDA graphs for decode and breakable graphs for prefill
08:38 Rust hot paths in the radix tree and frontend
09:53 Sharing prefixes across hybrid attention layers
12:35 Speculative decoding with EAGLE, DFlash, and confidence scores
14:43 Disaggregated serving and parallelism
15:20 HiCache and HiSparse for long contexts
15:41 Unified Memory for hybrid models

Recorded on Day 1 of SGLang Summit 2026, November 12, in the RadixAttention Room at Fort Mason in San Francisco.

Slides

Summit agenda

## Transcript

*2,286 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=8s)** Yeah, today we're going to talk about the S S S 1.0 the release we're working on. Yeah, so first I will spend a few minutes to talk about the history, like how we make here today, and then we I will talk about the work together today. So I think in the main stage, let me talk about this also. So let's start with the 2024. We found a we found a simple way that the the one system prompt can be sent to the engine for multiple times, so the engine they will do the redundant computation. The simplest idea is that we cache this

**[0:58](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=58s)** system prompt or the or the shared prefix, which makes the range attention. This can save the cache, reduce the computation. Then we brought a lot of optimization on top of this. It's the it's the compressed finite state machine to accelerate the constraint encoding. And we to to to eliminate the the CPU overhead, we introduced the zero overhead batch scheduler, and it's widely adopted among nearly all the engines. Also we brought the data parallel attention for the MLA cache, and all this together we push the K zero support for V3 at December 2024. So the year of 2025 is a year of scale

**[1:48](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=108s)** out. To serve the to serve all the requests in production, we brought the speculative decoding. At that time it's go and also the high cache host memory foundation has been integrated into Epsilon. Uh at that time we also supported the preview and decoding segregation, also the large scale expert the large scale expert parallelism. And also we support training your own draft model with Fast Forge, uh which is also an open source framework in the Epsilon ecosystem. Um all these together makes to the uh large scale deployment of with with three is a blog published in the mid of the 2025.

**[2:36](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=156s)** Yeah, yeah, it's 2025. Yeah, so um on top of the spec speculative decoding and the overlap scheduling, we combine these two features together to make the spec a native feature to support even under speculative decoding scenario the CPU had it nearly zero. So here comes the 2026. 2026 is kind of a a model a year for hybrid open source models. In 2026 there like every frontier open source model they have different components for the attention part. For example, they have the full KV, the sliding window KV, the compressing KV, the KDA

**[3:25](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=205s)** KV which is a linear attention. So this actually brought a lot of changes to the memory management policy and also the KV reuse policy. Uh on so we are trying to solve this by introducing the the components on this page is a unifying tree and unified memory and the rust core of the tree. Yeah, I will I will dive deep into these three pop components later. So so today we announced the releasing plan for Epsilon 1.0 which kind of highlight um three parts is the uh keep the execution moving, which is a the asynchronous runtime uh

**[4:12](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=252s)** and the for full support for both preview and and the speculative decoding widely adopted. Also we use the unified registry, high cache, high sparse, unified memory to make the production deployment ready and make the state reusable across different requests context users. Also to scale the engine, to scale the deployment, to scale your production, we introduced the disaggregation uh different kinds of disaggregation and different kinds of parallelism and also the uh Yeah. So later I'm going to talk about the pieces working together today. Uh it's a little bit technical.

**[5:00](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=300s)** Uh so the part is uh uh you can understand it as a like a two things. They are executed in the engine, but they are not uh supposed to have the dependencies. For example, uh in the overlap scheduling uh when you are executing the batch N, uh you can prepare the batch N + 1 in advance. So all the CPU and GPU execution they can be overlapped. Uh actually uh in Hopper or in older hardwares, uh the CPU execution is not so uh is the this comparing to the GPU execution, the CPU execution time is not so long. So this only brought maybe 10% of the improvement uh in older GPUs, but

**[5:49](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=349s)** it this bring a lot of benefits for Blackwell GPUs, especially for the Grace Blackwell because the their CPU is quite slow. Yeah. Uh so that is the first aspect of the overlap overlap for the scheduling part. Then there is a multi-stream Uh for example, the router expert, the shared expert in the There are have no dependency, so we just overlap their computation in the forward pass and then combines output. So this can uh fully utilize the the uh in the GPU. Also uh for the transfer part uh when we are do the layer computation and also we are preparing the layer for the uh n plus one. That is uh uh integrated into the high cache to

**[6:36](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=396s)** make the high cache uh transfer part is not a blocker uh for the for for the memory retrieval from the L two and the L three cache. Yeah, and also we uh the another highlight is our full graph support. Uh like everyone knows that uh to launch kernels, we have a small cost for each kernel. In the traditional forward pass, there are maybe hundreds of kernels launched in one step even for one layer. Uh this overheads for the CPU launch, uh for the GPU launch, the CPU overhead by this by the GPU launch adds up becomes very huge. So in the decoding cases, uh the traditional solution is to add a

**[7:24](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=444s)** full graph to support all the uh kernels that they launch into into one uh huge uh code graph. But this doesn't work for preview because preview uh every request in the preview batch, their lengths are different and dynamic. You cannot have a uh perfect way to capture uh some some layers during preview to make it like a fully graphable. So we introduced the breakable full graph which we only capture the full graph for the graph for the component for the layers can be can be can be graphized and mark the eager region. Uh just a place a mark here and update all these output into the fixed buffer of the next raft layers. So this

**[8:12](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=492s)** can be combined together as a and can reduce the overhead for like a for example the the eager launch can be overlapped can be can be hide by the graph execution and the graph execution can also be hide by the by the eager part or by the previous part. So this is this works for most of the small chunk review during Yeah. And also when your production deployment gets larger and larger as we even the Redis tree match Redis tree eviction insert become a bottleneck for your workloads especially the workload you have so many to calling

**[9:00](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=540s)** small grounds some some strange input. So this will bring a lot of overhead to our native Redis tree. So we just make this a rust component to to to fully reduce the CPU execution time for this. On our experiment this can bring up to 38% lower And also for the front end part we also have the rust like processing image processing the recipes. It's not recipes processor for example the they open source their which just render to formalize the users JSON file into the token ideas. So we also integrate this so there's a native

**[9:48](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=588s)** rust components in our front end processing parts. Yeah. So yeah I that is a perfect sharing native runtime is also another highlight of our engine and also is a core feature in our 1.0 release. Imagine when you have three different components of the hybrid memory force. For example, I think in some recent models like the GLM-X. So they will have the full attention and they will also have the sliding window attention. They they will also have a linear attention. Like three of these components, they are like across different layers. They have to be managed efficiently.

**[10:38](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=638s)** So the first challenge is the memory pool. I will talk about the memory pool solution later, which is the unified memory pool. Another another challenge is the prefix sharing part because previously we just treated treated every token as a as a part of the full attention. Actually, sliding window just follow the latest boundary you decoding where where you decode. And the linear attention just a recurrent state in in your in your request. So all of these if you want to do a perfect perfect perfect cache, you have to match all of the states across all the all the layers. So the older way to do that is we maintain combination for for full attention plus sliding

**[11:25](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=685s)** window or sliding window plus linear attention or full attention plus linear attention. All of these they have different methods to support it. So we think it's complex and we we lack a unified abstraction to follow all of these tree cache, tree matching, tree mixture. So we introduced the unified radix tree. And also all the runtime they are designed around this unified radix tree with the with our tree APIs. In the unified radix tree, there will only be one logistic radix tree holding up the token slots. And all the attention parts, the full attention, the sliding window attention, the linear attention, they were managed by their own components. And they are interacting with the

**[12:12](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=732s)** logistic uh to manage their own uh memory eviction, memory matching, and they are shared under the same protocol to maximize the cache hit rate. That is uh why as long can achieve higher high nearly highest cache hit rate uh across all the memory management policies. And the next part is the speculative decoding. Uh in the 1.0 release, we also treat the uh speculative decoding as the uh the first class citizen because uh you always have to deploy the speculative decoding in your in your production. So the basic concept the concept behind this is

**[12:59](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=779s)** uh you have in the normal decoding, you have to do the auto-regressive generation uh pass by pass. Every iteration you generate only one token. Uh in speculative decoding, you generate uh a lot of tokens, uh some draft tokens or candidate tokens in a in a cheaper way than you use the target model to do the re-calculation uh in one pass. Uh we support the eagle speculative decoding and the D Flash and D Spark with speculative decoding at the same time. Uh the eagle used the also auto-regressive draft model to generate candidate tokens and D Flash used a kind of diffusion-like way to generate multiple tokens in one forward pass. Besides the D Flash, uh we also adopted

**[13:48](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=828s)** the first open source engine to adopt in the confidence scheduled uh like the verification the confidence based verification which which we which we use the which we use some confidence layers to tag every token's confidence that we we can train all the like uh in the in the traditional way in the in the verification, you may have to verify all the token but with the confidence head, you can get a scores and calculate the budget before the forward pass happens. If some tokens there like their confidence is too low, you can just skip them to reduce the verification time in the forward pass. And that is the result we do for the for the

**[14:37](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=877s)** for the for the non-spec with ego MTP and And also we support different kinds of aggregation and disaggregation. The aggregated service just place all the engine in one round time. The preview decoder operation is to use the KV transfer to connect them. The the encoder split and the encoder preview decoder just another type of the disaggregation. And we also support different kinds of parallelism inside each work group like the vanilla way is the tensor parallelism and we also support the data parallel for tensor parallel, also the expert parallel and also the and also the convex parallel and also the decoding chunks parallel to split the for different ranks. And that is the high cache and high

**[15:24](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=924s)** sparse I just introduced uh before. High cache retain the KV history across different storage layers like host layer and external storage layer and the high sparse is just uh uh evict the the the inactive tokens when there is doing sparse attention. Yeah, the last part is the unified memory. Uh that is the first challenge I just mentioned before when there is multiple hybrid parts. If you use the fixed the pool size for different components, then when the context getting longer and longer, then the previously fixed the pool size may not be so flexible. For example, if you you allocate the in this illustration, you may allocate the new full tokens even there is free even there is free free space for the

**[16:12](https://www.youtube.com/watch?v=kU5tFWsV5Qs&t=972s)** other components, you cannot use their full space. So we just pulled up idea of the unified memory. It all of these pool size are elastic and they were they were managed by by some virtual mapping system to keep your your virtual your virtual address like not not like steady across the different passes. Yeah, that is today's program the 1.0 and also the Thanks for the attention. >> Thank you very much. [applause] [music]
