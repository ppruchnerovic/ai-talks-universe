---
id: yUaqfwXmaxQ
title: "Efficient Long-Context Inference with SGLang: Lessons from Xiaomi MiMo | Chen Zhang, Yingchun Lai"
slug: efficient-long-context-inference-with-sglang-lessons-from
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Chen Zhang"]
channel: "LMSYS Org Official"
duration_min: 22
published_at: 2026-12-08T17:39:07Z
video_id: yUaqfwXmaxQ
url: https://www.youtube.com/watch?v=yUaqfwXmaxQ
youtube_url: https://www.youtube.com/watch?v=yUaqfwXmaxQ
tags: []
topics: ["Inference, serving & GPU infra", "Prompting & context engineering"]
transcript: true
---

# Efficient Long-Context Inference with SGLang: Lessons from Xiaomi MiMo | Chen Zhang, Yingchun Lai

**Chen Zhang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=yUaqfwXmaxQ) · [Conference site](https://www.lmsys.org/)

## Description

Yingchun Lai and Chen Zhang explain how Xiaomi serves MiMo requests with long conversation histories. They follow KV state from sliding-window attention through local and fleet-wide caches, then show how staging it in host memory and scheduling by uncached work changes what the decode GPUs can handle.

Chapters
00:00 Long-context inference at Xiaomi MiMo
03:00 Why effective KV reuse matters
04:10 Sliding-window-aware prefix trees
07:12 Overlapping KV transfers with computation
08:30 Turning the fleet into a KV store
11:10 Managing draft and target KV windows
13:52 Avoiding early reservations on decode GPUs
17:42 Scheduling by context and uncached input
19:56 How HySparse2 shares KV

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,149 words · source: supa (en, exact timings)*

**[0:10](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=10s)** Hello everyone. I'm Yunsheng Lai from Xiaomi AI platform. Today Chen Zhang and who leads the Xiaomi MiMo Xiaomi MiMo inference team [sighs and gasps] and I will share what we've learned about the uh about efficient non-context inference while serving MiMo with S J Lang. Okay. Let's take a quick look at the agenda. I'll start with a brief introduction to Xiaomi MiMo and the challenges of non-context serving. Then I'll cover KV cache management introducing uh including hybrid survey G cache and draw window KV cache management for specu speculative decoding. Uh Chen will then uh take over with GPU memory allocation for PD disaggregation,

**[1:01](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=61s)** request bucketing, routing and routing. And she will finish with heavy sparse too and how model and system co-design can improve inference effec efficiently. Okay. Uh let's begin with Xiaomi MiMo's introduction. Uh Xiaomi MiMo began with with a 7 billion parameter model in April last year. And in December we released the V2 Flash with 309 billion total parameters and uh 15 active 15 billion active parameters, hybrid survey and three MTP layers. And this is also the our first first cooperation with S J Lang community.

**[1:49](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=109s)** And together together we delivered the D zero support for this model. And uh as model capacity and long and context length grow. Our our influence is infrastructure has to keep pass. Beyond the model milestones and let's take a look at some publicly valuable usage data. Uh this is a snapshot of open routers monthly leadership of uh for October this year. Uh they highlighted Xiaomi V 2.6 flash industry ranks fifth with 35 training tokens shown for that month.

**[2:36](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=156s)** And in this finger covers only the open router traffic. Xiaomi Mi Mo's total usage also include other channels and applications uh and is substantially higher. This this public snapshot gives us a sense of how the scale will be serving. And at this scale what what determines the cost of long context influence uh for some for the same contact lens a drop in cache hit rate from 95 to 90% doubles the uncache token count. Actually compute time also depends on how much history the those tokens attend to. We first need enough capacity to retain

**[3:26](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=206s)** historical KV. Uh first high hybrid SWA reduces the state stored per context and high cache and uh high cache expand the capacity and keep that state usable for longer. Once we get a hit uh we need to move the KV efficiently. Small smaller transfers and layer wise loading have overlap data uh movement and computation. During decode long context KV limits batch size and early memory reservation reduce the available space for running requests. Let's start with the prefix cache semantic

**[4:14](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=254s)** under hybrid SWA. This window this window size in this example is four. Each node carries both full attention and SWA state. Full attention retains the whole history while only some SWA positions may remain valid. A logical node can therefore stay in the tree after part of its SWA has been released. At look at the look at node three on the right side. Its first four SWA positions has been released while the last four remain valid. Our internally implemented cache tricks the state with a logical node

**[5:03](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=303s)** while preserving the full attention prefix tree. The the upstream design represents this boundary so no node state component tombstones and node splitting were needed. Matching also need to check a window across nodes on the left side. EF and GH together provide four consecutive live SWA positions allowing an eight token prefix hit but the EF segment along can't cover the window. On the tree tricks our tree tricks SWA validate per token but the physical level so memory and memory allocation and release

**[5:53](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=353s)** remain page aligned. With the state presented correctly we can decide which SWA positions to release and which window to returning. We actively shrink request private at boundaries such as perfect chunk and the request completion. Most of the history outside the window can be released while the current tail and selected reused points are retained. We distinguish the request private state from shared state owned by the prefix tree. Then shrink a request history. We preserve tree owned state that is still reusable uh at request completion.

**[6:44](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=404s)** We publish the we publish the state we want to retain into the tree. Yes. Keeping strong windows can can create more opportunity for future for future hits and consume additional cache capacity. The dynamic branch protection shown here is optional and enabled enabled by default. Reducing KV has another benefit. It makes loading easier and to hide behind computation. Uh the upper line timeline shows the HOD loading and the lower timeline show shows computation. Four attention layers load the cache the history prefix. SWE layers load only the retained valid

**[7:34](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=454s)** window positions. So their transfer variance differs substantially. We we prepare the full and SWE index mapping. Issue copies layer by layer and record read events for each layer. Uh we compute the when computation reaches a layers a layers KV buffer rate uh it waits for that layers event. This lets later layers continue loading while earlier layers compute. Small SW windows makes many of these transfers short enough to overlap effectively. How much overhead we hide

**[8:23](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=503s)** depends on the prefix length, bandwidth, and the player compute time. Okay. Local memory help us move KV quickly and shared storage determines how much history we can keep and for how long. GCache pulls DRAM and built-in NVMe SSDs across GPU hosts into a distributed L3 cache. Memory and SSDs belong to the same tier and are connected through the GPU fridge RDMA net network. Each host keeps a local L2 for fast exchange with HBM and share L3 provides more capacity and reuse across

**[9:12](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=552s)** across nodes. This expands history historical KV retention using hardware already available in the fridge. We have reached a peak aggregate KV read write throughput of 2 terabytes per second across one of our cluster using the GPU NICs. That capacity and that capacity and bandwidth support longer retention and reuse across serving instance. Okay. Let's look at how GCache scales and handle failures when it run along runs alongside GPU workloads. The GCache master handles heartbeats and

**[10:02](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=602s)** service discovery. Clients allocate data nodes through consistent hashing and access them directly over RDMA. This lets us at capacity without concentrating the data traffic at the master. The SDK uses dependent unsynchronized workers to slice, dispatch, and collect requests, share the memory persistence, zero copy transfer. RDMA communication stack and NUMA and rail affinity help us use the available bandwidth. Co-location also requires robust handling of hung hosts, disk failures, and network interruptions.

**[10:50](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=650s)** L3 provides the main capacity with a single copy, while a smaller L4 protects recently used KV. Uh we fail fast where user user backup when available and fallback to recomputation. Speculative decoding introduces an additional KV KV state that bring us to the deflash. Deflash proposed proposes some multiplied tokens for the target model to verify, creating an opportunity to reduce several decoding steps. We also need to manage the drafter's own KV and the state using during verification. In this configuration, the

**[11:40](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=700s)** target SW window is 128 token, while the draft window is Retain both at the larger window size keeps keeps a more target history than the target needs. The two window lenses lenses differs by a factor of eight. We evaluating speculative decoding decoding we therefore consider KV capacity and the additional compute alongside a accept transfer as well as the overall benefit at different context lens and concurrency levels. We manage separate

**[12:27](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=747s)** when window lifetimes for the target and chapter. This diagram separates 4KB target SW and chapter SW. 4KB retains the complete prefix. The target keep 128 token window and the chapter keep 1024 token window. This This distinction extends through HBM host memory and G cache. And PD handoff also carries independent target and draft in in indices. After the route of draw window draw windows, we observed 48% less G cache write traffic and cache detail of 1.88

**[13:17](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=797s)** times the previous level. Okay, I will cover how we make KV smaller and easier to retain and reuse. I'll now hand over to Chen who will discuss how we use TPU memory and effectively to serve the requests. Over to you, Chen. [applause] >> Okay, thank you I think I need to be faster. So let's quickly go through some key points. For this figure, it's in in the original PD flow, request it will first allocate the GPU memory when the request starts. But the request master goes through the preview

**[14:09](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=849s)** queuing and computation and transfer until the all this goes through, it will start generation, but the GPU memory is occupied. Uh, so we have optimized that we use host memory to receive the KV cache. Uh, until the uh, until the the KV cache is ready, it starts to allocate the GPU KV slots. So we can make full use of the GPU memory. Uh, this is the effect that we can see that non-running requests have the the occupation uh, have reduced the 71 percent and uh

**[14:59](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=899s)** uh and in in in the since we can increase the batch size dramatically for the long bucket and ultra long bucket will the the output throughput also increase dramatically. I will introduce the bucketing later. So another part is very important is the scheduling. For for long context, it's the the the computing costs increase dramatically because the full attention because the full attention is grows very quickly when the context

**[15:49](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=949s)** is very long. So that brings that brings three problem. The the first is some light request. For example, the short request or some high heat request which which we can compute very quickly and some heavy request which is low hit rate or a very long contact. For example, 1 million 1 million contacts with 95% heat. We still need to compute 50 50,000 tokens. So if a light preview light

**[16:38](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=998s)** request is queuing after heavy request, the TTFT will increase. For the second problem, DP attention requires multiple ranks to synchronize. So slow rank will make others wait. And the third problem is for different requests, for different lengths, we need to we need different configuration. For the short for the long request, we need larger EP to distribute expert weight to to save to free more GPU memories for for the running requests to to keep more KV KV slots. And for the short requests, we

**[17:27](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=1047s)** need smaller EP because it don't need such a large batch size. It it it can benefit from lower communication cost. So our solution is to two-level bucketing. The first level is according to the contact length. The second the second bucketing is according to the hit rate all uncached the token length. With this two-level bucketing, we can isolate the light lightweight requests and heavy requests to different buckets. And the capacity for these sub-buckets can adjust dynamically.

**[18:17](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=1097s)** In for each sub-bucket, we also make the flops aware balancing. For example, in the left in the left diagram all the DP process same tokens, but DP zero with a long history, so the computing cost is very high. So DP zero will slow down the whole the the the whole process. In the right figure, we make the balancing policy according to the flops, so it will be much better. And this policy requires

**[19:06](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=1146s)** the higher speed of L three L three cache, which is G cache we have introduced because we must schedule our request according to the load and the flops on each node not according to the cache locality. Okay, we have discussed lots of inference efficiency, but in our experience, the model architecture can affects the inference dramatically. So we explored the high sparse two architecture, which is inspired by

**[19:53](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=1193s)** Microsoft Yuko. In this architecture, this is the this is the architecture figure. The preview only needs to forward the first 20 layers, and it can it can exit earlier. And the decode needs to run over all these layers. This can dramatically reduce the cost of perfume. We can compare that the left plot compares preview flops at 1 million token. Has to use approximately 18% less preview computation than hybrid SWA. The right

**[20:42](https://www.youtube.com/watch?v=yUaqfwXmaxQ&t=1242s)** plot compares KV capacity under the same condition. Hybrid SWA requires about four and a half times as much KV storage as The architecture shortens the preview path and reduces the state we need to return, creating more room for inference system optimization. That brings us back to today's theme. Efficient long context inference benefits from designing the model and the serving system together. So that's all the content. Thank you. [applause]
