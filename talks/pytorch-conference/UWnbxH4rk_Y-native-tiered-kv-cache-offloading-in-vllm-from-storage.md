---
id: UWnbxH4rk_Y
title: "Native Tiered KV Cache Offloading in vLLM: From Storage Offloading to Disaggregated... - Or Ozeri"
slug: native-tiered-kv-cache-offloading-in-vllm-from-storage
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Or Ozeri"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-11-12T15:40:18Z
video_id: UWnbxH4rk_Y
url: https://www.youtube.com/watch?v=UWnbxH4rk_Y
youtube_url: https://www.youtube.com/watch?v=UWnbxH4rk_Y
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Native Tiered KV Cache Offloading in vLLM: From Storage Offloading to Disaggregated... - Or Ozeri

**Or Ozeri**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=UWnbxH4rk_Y) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Native Tiered KV Cache Offloading in vLLM: From Storage Offloading to Disaggregated Serving - Or Ozeri

As LLM applications shift toward long-lived agentic sessions, KV cache management becomes a critical scaling challenge. Sessions may remain idle for hours or days before a follow-up task arrives, yet their KV cache must be preserved. Offloading to cheaper storage tiers is essential to support more concurrent sessions cost-effectively. Beyond offloading, moving KV cache between instances enables load balancing and disaggregated prefill/decode.

We present vLLM's native tiered KV cache offloading framework, newly integrated upstream with no external dependencies. The key insight is routing all transfers through CPU memory as a universal transport hub, which yields multiple benefits: (1) minimal GPU overhead—each GPU performs only a simple copy to host memory; (2) consolidated I/O from a single CPU buffer rather than scattered across HBM devices; (3) hardware-agnostic design requiring no specialized transfer APIs; and (4) independence from KV cache memory layout, which varies across hardware, attention backends, parallelism schemes, and model architectures.

Join this talk to learn how to deploy, configure, and extend the framework for your own infrastructure.

## Transcript

*2,935 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=0s)** Hello, my name is Or. I work at IBM. Um I'm working on KB cache offloading in vLLM. And today I will present the new tearing framework that we recently introduced in vLLM. So, let's start with some motivation. Um agentic workloads. So, in agentic workloads, you have sessions. Uh each session can last a very long time. It can be days and even weeks. Um so, each session has its own KB cache. Uh but its KB cache is only needed for short periods of time where the session actually generates new tokens. So overall it's

**[0:50](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=50s)** uh only seconds that we actually need the KB cache for a session, but the session lives for a very long time. Um so, GPU memory is expensive. We cannot keep uh many many sessions uh for a long time on the GPU memory. Um and most of the time these sessions are idle. They are either waiting for some tool uh to complete uh or waiting on a human interaction. Um so, one thing you can do, you can just discard the KB cache uh whenever you run out of space. Uh but then uh you have to recompute it and uh pay the penalty uh in terms of GPU computation. The better uh alternative for handling

**[1:40](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=100s)** this is uh whenever the session becomes idle, you offload it to some cheaper storage like uh DRAM or even uh local disk. And then you can resume uh from the storage, reload it back to GPU whenever the session uh becomes active again. So, this is one type of what we call KV cache movement. Offloading is one type. Uh And we can think of KV cache movement as two axis movement. One is a vertical movement where we move KV cache from GPU CPU and storage. Uh but we also have a different kind

**[2:31](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=151s)** of movement between VLLM instances and possibly between VLLM between nodes. Um so, one classic example for doing this kind of movement is prefill decode disaggregation. Uh another use case for moving KV cache between instances is load balancing. So, if we have even if we use smart routing, we can still have a case where uh some instances overloaded and we want to move sessions from one instance to the other and move their KV cache alongside. Uh so, this is another use case where we want to move KV data. Now, in VLLM, we have APIs for doing KV

**[3:20](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=200s)** cache movement. And we actually have unified APIs that allows you to do both offloading and sharing between VLLM instances. So, this is the main architecture, the main design principle in the tearing frameworks. Uh it basically shows that everything flows through CPU DRAM. Um GPUs only offload to CPU. Uh and secondary tiers only access KV data using CPU as a hub. Um now in our German terminology we call the CPU the primary tier and

**[4:10](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=250s)** the lower tiers are called secondary tiers. So, what do we gain from this architecture? Um so, we have two hops. One is copying from GPU to CPU and the second hop is further copying from the CPU to the secondary tiers. So, on the first hop we actually gain from the GPU perspective we do the GPU to CPU copy is very efficient. It completes very quickly and this means minimal overhead added to the GPU for offloading. Now on the secondary tiers from the secondary tiers perspective

**[4:58](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=298s)** we have quite a few advantages. So, if you recall um we have possibly multiple GPUs. So, if we for example we use tensor parallelism we can have eight GPUs on the same VLM instance. So, if we offload directly from GPU we have fragments eight fragments one per each GPU. Um whereas if we offload from CPU we can consolidate all blocks into larger larger blocks and this means the storage the the the disk or the network sees bigger IOs and fewer of those IOs and this is basically gives

**[5:45](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=345s)** better better throughput. It's better better from the storage and network perspective. A second advantage is secondary tiers with this architecture can now be accelerator agnostic. It means they don't care whatever hardware hardware you use, whether it's be GPU, TPU, Intel, or whatever accelerator you use. Secondary tiers only have to communicate with the standard CPU DRAM, which is very easy and very common. Um third, we have the thing of canonical layout. So, uh when you use vLLM uh on the GPU KV cache, you can have all

**[6:35](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=395s)** sort of layouts, which depends on your configuration. So, for example, per tensor parallelism uh can affect the the KV cache layout. Um but if we use CPU as the hub, we can always canonize the KV cache into a single unified layout. And this means that now it's very easy to share KV cache data between vLLM instances, since all of them see the exact same KV cache layout on the CPU. Another advantage of using this kind of architecture is we actually reduced contention on the GPU memory usage. So, when we offload from GPU to CPU,

**[7:28](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=448s)** once the first hop is completed, we can immediately free up the relevant GPU blocks. And the second hop continues in parallel towards file system and the other secondary tiers, while the GPU memory is already free. Same when we reload back to the GPU, we don't allocate the GPU memory for this reload only after we completed the first hop of promoting the KV cache from secondary tiers to the CPU tier. Now, uh what are your options for uh integrating uh with vLLM uh for implementing KV cache movement?

**[8:17](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=497s)** So, the first API that vLLM exposes uh in it is actually the first API that was uh implemented in vLLM is called the connector API. Uh so, this is a very low-level API. Uh it's the most low-level of of all APIs. Uh it basically gives you very raw access uh into managing uh vLLM uh structures. Uh in particular, it allows you access to the GPU KV cache tensors uh used by vLLM. Uh and you can write your own connector, and basically then you are responsible uh to import and export KV cache data. Uh but, in order to do so, you have to

**[9:09](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=549s)** uh understand the LLM model that you're working with. Uh you have to understand the model architecture in order to correctly import and export KV cache data. So, for example, you have to account for uh differently for sliding window attention, full attention, uh or Mamba layers. So, to simplify things, we introduced uh uh a connector which sits on top of the flow uh the the connector API. Uh this is the offloading connector. And uh the main benefit of using the offloading connector is that it hides away all of the uh model-related complexities, and it gives you a much simpler API

**[10:00](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=600s)** uh uh basically more like a key-value uh opaque API uh for storing and loading KV cache data. Uh still in this API, uh you access uh GPU blocks from the uh GPU tier that VLLM manages. Uh now last we introduced the tiering framework, and this framework exposes a third API that you can similarly to the offloading API, uh it allows you to store and load KV cache data uh as secondary tiers. And this means you no longer access the GPU KV cache, but instead you access the CPU uh tier.

**[10:48](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=648s)** Uh so, when using the tiering API, uh you still get the benefit uh of being model agnostic, but you also gain uh from being accelerator agnostic. So, you no longer have to be uh to copy uh data from the GPU, but you copy uh to and from the CPU tier. So, you can write your own secondary tier, but you can also use one of the common secondary tiers that are already uh exist in tree in VLLM. So, one such uh secondary tier is the file system secondary tier. It basically uh saves KV data as files in in a file

**[11:37](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=697s)** system. Uh it can either be a local, it can be a shared file system. It uses the file system itself as an index, uh which means you can use this to share KV cache data uh between VLLM instances. Um and it also means this uh this KV cache survives uh restarts. It's persisted, all of the information is persisted uh in the file system. Um another secondary tier is an object storage secondary tier. So, it's very similar in concept to the file system tier, but instead of writing files to a file system, it writes objects using an S3 API.

**[12:25](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=745s)** Next, we have the peer-to-peer tier. Uh this tier actually allows you to store to to send and receive KV data from other vLLM instances uh using RDMA. Um this tier is different because it is not standalone. Uh simply by enabling this tier won't yield any results. Uh this tier depends on some external orchestration like the Nichel connector, which expects information on where do you want to send and or receive your KV data. This tier works in the same way. Uh it expects you to specify in the request that it serves uh which peers do

**[13:16](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=796s)** you want to send and or receive your KV data. So, one such orchestration exists in LLMD. Um you can read more about it in this blog post by by LLMD. Uh so, this tier can use for peer-to-peer. It can also be used for prefill decode disaggregation. Um so, like the Nichel connector, it basically allows for the same functionality but uh its implementation works using CPU-based RDMA, unlike the Nichel connector with which uses GPU-to-GPU um RDMA. Uh so, this gives you the advantages of consolidated IO, meaning you if you're

**[14:05](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=845s)** using uh multiple GPUs per vLLM instances, you will see uh bigger IOs and less uh less number of IOs. Another advantage of this peer-to-peer tier is it allows you to stream KV data while the prefill node is still computing. Uh the already computed KV chunks can be streamed uh while the prefill is still ongoing. And last, we have uh a tier which we introduced in the last weeks. Uh KVC uh by Dynamo. Uh basically, Dynamo integrated their new KV cache management uh component uh into vLLM using uh the tiering framework.

**[14:58](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=898s)** So, uh this is a uh a taste of of uh performance evaluation. Uh here we tested with a small benchmark doing uh multi-turn conversation. Um and we basically increase the number of conversations up to the point that uh this conversation cannot be stored entirely uh in the GPU memory. So, once we hit 64 conversations, we see that using only GPU memory, uh performance drops uh because uh you no longer reuse the KV data, but you uh turn to recompute it. Uh now, if you have also the CPU tier, this is the >> orange line. >> You can sustain the high throughput

**[15:47](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=947s)** uh up to 128 conversations. Uh but then you also performance drops uh since CPU also fills up. Uh but if you also have the third tier, the secondary tier using file system local disk, uh in that case, we see that uh performance still drops uh but not to the point of recompute, so we still gain. Uh even though loading from uh local disk is slower than loading uh from CPU, still uh it's faster than doing recompute. So, how do we turn on and use this steering framework? Uh so, you can see here that we have three levels of uh enabling it. The

**[16:37](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=997s)** first one is to use the offloading connector. Uh the second level is enabling the steering framework under the offloading connector. And the third is specifying what are the actually secondary tiers that you want to use. So, in this example, we specify only a single secondary tier. Um but you can specify any any other entry tier, and also uh you can specify out of tree. So, you can write your own secondary tiers. Uh and without forking vLLM, uh we you can uh specify the module path, and vLLM will load your module and run it. So, once you use the steering framework,

**[17:26](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1046s)** you can see all sort of metrics uh are available. Uh these metrics uh like hit rate, latency, bytes, and CPU usage uh basically give you great visibility on uh what's going on, uh what are the contributions that each secondary tier uh gives to your workload, and what are the latencies and effect on CPU use usage that each tier uh causes. Um so, you can uh write your own secondary tier. Here we give uh an example of how to do so. So, basically, you need to implement this uh APIs with lookup, store, and load.

**[18:14](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1094s)** Uh and the implementations themselves are quite simple. You just get uh a of keys and a set of matching CPU block IDs and you have to transfer the KV data from your tier to the CPU blocks given by these IDs. So, to sum up, we've introduced a new tearing framework for KV cache movement in vLLM where the CPU memory is the hub. Uh we've seen the benefits of how easy it is to integrate with this framework using a secondary tier, which is both model and accelerator agnostic. Uh and this framework is already being

**[19:03](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1143s)** used uh by both LLMD and Dynamo. Um thank you. [applause] Any questions? >> Following here, so really stupid question. How do you determine when to offload some GPU to CPU uh to the lower tiers but how do you get the data back? >> What What are the triggers behind that? >> Okay. Um so I'll repeat the question. Uh how do we decide when to offload uh from a GPU to CPU and and further to secondary tiers? Right?

**[19:50](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1190s)** >> And then how do you get it back? >> Yeah, okay. So, uh I'll start with with the easy answer. On the turn back, we simply uh check up the tiers one by one starting from obviously vLLM checks the GPU tier first and then it queries the offloading connector. The offloading connectors checks the CPU tier and if it doesn't have it in the CPU, it just queries the secondary tiers one by one in order. Uh and this is done per block. Uh on the offload path, uh, currently, uh, we offload immediately uh, all KV data from GPU to CPU. Uh, and also from CPU to all other secondary tiers, so we fan out to all.

**[20:39](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1239s)** Uh, we do plan on adding other triggers like eviction-based triggers. Uh, but that's currently not supported. Yeah. Uh, >> I think you got the question, right? So, with agentic workloads, CPUs are also getting hammered. So, are we just pushing the problem down the line, or how do you think about it? >> Right. So, it's a good question. Uh, so, when we offload everything to CPU, uh, so we

**[21:27](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1287s)** free up the GPU, uh, we sort of shift the problem to the CPU. Um, so, one thing we expect the CPU, uh, to be, uh, larger, uh, than the GPU tier. This so, this is one gain. Um, second, uh, the CPU is like less critical than the GPU memory. Uh, the GPU memory, you must have it for for decodes. Uh, so uh the CPU if you have CPU contention uh, uh, it has a less, uh, so, it it means you will get more evictions, but, uh, it's less, uh, catastrophic than contention on the GPU memory, which can leads to things like preemption, which, uh, can happen in VLLM.

**[22:15](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1335s)** Um, so, we do want to add more triggers, uh, to do in smarter uh, management of the CPU memory. Um, uh, but currently, uh, uh yeah, this is the best that we have. >> Yeah, currently for this uh we use uh LM cache uh with vLLM. So, uh if you move to the native solution, is there any benchmark or something? Is this the will it give better performance? Uh is there any benchmark uh based on that? >> So, the motivation for this work uh was not to um

**[23:02](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1382s)** getting better performance with respect to some other solutions. Uh it's more about creating native APIs in vLLM. Um W-I don't have any specific comparison. Uh I think people should just test and um see. >> You're storing the KV cache data on S3 and on file systems. Are there any security concerns around that? For that matter. >> So, currently um we are not doing any type of encryption. Um I guess if there's a use case for that,

**[23:51](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1431s)** uh we can think of where to address it uh whether it's be uh in some custom secondary tier or um maybe on on the storage side or the um you know, the server side. Uh but this is something that we haven't tackled. Yeah. Oh. You mean to evict from CPU? So on when CPU is full, we currently by default evict using LRU.

**[24:41](https://www.youtube.com/watch?v=UWnbxH4rk_Y&t=1481s)** Uh we have also other policies like ARC. Uh and we also support out of three policies, so you can implement your own cache eviction policy. Uh so, currently it's on demand. For the peer-to-peer tier, you can use it for prefetching from um remote VLLM instance. Okay. Thank you.
