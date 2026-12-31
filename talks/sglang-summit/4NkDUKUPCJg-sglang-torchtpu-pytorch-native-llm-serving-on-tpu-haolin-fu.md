---
id: 4NkDUKUPCJg
title: "SGLang-TorchTPU: PyTorch-Native LLM Serving on TPU | Haolin Fu | SGLang Summit 2026"
slug: sglang-torchtpu-pytorch-native-llm-serving-on-tpu-haolin-fu
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Haolin Fu"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-10T22:30:45Z
video_id: 4NkDUKUPCJg
url: https://www.youtube.com/watch?v=4NkDUKUPCJg
youtube_url: https://www.youtube.com/watch?v=4NkDUKUPCJg
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# SGLang-TorchTPU: PyTorch-Native LLM Serving on TPU | Haolin Fu | SGLang Summit 2026

**Haolin Fu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=4NkDUKUPCJg) · [Conference site](https://www.lmsys.org/)

## Description

What changes when a PyTorch model served by SGLang runs on a TPU? Haolin Fu follows the request from the scheduler to the TPU kernels, then looks at moving KV pages between prefill and decode workers and verifying speculative tokens on device. A benchmark on TPU7x leads into two kernel-level examples of keeping data transfers and attention computation busy at the same time.

Chapters
00:00 PyTorch-native serving on TPU
01:26 Inside a TPU7x chip
02:54 Where the TPU backend meets upstream SGLang
05:58 Pulling KV pages from prefill to decode
08:12 Speculative decoding on device
10:32 Serving Muse Spark Open on TPU7x
12:06 Pipelining KV writes and attention
14:39 Launching a model and adding an attention backend

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,012 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=6s)** Thank you everyone for joining the session and I'm Haoling and I'm a engineer at Redis Arc and today I'm very happy to share XLA on positive view. And Google made on Redis Arc collaborate on bringing TPU to XLA through Torch TPU and today I'm going to sorry introduce what it it is what's what runs today how it works on TPU and how to make the performance a maximum and how to build on it. So XLA Torch TPU is not the first repo that XLA run on TPU. There is a sibling XLA Jax and the pain point of XLA Jax is actually it's a complete rewrite of XLA meaning that the device agnostic

**[0:55](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=55s)** features are not shared. For example Redis attention they need to be implemented again and engineers always find feature gaps. So that's the main motivation we have XLA Torch TPU and XLA Torch TPU is actually a plugin that works on top of XLA. So device agnostic features are shared while the plugin itself provide mechanism to implement TPU specific custom optimizations for performance. And for everyone's context here's a brief introduction of TPU chip itself. So TPU V7 chip has two chiplets and on each of the chiplet there is a one tensor core and

**[1:43](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=103s)** two sparse core and inside the tensor core the center is two MXU. MXU is a systolic array that can do a fixed shape matrix multiplication very fast. And there's a VPU for a vector computation and is a XLU for cross lane reduction stuff. And the scalar core is for controlling logic. Um and for sparse core, it targets mainly the irregular gather scatter work. So between chiplets, they communicate through die-to-die fast communication. Oh sorry. Within tensor core, there is a V mem that's among the computer unit. So V mem is SRAM with for V 7 is 64 megabytes

**[2:33](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=153s)** space. That's for holding the tensors that loaded from HBM and ready to do computation. Okay, so between the chips, there's ICI connection if within a pod and across pod it's a DCN communication. And here is how TPU is integrated with SGR. So typically it's split into several layers. The first layer is engine layers that's device agnostic. So typically it's scheduler with all features like ready attention. And the next layer is Python model code. So for the Python model implementation for the models, that's a native torch

**[3:24](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=204s)** reference typically. And if people want to do performance optimization, the work typically needs to be done in the SGR torch view plugin itself. And the plugin architecture design find out the hotspot that usually needs customization on devices. For example, the attention modules, MOE modules, KV pool and compile framework. And most of the time people need to write powers kernels that push the performance to the maximum. And whether it's native torch or powers kernels, they are lowered through torch TPU to stable graph. And stable is further compiled by XLA compiler and TPU compiler and executed

**[4:12](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=252s)** with PGT runtime. Um yeah. And here is a quick scan through of what's supported regarding the models and features on today. So torch TPU at a high level target to support and optimize all the frontier open source models targeting specifically a gentic workload. Some of them I want to highlight is New Spark Open K 3.1 and DeepSeek V4 Flash V4.1 is coming. And GM 5.3 Flash and 5.3 and family. And for feature, most of the GPU features are ported to TPU and

**[5:01](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=301s)** optimized. And a few of the things we can highlight is attention modules, attention implementation. All of these popular attention have been implemented in including and linear attention like GDN, KDA and sliding window attention. Parallelism wise, we support PCP and DCP. And spec decoding, we support MTP, caching, we support prefix cache and disaggregation PD with TP resharing. And I would like to dive a little bit deeper into how the important features

**[5:51](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=351s)** are supported on TPU. And what's the unique problem on TPU and what's the solution for them? So first one is PD. On the top, I think the coordinator of PD mostly reused. So, the router is shared with GPU. It could be mini LB, STL router LMD. And the router is responsible for um pair preview and decode side. And um typically decode side will send the pull request and get the KV chunk that's finished computation on previous side um and fetch them in chunks. And what's different on TPU is um we rely on TPU Riden which is also called TPU Sync that's provided by

**[6:39](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=399s)** Google as the transferring library. Um what it does transferring is um it first trigger D2H DMA to transfer the KV uh from HBM to host. And uh there will be four TCP streams um that transfer the KV chunk by chunk to the decode side and decode side will do H2D DMA to uh load the KV to HBM. And the computation of each chunk and transferring is overlapped. Um here are some unique problem on uh PD uh for TPU and due to limited time I will focus on the first one. Um

**[7:27](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=447s)** so a TPU requires the computation graph to have static shape input. Um so um the problem we usually see is for PD for different request the transfer KV size is really different. And for each of the size if we just do a basic way that we gather them together in HBM and do transfer the length of the KV is different. So that will require recompilation of graphs on the fly and that will kill performance. Uh the solution is we actually do um DMA on raw KV pages from HBM to host directly. Um that the performance is better. And a different uh interesting feature um supported by

**[8:18](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=498s)** TPU is spec decoding. So for everyone's context, spec decoding is an optimization that um doesn't do decode one token at a step. It do decode for multiple tokens by having a draft model that's very small. And uh it can generate a few draft tokens and we use the target model as a verifier to verify which tokens can be accepted. And once they accepted, the new KV will be committed and written back to HBM. And a problem on TPU is the acceptance is is different and it's data driven and only known once the verify model finished. So uh it could uh uh a few problems. The biggest one is uh the host side needed the acceptance

**[9:06](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=546s)** to decide whether it needs to allocate new KV pages for the next step. Um so this step, the device finish forward, it needs to hand over the data back to host to the calculation of KV page and send it back to device for the next forward and this cause a device bubble. Um, and the solution of it is we actually pre-allocate two times of verify window uh for holding the accepted KVs. Uh so that this step device finish forward of the model and directly goes to forward to next model while the allocation of KV can be computed for even next steps on host in parallel. And

**[9:54](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=594s)** yeah, same. I will focus on a small detail problem uh also caused by the static shape requirement. So uh the acceptance of each request can be different um and because of the static shape requirement of TPU, it will result in compact recompilation of graphs. And this time the solution is to do padding of the acceptance tensor to exponential of two. And we do a head of time compilation with different sizes of buckets, so no compilation is required on the fly. And here is a showcase of the end-to-end performance we achieved on a frontier model. Typically new Spark open.

**[10:43](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=643s)** And the figure is the agent X benchmarking result. So agent X is benchmark provided by semi analysis that that's replay of a cloud code sessions with a sub agent and multi turn chat and two calling which can be up to 1 million context. And the blue curve is TPU one. So it's a performance it's cost efficiency actually beat other devices on almost every point. And in the center of the optimization it's a mega kernel that fuse 62 layers of new Spark open model into one Spark kernel

**[11:33](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=693s)** which allows very aggressive prefetching of weights MOE weights or KV. And besides that there's D flash two enabled and also L two cache L two high cache with session aware eviction that heat 95% of cache hit rate on every point. So I'll pick two interesting optimization we did on in inside mega kernel that's beyond the prefetching of weight. First one is pipeline KV writes. So every time attention module finish the calculation it needs to write back the new KV. And a basic way to do it is we read the KV page from HBM to VMem.

**[12:21](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=741s)** And we do the in VMem in place merge of the new KV into that page and we write back the page to HBM. Which is bad because the DMA engine sits idle in a big portion of of time. And then we designed a better pipeline which first we load more pages of KV at a time. And we when we do the in VMem merge of new KVs once we finish the first chunk we can start triggering the write back of the KV to HBM while we are also doing the the merge for the second chunk. And also when we don't need to wait for finish of writing back the page KV pages we can directly start the loading of

**[13:11](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=791s)** next chunks KV pages because we can utilize the staging buffer of VMem that we ping pong the buffer between two half of the VMem. And next optimization is better attention pipelining. So a classic way of doing flash attention style pipelining is we load a chunk of KV and then we do QK in a tile and we do running max in that tile. We do EXP for soft max and we do PV and then we update the accumulated PV using the running max. And then only after that point we can do the computation for the next chunk. But due to the nature of Milvus Bar open

**[14:00](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=840s)** and it has a weightless QK norm so that it's very safe to remove the running max. And without running max there's a we remove an important dependency from one chunk to the previous. So we can do better pipelining. What we do is we load instead of loading one chunk at a time, we load all as much chunk as possible of KV and we do QK and Softmax for this chunk and then we trigger PV for this chunk while we also trigger QK QK and Softmax for the next chunk. And yeah, so I would like to next I would like to introduce how to get started with

**[14:48](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=888s)** so on the left hand side is the command to launch 120B server with GPU and on the right hand side how to launch it with TPU. The only difference is you need to specify the plugin platform and the device. And in most of the time engineer wants to optimize with their own pulse kernels and they can do with this simple loop just write their own pulse kernel, register it through TPU op mechanism and write attention back end in and register it. And also provides very easy harness to

**[15:34](https://www.youtube.com/watch?v=4NkDUKUPCJg&t=934s)** finish the loop of launch the server, do the measurement, trace and do the accuracy work. And finally I would like to talk a little bit about future of we want to push the agentic price performance, make it a good RO rollout engine and provide frontier support, production at scale and agent native development. And I put some link here for follow-up. Feel free to reach out offline. Thank you everyone.
