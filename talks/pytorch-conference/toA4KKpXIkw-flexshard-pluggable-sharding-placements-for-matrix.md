---
id: toA4KKpXIkw
title: "FlexShard: Pluggable Sharding Placements for Matrix Optimizers and B... W. Feng, A. Sinha & A. Zhang"
slug: flexshard-pluggable-sharding-placements-for-matrix
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 20
published_at: 2026-11-12T15:41:28Z
video_id: toA4KKpXIkw
url: https://www.youtube.com/watch?v=toA4KKpXIkw
youtube_url: https://www.youtube.com/watch?v=toA4KKpXIkw
tags: []
topics: []
transcript: true
---

# FlexShard: Pluggable Sharding Placements for Matrix Optimizers and B... W. Feng, A. Sinha & A. Zhang

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `20 min`

[Watch the recording](https://www.youtube.com/watch?v=toA4KKpXIkw) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

FlexShard: Pluggable Sharding Placements for Matrix Optimizers and Block-wise Quantization - Wei Feng & Anshul Sinha & Ailing Zhang, Meta

FSDP1, FSDP2, and newer variants often differ mainly in sharding strategy, yet each has historically reimplemented the same runtime machinery: unshard/reshard hooks, collective scheduling, buffer management, and gradient reduction.

This talk introduces FlexShard, a prototype PyTorch abstraction that decouples parameter sharding from this runtime via a small Placement contract, where each Placement owns not just its layout but its collective lifecycle.

FlexShard provides FlatShard, row/column-wise Shard, Owned, and RaggedShard on one torch.compile-traceable runtime. Two novel use cases become possible that FSDP can't express:

(1) optimizer-aware sharding for matrix optimizers like Muon — an Owned placement keeps each matrix whole on one rank, enabling communication-free Newton-Schulz on full parameters;

(2) quantization-aligned sharding for block-wise FP8 all-gather — a tile-aligned RaggedShard quantizes before the gather, moving half the bytes. The same tile-aligned recipe can potentially be extended to FP4."

## Transcript

*2,380 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=toA4KKpXIkw&t=0s)** Good morning, everyone. Today we are going to introduce FlexShard. It's a pluggable sharding placements for matrix optimizers like Muon and block-wise quantization like MXFP8. What is FlexShard? It's a data parallelism API for sharding model and optimizer states. It's also a API to manage the transitions between forward, backward compute sharding, and storage sharding. Say, when you do tensor parallel on the parameters during forward and backward, you might use shard zero, shard one to shard the matmuls. But when you are

**[0:50](https://www.youtube.com/watch?v=toA4KKpXIkw&t=50s)** doing optimizer step out of the forward and backward, you might want another placement which is own placement, so you can do Muon on the full parameters. FlexShard is also a back-centric API, meaning we do this all gather and reduce scatter layer by layer to make sure you prefetch one layer at a time and communication are well overlapped with the per-layer competition. FlexShard offer extensible sharding strategies for parameters and gradients. You want to express Megatron style or FSDP style flat buffer sharding, that's supported. If you want to support FSDP two style

**[1:40](https://www.youtube.com/watch?v=toA4KKpXIkw&t=100s)** per-parameter sharding, yes, we can express that. On top of that, we can support Muon with our own and block shard placements and block-wise quantization with those placements. Then, if you have further customization needs, you can register your own placements. Optimizer runtime Uh we also offer optimizer runtime to overlap communication computation. Uh we will show the case in the mirror later. And FlexShard is intended as a placements replacement of FSDP2, FSDP1, and a simple FSDP with bitwise numerics um when using the same placements.

**[2:31](https://www.youtube.com/watch?v=toA4KKpXIkw&t=151s)** The first motivation of FlexShard is μ on. μ on requires doing computation during optimizer step on the full parameters. At the left of the figure, you will see dense parameters. If you are using FSDP2, those parameters will be shared row-wise using shard zero. At the right side, this is what we want to promote. If you are dealing with μ on optimizer, what you should do for the up model states, you should be using FlexShard. So, one rank owns the entire of the full parameters.

**[3:18](https://www.youtube.com/watch?v=toA4KKpXIkw&t=198s)** By optimizer step, we can achieve a communication-free μ on using only block shard placements. The next motivation is aligned sharding with block-wise quantization. What do you see on the left side and right side, you will see square blocks. That's the block-wise quantization block-wise scaling. Um it should be a 128 by 128 on Hopper and 32 by 32 on Black Pearl. At the left side, if you are using FSDP2, that will be shard zero. And depending on your world size and the parameter shapes, there's a chance that you shard in the middle

**[4:06](https://www.youtube.com/watch?v=toA4KKpXIkw&t=246s)** of a block. That will prevent the infrastructure to do quantization at the sharded states. At the right side, what we want to promote is use block shard. In a sense that when we shard parameters, it's always always aligned at the parameter boundary to make sure you can do local A max compute without communication. The next motivation is user-defined placements. Um you want to do your own placement experiment without in reinventing the whole communication runtime. Um in that sense, we can express

**[4:56](https://www.youtube.com/watch?v=toA4KKpXIkw&t=296s)** Megatron DDP, FSDP 1, V scale FSDP. And we also can express FSDP 2, DeepSpeed uh 03 on top of that uh because of a Meon um and block-wise quantization, we have owned and block shard. Here's the API. We do we call flex shard on the model at the top level. And what we want user to specify is what's the bucket. Usually a bucket is a layer and usually for MOE model, you have the dense parameters, which is the tension part. You have sparse parameters, which is the rotated

**[5:44](https://www.youtube.com/watch?v=toA4KKpXIkw&t=344s)** experts. For the dense part of the tension, you should think about what are the FQ ends of the parameters we want to group them together for a single auto all for single all gather. And you should think about what the placement we want to use. Is it owned because we want to do muon later? Is it shard zero shard one with what do you care is Adam W? And for the sparse parameters, you should think about um which dimension represents the number of experts. And uh we are using EDP mesh. Um so FlexShard and EP parallel can compose

**[6:37](https://www.youtube.com/watch?v=toA4KKpXIkw&t=397s)** together on the MOE part. And the next thing is FlexShard for optimizer. So if you want continue use FSDP two style sharding uh by using shard zero on top of that, you want to muon in a communication efficient way, that's what we provide. FlexShard for optimizer for distributed muon. So the first thing you do is is called boost build distributed muon on the parameters and you should be think about what's the compute sharding we want for

**[7:26](https://www.youtube.com/watch?v=toA4KKpXIkw&t=446s)** each parameter and what are the bucket configs. So one example again is for the attention layer you need to think about for the QKV, we should be using block shard and for the WO, we should be using owned. So muon can can compute the NS on those full matrix. For the rotated experts, say if the dimension zero represents number of experts, we should sharding along those dimensions. I will pass to >> Hi. All right. So we've talked about our motivations for FlexShard, but how does it actually perform in today's world? Let's first start with D Tensor Muon.

**[8:13](https://www.youtube.com/watch?v=toA4KKpXIkw&t=493s)** Our baseline today is an FSDP2 sharded zero model with D Tensor Muon, which requires per parameter all gather. Now, keeping model sharding the same and swapping in FlexShard's D Tensor Muon, which groups matrices into buckets and swaps them via all to alls while overlapping them with compute, we are able to achieve a 1.74 times speed up over the baseline. And this is already available to use in Torch Titan today. Now, this is great, but we're not done yet. By using FlexShard in the end-to-end process using our newly owned and block sharded placements, which keep the matrices on the ranks that update them, we no longer have to do any communication during the optimizer step. This communication-free Muon provides a 1.75 times speed up over the already improved communication-efficient Muon.

**[9:05](https://www.youtube.com/watch?v=toA4KKpXIkw&t=545s)** All right. But, where do these gains actually come from? You might be thinking it comes from eliminating communication bandwidth, but the real cost here is synchronization. As you can see in our figure, for FSDP2, each bucket exchange waits on the slowest rank to finish its Newton-Schultz computation. And this is for every bucket, which adds up over time. With FlexShard, there's nothing to line up in the middle of the optimizer step. Each rank simply runs its computation on the ranks that it owns, and we have to wait for the busiest for the rank's busiest job. Now, the key point here is we only have to wait once per busiest rank, and not once per busiest rank per bucket. Because of this, we actually expect our performance gains to scale to grow with scale. So,

**[9:54](https://www.youtube.com/watch?v=toA4KKpXIkw&t=594s)** the reason being is at the plateau, for FlexShard, we will wait on the rank with the largest matrix. And for FSDP2, we will wait on the rank with the largest matrix in every bucket bucket after bucket. Because of this, at 2048 GPUs, we expect our performance gains to actually be three and a half times faster. What about block-wise quantization? So, our baseline today is a BF16 all-gather with post all-gather quantization. Now, FSDP2 does provide an FP8 all-gather method already, but it is restricted to tensor-wise quantization and also requires an AMAX all-reduce. Our FlexShard implementation keeps each block on one rank. So, that way we are able to quantize all the blocks without having to do an AMAX all-reduce. When we are compute-bounded, we show a

**[10:42](https://www.youtube.com/watch?v=toA4KKpXIkw&t=642s)** 20%improvement in TPS. And these gains are largely driven by the fact that we reduce the all-gather payload by about 50%. But even when we are compute-bounded, we still show a 10%improvement in TPS. These gains are driven by two factors. First, we're no longer quantizing the whole weights on each gathered each gathered weight on each rank. We only have to quantize local shards. The second is, we FSDP2's attention runs slower alongside its gathers. I'll now pass it back to Wei to discuss Megatron DDP versus FlexShard. >> So, we know many companies and many startup startups forked Megatron and continued to build their training stack on top of it. So, that's why we want to

**[11:30](https://www.youtube.com/watch?v=toA4KKpXIkw&t=690s)** do a deep dive on FlexShard versus Megatron DDP. So, here's the same flow. FlexShard and Megatron, we all started from data parallel where data loader give us a local batch to each rank. And by that time, what we need to do before forward is a all-gather. And the first difference is that FlexShard shard parameters at the boundary of per head, per expert, or per quantization blocks. So, when we do all-gather, we all-gather from those boundary-aligned parameters into full parameter for computation. That's the first difference. So, when we are all

**[12:18](https://www.youtube.com/watch?v=toA4KKpXIkw&t=738s)** done with all gather, both Megatron and us we have full parameters replicated across ranks, right? So, the following forward we will have the exact same logic. Doing compute on a full parameters layer by layer. And there's one thing. We um in FlexShard if you enable PP uh pipeline parallel, we should be turning off the re-shard of the forward between micro-batches to avoid all gather again again. But if you're at a small-scale training, you should really turn this flag on to save you members if you are not using pipeline parallel. Now, talking about the backward.

**[13:10](https://www.youtube.com/watch?v=toA4KKpXIkw&t=790s)** All of us start from the backward and we will have a partial gradients. The difference between FlexShard and Megatron DDP is mainly how we are sharding the optimizer states. Where in FlexShard we shard out the boundary of the heads and experts. And the the other difference is we shard the model states as well. So, because the parameters are shard at the boundary of the heads and experts, everything is ready for compute locally for dist mule. So, FlexShard comparing with Megatron DDP can remove the communication in the

**[14:00](https://www.youtube.com/watch?v=toA4KKpXIkw&t=840s)** optimizer. So, that brings the topic of reduce the syncs across the ranks during the training steps. So, to recap what do we have today? FlexShard is a co-design between model and optimizer. We use on the block shard for Muon. We align model sharding with block-wise quantization. You should care about block shard for MXFP8. We also allow user to register custom placements to describe their tensor layout programmatically. So, that describes how you want to unshard the parameters, how you want to

**[14:48](https://www.youtube.com/watch?v=toA4KKpXIkw&t=888s)** reduce the gradients. This FlexShard API is a uniform front-end across eager and compile. The availability in OSS, FlexShard for optimizer is already landed in Torch Titan. So, if you are a user that builds on FSDP2 and you want the best possible Muon experience um on the FSDP2 stack, you should check out our Torch Titan recipe. If you are adventurous, you want to shard the model at the boundary of the parameter um parameters and block-wise uh quantization, you should try out our

**[15:38](https://www.youtube.com/watch?v=toA4KKpXIkw&t=938s)** FlexShard repo and integrate with your trainer. If your trainer is built on top of Megatron, we have a Megatron fork that adds the FlexShard on top of it. We tested that FlexShard works with all the Megatron parallelisms. And also, we work with main grad, the Megatron tricks. Um so, welcome to give it a try. Any questions? We have some time left. >> I see.

**[16:36](https://www.youtube.com/watch?v=toA4KKpXIkw&t=996s)** Um, in flight chart your outside of the um forward and backward, we use plain touch tensor plus uh sharding metadata. In that way, we want to get rid of the D tensor dispatch overhead during optimizer step. At the same time, because we have plain tensor sharding metadata attached to the plain tensor, uh DCP still works and know how to shard and reshard the parameters. So, checkpointing works. Uh if you are using our dist MUA, yes, uh we understand the sharding. >> I guess [clears throat], um,

**[17:31](https://www.youtube.com/watch?v=toA4KKpXIkw&t=1051s)** I'm just wondering if, like, avoiding communication overhead is still placing, um, like, if there is, let's say a, a data parallel um with large enough as the size increases, can, like, a single rank end up, like, owning multiple, more than one matrix, at which point you're still bounded by, like, the slowest, uh, rank in the, in among the GPUs in, in DP? Um so that I don't know if you've done any evaluation of like the trade-off between communication gains versus like the slowest ones being the slowest. Uh the other one was like I had a question like does I'll combine this second one with TP. Have you done any evaluation because TP can be like

**[18:18](https://www.youtube.com/watch?v=toA4KKpXIkw&t=1098s)** awkwardly sliced? Do you have any thoughts about those? >> Yeah. So, >> Thank you. >> it those are really insightful questions. Um first, the communication is always bounded by the slowest rank who has the largest single parameters. That's is true during forward and backward. That is also true if you want to do communication in the mirror steps. The question is where do we want to hide the communication? The battle flag shard is forward and backward have more compute to overlap with the communication. Even each rank have uh have unbiased have biased allocation of the parameters.

**[19:07](https://www.youtube.com/watch?v=toA4KKpXIkw&t=1147s)** And we project that at the large scale um to the extreme case, each rank only have one full parameters. In that case, um mirror compute, which is less, basically a map most, there's isn't enough compute to overlap with that. So, it's better to place the communication in the forward and backward. Uh the second question is for TP. If you enable TP parallel, the compute sharding is shard zero shard one during forward and backward. Flex shard offers you to convert the TP sharding into owned and block shard placements

**[19:54](https://www.youtube.com/watch?v=toA4KKpXIkw&t=1194s)** when you go outside of the forward and backward. So, everything is prepared uh for the uh mirror local compute. Okay. Thank you everyone for attending. [applause]
