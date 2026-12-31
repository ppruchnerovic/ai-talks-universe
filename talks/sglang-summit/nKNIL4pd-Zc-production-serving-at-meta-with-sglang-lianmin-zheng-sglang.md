---
id: nKNIL4pd-Zc
title: "Production Serving at Meta with SGLang | Lianmin Zheng | SGLang Summit 2026"
slug: production-serving-at-meta-with-sglang-lianmin-zheng-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Lianmin Zheng"]
channel: "LMSYS Org Official"
duration_min: 20
published_at: 2026-12-03T21:15:19Z
video_id: nKNIL4pd-Zc
url: https://www.youtube.com/watch?v=nKNIL4pd-Zc
youtube_url: https://www.youtube.com/watch?v=nKNIL4pd-Zc
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Production Serving at Meta with SGLang | Lianmin Zheng | SGLang Summit 2026

**Lianmin Zheng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=nKNIL4pd-Zc) · [Conference site](https://www.lmsys.org/)

## Description

Lianmin Zheng explains how Meta adapted SGLang for production serving across Muse and Meta’s family of apps. He walks through runtime checks for KV-cache isolation, invalid activations and weight corruption, followed by performance work on megakernels and Rust components.

The talk shows how reusing CUDA graphs and loading weights from peer engines speed up startup, why Meta uses HiCache’s buffer mode, and how routing, network transfers and storage fit into the serving stack. He also covers bringing production-tested improvements back to open source.

Chapters
00:00 Meta’s production serving stack
02:57 Why Meta chose SGLang
04:52 Request isolation and KV-cache correctness
07:40 Checking activations and model weights
10:32 Megakernels for throughput and latency
12:18 Moving CPU bottlenecks to Rust
13:52 Fast startup with CUDA graphs and peer weights
15:47 HiCache buffer mode
17:11 Routing, network and storage integration
18:30 Bringing production improvements to open source

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,817 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=6s)** Yeah. Hello, everyone. Uh I'm Laming. I'm the tech lead of inference engine at Meta TPD Lab. So in this this talk, uh I will introduce how we use S DRAM to serve super large scale production at Meta. So we built on the open source core and uh we also uh did a lot of customizations to solve some challenging issues for Meta workloads. So it's basically a journey to take a open source simple inference engine into real production. So we will cover four parts. Uh first, um how S DRAM is used uh at Meta and why we choose S DRAM. And then second, correctness. Uh that one is uh very uh critical for like this kind of uh large scale deployment and we

**[0:56](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=56s)** we because in this case any kind of weird error can happen. So our uh principle is errors should fail loudly instead of returning bad results silently. And third uh is performance. So we will show how we do the full stack optimization from the GPU kernel to CPU execution and from like caching, routing to engine startup time. And lastly, we will talk about uh how we do open source collaboration with the community. Um so we can start with this um high level overview. Um it is basically the overall architecture of Meta's production serving stack. So on top of the picture, uh we have all the external customer facing uh apps. You know the very

**[1:44](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=104s)** popular Mills app and uh the Mills code which is a efficient and fast coding agent. And we have the AI capability embedded in Meta family of apps from Instagram, uh uh to WhatsApp. And we also our own image and video generation models. So basically, that's all the external customer apps for Meta. And then all the traffic from these apps, they will go to a multi-cluster routing layer where we we route them to geo-distributed many data centers. And then under the routing layer, the traffic hits the SGDM core runtime. And and at the bottom of this figure, we have

**[2:33](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=153s)** diverse fleet of hardwares from NVIDIA GPU, AMD GPU to Google TPU and Meta's in-house accelerators. So together, this stack is serving millions of meals DAU and billions of Meta family app DAUs. So any small efficiency win will translate to a big cost of saving. And so so why why does Meta choose SGDM? So here is a migration story. Actually, before this one, they are already multiple generations of inference solutions at Meta. So Meta has its built-in in-house inference engines. And they also tried some other open source inference solutions.

**[3:21](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=201s)** But they all didn't work very well in terms of the like code organization, development efficiency. And then this leads to not optimal performance for the serving. So earlier this year, we decided to rebuild the inference stack from the bottom cluster orchestration layer all the way to the inference engine and front end. So for the engine part, we we just picked the SGDM as the starting point. There are definitely some some reasons here. First, we believe SGDM has a very strong community. So the top contributors, they are very technical and we can communicate the engineering results efficiently. That's also why we are here. We have a such a great community. And because of the the technical strength, we believe the at

**[4:10](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=250s)** that time the the engine core has all the basic components done correctly. It has efficient scheduling caching and a good kernel plugin system. And then it's also very easy to extend while maintaining all the good performance features. So we finished the migration to the new stack several months ago and the results were actually very good. We achieved over 2x GPU saving after migration compared to some prior solutions. So I think this project validated Ascend at a super super large scale production. So then we can go through the technical items.

**[4:57](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=297s)** We start from correctness because for apps like Muse, its personal assistant, it contains all the private information. So we have to make sure we protect this private information all the way from the CPU virtual machine and to GPU because in GPU you will do batching of all these requests. A silent bug can can just leak user information across the sessions. That's a very bad outcome. So we we designed a lot of runtime checks to make sure the engine is correct. We are willing to pay a little bit like 1%, 5% overhead just to ensure more correctness guarantee. So that that's our guideline. And then we will check every bit in the GPU HBM from

**[5:46](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=346s)** the KV cache to the activation and to the weights. We will go through each of them one by one. Start from the KV cache. This is the most sensitive one because if you accidentally or if you incorrectly read a large chunk of other requests KV cache, you can still decode it correctly, but you will decode other users private information. And there is also a blog post from Cloudflare and LMCs. They are uh starting similar problems. I think the issue is uh software can always has bugs, so you cannot easily you cannot uh guarantee you don't have any bugs in in the software. So what we uh our solution is we we don't trust uh like all the upper layer level code.

**[6:33](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=393s)** Instead, we we do some runtime assertion checks. So we will attach uh the metadata to each page and each request, and then we record their states, their reference counting, and then their checksum. So uh and then we we only only uh assume uh forward pass some some very basic components. They are atomic. And then after that, we assume uh we we will uh we will uh think some code will have bug. And then uh right before the model forward pass when we before we launch the CUDA graph, we will uh do do do a scan of the all the prefix cache we you we will use in this forward pass and uh revalidate their checksum. Uh if all the checksum pass, then we will run the forward pass. Otherwise, we

**[7:21](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=441s)** will crash the engine and then dump all the debug information. So the bad uh bad um bad results won't be returned to user. Uh actually, this helped us capture a lot of bugs, some very deep race condition uh inside uh the engine. And next one is the um uh checking uh invalid values in the activation. Um so when when we write kernels, there are likely some they are very easy to have race condition, bugs, invalid memory access in the kernel. And then that will sometimes generate uh NaN values, and then it gets propagated all the way to the last layer. And when you do the sampling, you will hit like invalid logic.

**[8:07](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=487s)** Uh then that's hard to to debug. So what we do is we will insert many more break points inside the forward pass right after like several kernels. So when the nan or bad value happens, we can quickly locate which kernel is the is the buggy one. And then during runtime we when we turn on the tracker, if any bad value happens, we also just crash the engine and then dump the inputs, outputs around that layer so we can easily reproduce and fix the kernel bug. I think some race condition you will require like thousands of executions to reproduce once. So this one also helped us capture a lot of bugs inside the kernel.

**[8:58](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=538s)** And lastly is about the weight. So weight you may think that's easier because it's stable constant during the serving, but it's actually also reveal some very interesting low-level bugs. So what we do is we will do two parts to check the weight. First, when you load the weights, it's either reading from disk, from remote like storage or reading from peers, they all go through some TCP or RDMA connection. We will do a checksum after we load the weights to make sure the weights are correct. And second part is actually more interesting. We find after you correctly load the weights like after maybe five to 10 hours, some weights, some bits can get

**[9:46](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=586s)** like randomly corrupted. We still don't know the reason yet, but if you have many many GPUs in your fleet, you will sometimes find this kind of low-level bugs. It's either we believe it's either due to some failure in HBM or some low-level CUDA firmware bugs, but we still cannot explain that. So what we do is we have to run periodic check um to uh every every few minutes or one hour we have the engine will scan all its weights again and report a checksum and we will crash the engine with wrong checksum. So by doing this we ensure the weights is also correct. Okay, so that concludes the correctness part then we can go to the

**[10:34](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=634s)** performance part. Uh the performance we optimize across the full stack from GPU kernel to CPU execution and even to engine startup time. Um we can start from the GPU part. So for GPU part I guess um the most important thing is to develop a better kernels. So we we have um various kinds of mega kernel. Uh for high throughput we have the mega kernel for gems for MOEs. It will fuse compute communication and even expert load balancing all into a single kernel so we can hide all this overhead and make it run very efficiently compiler bound.

**[11:25](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=685s)** And for the low latency part we we can fuse even more aggressively. So actually we we just released a set of open source kernels. They are they are the mega kernel for Spark open and it is just one kernel per layer. It's one single persistent kernel does all the thing from attention to MOE for for just that one layer. So it has very very low overhead and we use PTL to train these layers together. And all this I think is made possible uh by the advancement of coding agents because now the coding agents they can do a very aggressive low level and advanced optimizations and we have a um talk on how we use agents to develop these kernels uh in a separate deep dive

**[12:16](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=736s)** breakout room. And next one is the CPU hot path. So we identified two hot paths in in the CPU part for the inference engine when we several close. I think the first one is the maintenance of the prefix cache because in in prefix cache is a a tree data structure. You have to traverse a lot of nodes and you when you do eviction, you also have to traverse and compute LRU. And if you have millions of context length, that's CPU CPU heavy. So previously that was in Python and that will be super slow for long context. So we migrate we rewrite that one into Rust. We isolate a tree core which will do this heavy

**[13:06](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=786s)** tree operations and then rewrite that one in Rust and then use the Python scheduler to interact with the Rust one. Another one is the front end. The front end is all CPU processing. Do the multi-model pre-processing, do the tokens streaming and chats template rendering. So these are all CPU heavy work. At high concurrency, previously if you use Python, you can also become the performance bottleneck. So we also rewrite this part in Rust and then we see a big performance gain. So these two parts are on the critical path. So we rewrite them rewrite them in Rust and then all of them is also open source in the SGNAM Rust folder. And

**[13:54](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=834s)** the next one is about engine startup time. So if you want to do auto scaling in in the large scale deployment, sometimes you may need to start up thousands of engine at the same time. So startup time can be super important if you want to if you want fast auto scaling response responsiveness. So and if you run the current engine out of box, it may take 5 minutes to 10 minutes to load the engine. It will do like Python import, do CUDA graph capturing, the weight loading. All of this can be very slow and it cannot meet our auto scaling requirements.

**[14:42](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=882s)** So what we do is we we try to extremely optimize this part. We we tackle mostly two parts. The first is the CUDA graph capture. So we don't capture CUDA graph when we launch the engine. Instead, we we serialize the CUDA graph before like a AOT compilation. And when we launch the launch the engine, we just read all the binaries and then modify their printer pointers. So we we don't need to run any Python code to to get the runtime CUDA graphs. And second one is the weight loading. We will have a custom weight loading P2P broadcast protocol. So you you you read the weight from the peer engines. I think this is also kind of common.

**[15:29](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=929s)** Some people already do that in open source as well. And then once we get these two parts ready, we can launch the engine, like launch thousands of engine very fast in less than 1 minute. And this is a very critical feature for for large scale production. And next one is a high cache buffer mode. So this is another issue we find when we using the GB 300 because GB 300 is the latest latest GPU. It has a huge amount of HBM capacity and then but its CPU is not that strong. So compared to the GPU HBM capacity, the CPU hosts the DRAM capacity is kind of limited. And traditionally, if we use the high cache,

**[16:17](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=977s)** it has three layers, L1 GPU cache, L2 host cache, and L3 uh SSD cache. But if the L2 host cache the capacity is even smaller than L1 GPU cache, then it doesn't make sense anymore and it complicates the design and didn't bring any benefit. So what we do is we we will just skip the second layer and then we we make the host DRAM just a staging buffer. It just to write and read and then bridge the L1 GPU cache and L3 SSD cache. So it it this way we we greatly simplify the design and also we we don't see any performance loss. And I think will have a deep dive

**[17:06](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=1026s)** session on on this technique in a breakout room. And finally, we we are talking a lot about the S runtime. It's great, but if we want to build a real production, a single engine is not enough. We have also have to build many layers on top of the engine. So one big component is router. We need to like it needs to handle the cache locality and handle the load balance and handle some signal for auto scaling. We also did a lot of work to make the router ready for like own cluster and own traffic pattern. And also for for different clusters, they always have different network topology. They have different RDMA

**[17:55](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=1075s)** like they have different NICs. They have different RDMA connections. They have different like even file systems. They have different local SSD configurations. So when we bring up a new cluster, we often have to manually tweak all these like network libraries, local storage libraries to fully utilize all the bandwidth for that kind of network topology and SSD configuration. Um, I think yeah, that's pretty much all the technical items. And then when we are doing this, we work closely together with the open source community. So we we we typically the flow is we will develop something internally and we

**[18:44](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=1124s)** verify that in production. And once we think that's ready and it's validated and then that is common, we're very happy to share that back to the open source. So the Rust tree core, I think it's mostly contribution from Meta and the front end we collaborate with the open source and also we release the mega kernel for Mill Spark open. We also work with the community to do the hardware enablement like the Torch TPU. And we also work on the day zero model support like the Mill Spark open. And we have some agent loops to bidirectionally sync some simple bug fixes, some small reusable features regularly.

**[19:33](https://www.youtube.com/watch?v=nKNIL4pd-Zc&t=1173s)** I think that's the way together we make the share the components more better. And yeah, that's all from me. So to summarize, we check the correctness and remove the performance bottleneck and build it together in the open community. Yeah, thanks everyone. [applause] [music]
