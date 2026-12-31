---
id: soWTgD1PdGE
title: "Bringing Up and Optimizing SGLang on NVIDIA Vera Rubin | Lee Nau | SGLang Summit 2026"
slug: bringing-up-and-optimizing-sglang-on-nvidia-vera-rubin-lee
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Lee Nau"]
channel: "LMSYS Org Official"
duration_min: 21
published_at: 2026-12-08T00:22:02Z
video_id: soWTgD1PdGE
url: https://www.youtube.com/watch?v=soWTgD1PdGE
youtube_url: https://www.youtube.com/watch?v=soWTgD1PdGE
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Bringing Up and Optimizing SGLang on NVIDIA Vera Rubin | Lee Nau | SGLang Summit 2026

**Lee Nau**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=soWTgD1PdGE) · [Conference site](https://www.lmsys.org/)

## Description

Lee Nau walks through bringing SGLang up on NVIDIA Vera Rubin, from kernel compatibility to the serving stack. He compares Rubin and GB300 on Qwen, Kimi and DeepSeek workloads and explains how decode megakernels, disaggregation and backend tuning affect throughput and interactivity.

Chapters
00:00 Bringing up SGLang on Vera Rubin
01:54 Kernel compatibility and the bring-up timeline
03:56 FlashInfer and the SGLang backend
06:33 Qwen throughput and interactivity
08:27 Optimizations behind the Qwen results
11:10 Kimi K3.1 on Rubin and GB300
12:36 Decode megakernels and disaggregated serving
15:33 DeepSeek’s shared serving foundation
18:16 Rubin-specific compute and attention tuning

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,335 words · source: supa (en, exact timings)*

**[0:10](https://www.youtube.com/watch?v=soWTgD1PdGE&t=10s)** So, finally don't be here. I'll be here tomorrow. So, basically I'm I'm representing the work of many engineers across the company, several teams. You know, so this is not all my work and accidentally leave someone out. Interested you can check the PRs and such and in fact some of the work here is not reflected in PRs. It's kind of behind the scenes but I guess just be aware that many many engineers are are contributing to this effort and I'm just kind of presenting. And note that this is in close

**[1:00](https://www.youtube.com/watch?v=soWTgD1PdGE&t=60s)** collaboration with STVM community. You know, without them we can get our PRs done, we can get them merged, you know, all that. So, kind of overall structure start with ribbon enablement and CUDA containers and and their integration [clears throat] with STVM. After that we'll walk through a few models. Uh, DSM 4.1 Flash across Blackwell and but mostly focusing on on Uh, including our work on which is a hot issue right now. So, this is you know profiling work and quantitation, accuracy, bug fixing, performance validation, upstream review,

**[1:48](https://www.youtube.com/watch?v=soWTgD1PdGE&t=108s)** many many steps to get this done. So, start with kind of the foundation layer, with the enablement. Um, obviously is a very new platform, not not quite out yet. Um, so we we quickly moved to coordinate work on, you know, kernels, containers, and itself. Um, this is the project timeline of of various contributions starting in August. Um, and on the left here we we have a few representative fixes. So, uh, the timeline is basically, you know, starting on August 5th, we merged the first kernel related change, uh, preparing the and Flash builds for.

**[2:36](https://www.youtube.com/watch?v=soWTgD1PdGE&t=156s)** Um, by August 26th, we had added, released the container, and then we could build. So, this is kind of the first container, um, that we had. Um, over the next few days, we integrated Flash 0.6.18, uh, including its CUDA 13.4 JIT cache and adopting QTSL uh support for it. On September 28th uh we moved the container uh to the CUDA 13.4.1 general available general availability base image and refreshed the kernel dependencies. Um, so that's yeah the initial you know not everything is represented

**[3:26](https://www.youtube.com/watch?v=soWTgD1PdGE&t=206s)** but we contributed fixes for gem, all reviews, build reliability, model compatibility just as an example. Uh, account I think total was about 24 integrated PRs for enablement. Um, so yeah again this kind of established the uh platform and and base layer to uh begin model performance. So now we'll touch on uh Flash I see some of the Flash info here. It's great. Um, so there's a longer talk tomorrow at 5:10 p.m. for high cache burn. Uh, that that people are interested in uh more details on flash info. Uh, it's an integral part of of our

**[4:14](https://www.youtube.com/watch?v=soWTgD1PdGE&t=254s)** canola effort in video. Um, so yeah, it shows example of uh Rubin kernels in flash info and the integration work in S2 liner in particular. Um, so on the left we have the flash info changes. Um, so we needed to target Rubin aka SM107. SM107 is the uh streaming multiprocessor uh version number uh spec uh across gem, MOE, attention paths including compilation and architectural fallbacks. Um, we then enabled paths that use Rubin state kernels. Uh, one example of this is the flash info PR number 6136 uh which connected the MXPA Dex gem

**[5:05](https://www.youtube.com/watch?v=soWTgD1PdGE&t=305s)** to the native Rubin Uh, so S2 liner then used this to to solve text packing. And on the right uh another example is KMK3's MOE backends. Uh, here S2 liner needed to select appropriate backend parents and inputs properly. Uh, so S2 liner PR number 3554 enabled automatic selection of flash info MXMP4 MOE backend for parent MXMP4 KMK3 number. Um, so this what it uh kind of a bug, a fallback bug that could expand the weights to be of 16 and resulted not in a memory bug. Um,

**[5:54](https://www.youtube.com/watch?v=soWTgD1PdGE&t=354s)** related fixes were uh corrected activation quantization and scaling uh while preserving the MP32 fallback. Um, so and touching on the previous slide, these are container adoption run. Relevant flashing versions of the through 13.4 advantages. So, the kernel capabilities and integration fixes were available together. So, we see here is the joint joint effort and collaboration between Flash Inferno and SGI Network. So, now we get into our first several models that kind of highlight the Ruben performance. So, this is 3.8 Flash Next

**[6:42](https://www.youtube.com/watch?v=soWTgD1PdGE&t=402s)** on Ruben and GP 300. Those were in the keynote earlier. I think this is highlighted visual. Same curve. This is live. I think in the previous talk in this room was on Agent X. So, this is this should be the same live curve from Agent X that I don't know if they showed that, but this is live. So, we show here the baseline is the GP 300, right? We want to show Ruben's performance relatively. Not that GP 300 is bad. Its performance is already good. We want to show how much better Ruben is. So, we see the tradeoff between server throughput and per user generate per user generation speed. Higher on the chart means more tokens

**[7:29](https://www.youtube.com/watch?v=soWTgD1PdGE&t=449s)** per second per megawatt. Texas is in small, but we are scaling and normalizing per per watt per megawatt here on the on the y-axis. The x-axis is user interactivity tokens per second. User measurement P90 interactivity. So, if we look at the high throughput region here, we're looking at about a 2.7 X performance multiplier, 107 tokens per second per user. We have all the curve. The advantages even bigger. It's the scale is different, but actually a better multiplier of 3.4x, uh 265 tokens per second user. Um both interactivities are held fixed. Um

**[8:18](https://www.youtube.com/watch?v=soWTgD1PdGE&t=498s)** so on the far right, we compare the uh each platform's uh you know lowest latency point. Um it's about 1.8x the interactivity. Um so this is a a real performance win for us and yeah. It's uh public. So some details on on how we achieved this. Um this doesn't cover everything. Uh it was kind of this mega kernel effort. So a lot of this was agent driven, agent created. So there's a lot of um a lot of details and a lot of code generated here, but trying to kind of cover some of the highlights. Um so we use different server

**[9:05](https://www.youtube.com/watch?v=soWTgD1PdGE&t=545s)** configurations for different throughput and latency points. Uh NTP, multi-token prediction is enabled throughout. So the high throughput we use TP1 with uh a Uh a Ribbon GDM, micro cache, kernel adapted from Flash Attention, reduces uh state memory traffic during verification, optimized sparse attention kernels, pinned MOE tactics, and high cache host offload support lists. Um finally the Rust tree for again mentioning the uh I think one of the key notes uh and batch eviction enabled cache blocking. So in the middle we see

**[9:52](https://www.youtube.com/watch?v=soWTgD1PdGE&t=592s)** uh we keep TP1, but we increase the cache to PF16. Um we have a fused uh GDM, sparse attention, and NTP uh pile short in the decode steps. Uh with CUDA graphs uh post verification work. You tune high cache scheduling and admission limits for each model. For lowest latency, we use TP 4 and concurrency one with BF 16 maybe entirely on the GPUs and no high cache Specialized movie router and GDN kernels all reduced the fuse with hyperconnection normalization and graphs reduce per request latency. Uh finally we use two Uh so the workers share the same nodes

**[10:41](https://www.youtube.com/watch?v=soWTgD1PdGE&t=641s)** with separate GPUs. Uh those are interested, you know this is kind of but um you know it's agent generated kind of a lot of optimizations for the point. Uh the the campaign here is public if if anyone wants to look at all the details in the branch it's it's available. So now we're looking at another model uh So this is now um this is not yet on um it's maybe soon probably. Um we're sharing some kind of internal performance numbers here. Uh not quite published yet. Um

**[11:29](https://www.youtube.com/watch?v=soWTgD1PdGE&t=689s)** So yeah K K 3.1 Pro running SG on J 300. Uh so you can see there's a lot of a lot of config uh text on the points here. Um each each one's a different config essentially. Um So yeah we've got several certain configurations and you know at each level of concurrency. Uh So I want to highlight the rightmost point here uh one concurrency one one request. Um Ribbon delivers about 768 tokens per second user compared to 224 on on 1.8 and note that these are both mega kernels. So, you know, GB 300 is not a

**[12:17](https://www.youtube.com/watch?v=soWTgD1PdGE&t=737s)** no slouch on the GB 300 kernel, right? This is a performing kernel as well. Um, but note that it is a again a computation driven mega kernel uh kernel operator. So, again getting into the details a little bit, um you know, slideshow performance curve. Here we bring together a decoder mega kernel and serving choices that move the you know, improve the curve. Um So, starting on the left at the low concurrency the gaps between kernel launches and all reduce round trips and set the time for each book step limited.

**[13:05](https://www.youtube.com/watch?v=soWTgD1PdGE&t=785s)** Um Uh so the Nvidia decoder mega kernel uses roughly 10 somewhere between 10 and 25 compute per layer depending on layer. Um And programmatic dependent launch which is critical to our mega kernel effort for those who are familiar uh allows each kernel setup and wave loading to overlap the previous kernels uh result. Uh all reduce is also used to All reduce is also fused into the producing kernel using Nvidia multi-adjust. Um So, this mega kernel is used for concurrencies 1 through 48. Um comparison shows roughly a 2.2x performance multiplier versus the the base Nvidia uh kernels non-Nvidia kernels.

**[13:55](https://www.youtube.com/watch?v=soWTgD1PdGE&t=835s)** Well, you know So, moving to the right we see a um serving configurations uh between the worker pools and parallelism for different workloads. Uh three final decode are disaggregated with die models and die level uh routing uh while the NVX kernels are spread across 16 GPUs using YTP 16 >> Eight store 24 93 layers Decode configuration combines TB2 with TPA and TCP8 alongside PV16 Multitude of configurations here.

**[14:46](https://www.youtube.com/watch?v=soWTgD1PdGE&t=886s)** So for the H&X workload, use KBE aware session mutual routing and high cache Co host KBE support cache integrated about 95% so very high cache integrated. Finally we have other specialized kernels including Prims TS it's kind of a new experimental API for for Q2 cell Those who are interested As far as and GTSL And this reflects those kernels plus mega kernels configured today. So the

**[15:36](https://www.youtube.com/watch?v=soWTgD1PdGE&t=936s)** third model here Now we're looking at DCP 4.1 flash And this one actually highlights GB300 and our engineering effort there. So this you know, on GB300 and 72 and Dynamo, and you know, engineers reported more than a 5 and 1/2 X throughput improvement between October 8th and 30th, you know, a month or two ago, you know roughly that's roughly 3 weeks of implementation effort, so less the first of work, removes the CPU and uh unnecessary GPU launches.

**[16:24](https://www.youtube.com/watch?v=soWTgD1PdGE&t=984s)** For example, S U A 4 57 62 stages data parallel row counts asynchronously so the CPU can keep pairing work. Related fixes include gaps in sliding window attention sparse refill and D sparse. Second, we have encoder decoder replay restored as sliding window state needed for prefix cache reuse. And S U A PR number 4 3 1 6 6 holds encoder replay with a normal extended batch. So this avoids the full model forward pass for each cache row. Other changes included support replay with CUDA data parallel attention breakable refill graphs

**[17:12](https://www.youtube.com/watch?v=soWTgD1PdGE&t=1032s)** and disaggregated server. So third, kernel integrations bring mega attention from Flash MLA, mega MHC, and mega gate from Deep Jam and B F 16 indexer top K from Deep Slant. Mega gate combines gate projection, activation, and top K routing into one kernel reducing the launch overhead. Finally, E P L E balances expert work across GPUs. Fix fixes keep scaled with expert weights to preserve independent travel on placement and reduce expert porting overhead. Communication 4 K V cache sizing accounts for transport memory overhead machines for correctness with multi node

**[18:04](https://www.youtube.com/watch?v=soWTgD1PdGE&t=1084s)** balances So that was kind of Black Box data shared improvements. So now we see specific from Ruben Um, building on the the shared improvements and selections, how we adapted the improving to ring. Attention Sorry. Ruben across computation, attention, memory placement, and kernel launch configuration. Uh, work spans, faster math, more efficient data movement and integration that makes those capabilities usable on So, I'll focus on three representative uh changes here that reflect There's more PRs than this, but the first is deep gem, PR number 126.

**[18:54](https://www.youtube.com/watch?v=soWTgD1PdGE&t=1134s)** Two is the mega That PR for expert weights stay packed in shared memory and Ruben's K 64 matrix multiply structures reduce memory structures. Token dispatch uses SIMT loads to reduce the And together these changes um result in 18 16% improvement. Okay. Uh second Uh, this 2498 shows why container integration matters. This is where we where the fallback to the old non-Rust tree core of the Python uh tree. Uh, so basically make sure we use the Rust tree core more efficient. Uh, and finally the MX P4 So, okay. Here's the graph.

**[19:42](https://www.youtube.com/watch?v=soWTgD1PdGE&t=1182s)** Uh, we see This is not yet I believe not yet published either, but we probably will publish soon Uh, what we see a nice 0.2 X multiply So, future work. Um, looking ahead, we kind of have three pillars. One is Ruben optimizations. Um, [clears throat] Uh, mega kernel integration. This is a very to work on or continue to work on. And finally, publishing to Uh, you know, fully publishing so the and the results. Um, but we continue to work closely with the community and look forward to continuing to do so. [applause]

**[20:34](https://www.youtube.com/watch?v=soWTgD1PdGE&t=1234s)** >> Thank you. Thank you very much.
