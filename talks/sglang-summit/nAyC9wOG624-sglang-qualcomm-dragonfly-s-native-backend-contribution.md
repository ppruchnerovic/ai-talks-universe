---
id: nAyC9wOG624
title: "SGLang: Qualcomm Dragonfly's Native Backend Contribution | Parmeet Kohli, Ankit Arora"
slug: sglang-qualcomm-dragonfly-s-native-backend-contribution
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Parmeet Kohli"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-08T17:40:05Z
video_id: nAyC9wOG624
url: https://www.youtube.com/watch?v=nAyC9wOG624
youtube_url: https://www.youtube.com/watch?v=nAyC9wOG624
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# SGLang: Qualcomm Dragonfly's Native Backend Contribution | Parmeet Kohli, Ankit Arora

**Parmeet Kohli**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=nAyC9wOG624) · [Conference site](https://www.lmsys.org/)

## Description

Parmeet Kohli and Ankit Arora explain how Qualcomm brought its Dragonfly accelerator into SGLang. They connect the hardware’s memory design to energy per token, then walk through device memory, communication, execution paths and the kernels needed to serve a model on a new backend.

Chapters
00:00 Bringing Dragonfly into SGLang
00:40 From FLOPS to tokens per watt
02:00 Why memory bandwidth constrains inference
02:38 Qualcomm High Bandwidth Compute
05:00 Dragonfly’s software stack
06:10 Four integration points for a new accelerator
07:08 Execution paths through the backend
10:26 Lessons for hardware-specific kernels and KV caches

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,167 words · source: supa (en, exact timings)*

**[0:09](https://www.youtube.com/watch?v=nAyC9wOG624&t=9s)** Hey everyone. I'm Parmeet and I lead the product management for the Dragonfly accelerator portfolio in Qualcomm. And I have Ankit here with me who's our engineering lead for the LLM serving backend integration work that we are doing with the Redix R team. This is a talk about collaborations that we are having with the Redix R team to add the Dragonfly accelerator backend into the SD LAN. First, we are going to discuss about that why we built this hardware and then we'll we'll get into the software side of it. Every technology revolution eventually meets the limits of energy. The agentic AI right now is pushing us towards that side of it. And with the physical AI, we are actually [snorts] going to scale it further and going to go beyond that. Let's look at the workloads on how they

**[0:58](https://www.youtube.com/watch?v=nAyC9wOG624&t=58s)** have transitioned. We started off with the conversational chatbots where each user query used to be responded back with 500 tokens or so. And then came the reasoning models that actually increased the number of tokens because of the thinking mode and so on. And that led to the search in the inference. We moved from the flops based compute based paradigm to the inference where the other bottlenecks started to play their role as well. And with the agentic AI, each user query can go up to like 50 to 100 calls on average and about million tokens as a response to each query. And the bottleneck was not just the flops anymore, but it moved on to the power, the memory, and the interconnect walls.

**[1:45](https://www.youtube.com/watch?v=nAyC9wOG624&t=105s)** That changed the economics. The whole inference economics actually changed after that point. And that is the backdrop for the Dragonfly accelerator. The tokens per watt is the metric that is of interest to anyone who's serving the at scale. But what is the core problem? Why that happened? The transformer sizes were increasing almost 240 times every two years. But if you look at the memory in terms of the bandwidth and the capacity, that was increasing on an average of about 2x per year. That is what we call as the memory wall in the AI inference stage. The bottleneck is becoming the data movement. You need to keep the data as close as possible to the compute and arithmetic is not the main bottleneck anymore.

**[2:32](https://www.youtube.com/watch?v=nAyC9wOG624&t=152s)** In the memory bound inference, especially decode, adding more compute was not helping the industry to solve the problem. What is the Qualcomm's response to that? We came up with the high bandwidth compute where it is a near memory architecture and the model is mostly held and computed in place with a much wider pipe to transfer the data between the compute and the memory. By our estimates, it is about two to six times better than the memory bandwidth per watt when compared to the HPM based solutions and about 200 times better in terms of memory capacity per watt when we compare it to the SRAM based architectures and the solutions. The HPC builds on top of the four basic building blocks that really Qualcomm

**[3:21](https://www.youtube.com/watch?v=nAyC9wOG624&t=201s)** pioneers at, the 3D integration, the LPDDR, the system level design and the power efficiency. And this results into the lower energy per token, the higher effective memory bandwidth and most important for the customers, which is the system TCO that lowers down. But we are not only coming up with the HPC as a product, but we have a multi-generational roadmap where we are starting off with the AI 200 which is sampling this year and is built on top of the LPDDR 5X. But next year, we are going to bring in the HPC Gen 1 product which is AI 250 and by 28 we will have the AI 300 which is our HPC Gen 2 product. And when we compare it to the AI 200 with the AI 250 we are going to have 18x

**[4:11](https://www.youtube.com/watch?v=nAyC9wOG624&t=251s)** effective memory bandwidth gains and by AI 300 it is going to be 54x. when we compare it to the competing products which are based on HPM we are about 5x to 7x better in terms of the bandwidth per watt. And if you compare it to the decode performance per watt and the TCO comparison we are approximately 4 to 8x better. And with each generation we are going to make it better for the users in terms of the KPIs that matter to them. But alone with the hardware you cannot even serve a single token. Users and developers need the software to make use of the all the goods of the hardware. And this is the software stack that we have for the Dragonfly. Starting from the bottom up we provide the firmware, the basic building blocks

**[4:58](https://www.youtube.com/watch?v=nAyC9wOG624&t=298s)** of the Kubernetes and the collective communication libraries and the graph compilers. And on the top layer you will get all the open frameworks like SD Lang, Max and LLMD that will make use of all the Qualcomm platform software that we provide. Our goal is simple and we go on the principle that we provide the platform so that the users and developers can use the frameworks that where they are developing and what they are used to so that we don't have to make them do any changes when they have to move to the Dragonfly accelerators. With this I will hand it over to Ankit to go over how we are doing our partnership with SD Lang and Redix team here. >> Thanks Parmit for emphasis how important how importance is the serving software to achieve that 4 to 8x decode performance gain.

**[5:47](https://www.youtube.com/watch?v=nAyC9wOG624&t=347s)** Now today we are announcing that SG Lang platform supports Dragonfly accelerators from Qualcomm. We have an SG Lang plugin implementation which provide customer the same experience and developer the same flexibility as any other hardware backend offers in SGLAN infrastructure. So, to get a new hardware backend supported in SGLAN, it requires work in four key areas. First, registering a devices so that the SGLAN can identify dragonfly devices, do memory management of those devices. Second, connecting this communication primitives. Third, optimizing model runner and model loader

**[6:35](https://www.youtube.com/watch?v=nAyC9wOG624&t=395s)** so that the models can be executed in a different runtime. We'll go to what are the different runtimes we support. And fourth, the last, the optimizing kernels for SGLAN to merge with the overall infrastructure. The first two core areas is very mechanical, is very straightforward. The third and the fourth area where is the every interesting work is. So, we added lot of secret recipe on third and fourth to add our changes differentiated in a different way. So, today as we have a composite SGLAN plugin which support two execution path beneath. The top layer remains the same, the SGLAN core libraries which comes with the OpenAI compatible server, scheduler,

**[7:24](https://www.youtube.com/watch?v=nAyC9wOG624&t=444s)** and all all the good part of SGLAN. In the need, it is executed in the two different runtime. The first runtime is the PyTorch eager mode runtime, which is the conventional runtime as used by other backends. So, basically it's a PyTorch graph which is executed either off by op or the subset of graph or the set of subset of graphs are executed back to back. To make that happen, what we do is that we leverage all the good part of SGLAN in terms of models, in terms of transformation passes, and in terms of in terms of its compilation passes to probably transform the graph and then execute on the torch version our torch version,

**[8:14](https://www.youtube.com/watch?v=nAyC9wOG624&t=494s)** Qualcomm torch version on the devices. It's very straightforward and implementation is very standard and conventional used by all other backends. So this path provide us early day one support. It provides a decently good performance. We have a separate path which uses add of time of compilation, which is more like running big whole graph at one particular go like one big mega kernel. So what we do what this part does is that we take a graph we basically use Qualcomm Q addition libraries to do a graph transformation, to do a graph substitution and to add a metadata related to tiling, topology and other schedule information. All those

**[9:01](https://www.youtube.com/watch?v=nAyC9wOG624&t=541s)** information are probable and then it's fed it to the Qualcomm graph compiler which sees the whole graph at one go and compiles a single binary. And because it compiles the single binary, it actually take into account how to overlap the communication behind the computation on various hardware resources which gives us performance edge over the system. So there is no primitive calls going back to back to the platform. Everything merged as a single graph and executed on the device. Apart from that, this plugin supports PD disaggregation by a standard Mooncake infrastructure. So today we have a plugin backend which is currently based on version 0.522 not very far from the latest SGLAN. They

**[9:51](https://www.youtube.com/watch?v=nAyC9wOG624&t=591s)** released a 5.3 23 last week. So it's fairly new. We have vision language models, large language models working with both AOT and eager execution path. So these two execution paths are separate. You can use one at a time or you can use the same model on two different execution path. So we haven't started with the diffusion model yet, but in future we'll definitely start with the diffusion model. Apart from that, we have the standard disaggregation supported with LLMD, Mooncake and all the infrastructure provided by SGLang. So lessons learned for bringing a new hardware to SGLang. So we started with the in-tree implementation. As you may, it's very fast. It was definitely faster to implement. We come up with the

**[10:39](https://www.youtube.com/watch?v=nAyC9wOG624&t=639s)** solution faster, but then we realize it's a nightmare because of the high velocity of patches coming in the SGLang every single day to rebase. So we were spending a lot of time in aligning our fork with the open source fork and then we realized moving to plug-in infrastructure will reduce our time. It definitely reduced our time to probably few hours. It gave us more flexibility to adapt new changes much faster. Now it takes like few hours to rebase to a new repo or take the new changes from the public SGLang. Apart from that, we realize there are a lot of architecture differences between plug-in one and a plug-in two architecture of SGLang and combining the benefits of both plug-in one and plug-in two held on

**[11:28](https://www.youtube.com/watch?v=nAyC9wOG624&t=688s)** resolving us resolving a lot of issues related to the KV formats. So we have a some of our KV formats are in microscale formats where the tensor shape itself have both the value of the KV plus the scale of the KV while in the KV allocator provided by SGLang treat them separately. So in those cases we needed ways to probably expand the KV allocator of SGLang and we realize that using the hooks, allocation hooks and changing some of the big key KV instructor becomes very easier with all the plug-in two and the hooks provided by SGLang. Second, because we have a different execution path, we have both AOT and

**[12:16](https://www.youtube.com/watch?v=nAyC9wOG624&t=736s)** eager. We realize using pluggable model runner for different execution path makes things much faster and using a lot of KV infrastructure of SGLAN, we realize that okay, SGLAN because all these KV management and allocation and handling is done in the scheduler path, supporting a backend is much easier in SGLAN versus other serving APIs. So we use those infrastructure and we are able to do things much faster. So at the short, we realize that KV SGLAN is much more pluggable than other equivalent serving architectures and combining both plugin one and plugin two architecture helps us in a long run. Yeah. Moving forward, I think moving forward

**[13:04](https://www.youtube.com/watch?v=nAyC9wOG624&t=784s)** we'll add more kernels. We'll increase the coverage in terms of eager mode. We we are adding more compilation passes so that we can have bigger subgraphs. Apart from that, we want to we will be investing more on expecting disaggregation. We'll add an encode as one of the disaggregation endpoints so that we can do encode, prefill, and decode disaggregation. This is very important for large vision languages where encode can be a bottleneck for higher image sizes. And moving forward, we'll maintain the synergy and will actively work in making this infrastructure highly performant both in terms of performance and the accuracy. So I'd like to thanks both Redis Arc and the Qualcomm team to make this plugin possible. Thank you, folks.

**[13:52](https://www.youtube.com/watch?v=nAyC9wOG624&t=832s)** We'll be here. We have full engineering team here. If you guys have any question, like to answer. Thank you. >> And if there are any questions about Dragonfly accelerators, SGLAN implementation, please feel free to contact us and we are here. The team is here. We would love to answer all the questions about that too. Thank you every much for listening to that. Thank you.
