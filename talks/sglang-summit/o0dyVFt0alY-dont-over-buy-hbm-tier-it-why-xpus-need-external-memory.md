---
id: o0dyVFt0alY
title: "Don’t Over-Buy HBM, Tier It! (Why XPUs Need External Memory Hierarchy) | Nikita Lazarev"
slug: dont-over-buy-hbm-tier-it-why-xpus-need-external-memory
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Nikita Lazarev"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-09T18:33:52Z
video_id: o0dyVFt0alY
url: https://www.youtube.com/watch?v=o0dyVFt0alY
youtube_url: https://www.youtube.com/watch?v=o0dyVFt0alY
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Don’t Over-Buy HBM, Tier It! (Why XPUs Need External Memory Hierarchy) | Nikita Lazarev

**Nikita Lazarev**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=o0dyVFt0alY) · [Conference site](https://www.lmsys.org/)

## Description

What if a GPU kept only the hottest parts of its KV cache in high-bandwidth memory? Nikita Lazarev of Netpreme uses sparse attention and SGLang HiSparse to explore this question. He shows how a high-capacity external tier changes which tokens stay close to the GPU and which ones have to move.

His prototype comparisons separate the value of extra capacity from the value of a faster link. He also discusses the software that would make tiering practical, from GPU-initiated transfers to prefix-cache prefetching.

Chapters
00:00 Why scaling HBM is difficult
02:58 How models adapt to memory limits
04:20 Adding an external memory tier
05:32 Sparse attention and the KV cache
07:08 How SGLang HiSparse selects cached entries
08:26 Comparing capacity and bandwidth
10:22 Data movement in a tiered system
11:56 Software primitives for HBM tiering

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,494 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=o0dyVFt0alY&t=8s)** Okay. [applause] Uh hi everyone. My name is Nikita. I'm I'm a founder and CEO of Netfetch. And we are a chip company. We're building hardware and software for efficient memory hierarchies for GPUs and broadly for AI accelerators. And yeah, today I'm going to talk about why it's important. This is also something people call memory tearing and why it's a good solution for expanding GPU HBM capacity memory wall. So yeah, I mean, first of all, I want to start with the with the sentence that HBM is great. It's it's the best memory for AI, honestly. It has low latency, low energy consumption. The only problem with this is capacity. And it's really hard to scale HBM capacity. So the largest GPUs existing today, they only have 450 to 450 GB of

**[0:57](https://www.youtube.com/watch?v=o0dyVFt0alY&t=57s)** HBM close to compute. And as an ML ML systems engineer and researcher, ideally all of us, we want to have something like this, something like 5 TB or even 10 TB per single chip. Yeah, but unfortunately, HBM does not scale and building something like this today is impossible. There are a lot of issues with interconnection technologies, with packaging, with manufacturing, energy, thermal constraints. And especially recently, HBM is is going through a severe supply crunch and cost issues. HBM is the most most expensive type of type of type of memory outside of outside of SRAM. And yeah, so there are many many startups trying to solve these problems and trying to put more HBM close to compute in many different ways.

**[1:45](https://www.youtube.com/watch?v=o0dyVFt0alY&t=105s)** But even if it's possible, it will still take a lot of time and the whole total cost of ownership story is very unclear here. And reliability. Like when you start building gigantic chips with with a lot of HBM, like the reliability is fundamentally uh not easy to solve. So yeah, uh and this plot shows the the history data on example of NVIDIA GPUs when it comes to HBM capacity. So we started with 80 GB back then in 2020 for like A100 generation. And uh we managed to scale it up to like 288 GB. That's what we see today in B300 Rubin type of GPUs. And this scaling is much lower than how we manage to scale flops. Uh and yes, like NVIDIA is is is NVIDIA tried to tried to build 1 TB chip for

**[2:33](https://www.youtube.com/watch?v=o0dyVFt0alY&t=153s)** the next generation, Rubin Ultra. But there are a lot of rumors that this is actually canceled and it's probably going to be 192. So we'll see. But even if they make it, it's still uh like the chip is going to be very expensive and power hungry. So again, like the total cost of ownership of building infrastructure with these chips is still unclear. So yeah, HBM is great memory, but super hard to scale as as a hardware. And what's happening on the model side on another on another side, models they tend to evolve around hardware constraints. And that's a good thing for us. So back then when Transformers first first show up, we saw like let's say MHAGQA type of attention, which is severely memory bound in terms of capacity and bandwidth. And then we saw like especially in the open model communities, a lot of alternative attention designs, MLA, DSA, KDA, Kimi

**[3:24](https://www.youtube.com/watch?v=o0dyVFt0alY&t=204s)** Delta attention, linear attention, which are working surprisingly well. And we also see the models themselves are changing too. Like recently we saw Ngrams, Loop Transformers, and many others. So basically uh we know how to train these models efficiently and we don't necessarily need to be bottlenecked, crazily bottlenecked by HBM bandwidth and capacity. So essentially there is a lot of room to innovate uh to innovate model designs around hardware constraints. And I personally believe in this sort of like model model hardware co-design future when eventual solution will be somewhere some hardware which is bottlenecked by laws of physics and economics. And then the model will be uh will be co-designed for this particular hardware tradeoffs. Uh and memory tiering is one of the things uh one of the examples where this

**[4:11](https://www.youtube.com/watch?v=o0dyVFt0alY&t=251s)** model hardware co-design is actually moving. It's just one one one one example of interesting hardware plus software which is which are much more optimal than just like keep pushing things into HBM. So what is memory tiering? Uh yeah consider consider uh B300 type of oh that's actually not B300 it's Rubin class of generation uh GPUs with let's say 280 gigabyte of HBM capacity and 20 terabyte of bandwidth. So what is memory tiering? It's basically let's just leave it as it is and add external memory tier. That's actually what we're building in our company. Uh and our our product specification is here on the slides. So it's 24 terabyte of external memory connected to the GPU over a low latency 3.6 terabyte per second bandwidth network. And uh

**[5:00](https://www.youtube.com/watch?v=o0dyVFt0alY&t=300s)** alongside with uh with the memory tiering software which is designed to handle latency and handle carefully handle the bandwidth difference between HBM and external memory tier we can actually solve very interesting uh performance gains for certain especially like recent models which are structuring around HBM capacity constraint. And in particular we can do much more efficient prefix caching, sparse attention, we can run n-grams from this memory, uh we can do expert offloading, we can do a lot of offloadings and RL post training that people do these days. And this is all structured around the memory tiering concept. Uh and for the rest of the talk I'm going to dive deeper into our implementation of sparse attention on on the memory tier architecture like this and we'll show what what what what what the what the performance and efficiency advantage it it we we can get when

**[5:48](https://www.youtube.com/watch?v=o0dyVFt0alY&t=348s)** running inference with the with this memory tiering. So before we move to sparse attention what is like very quick recap what how how attention works? Uh let's say we have a token coming in and in in classic attention in a dense attention that's how we also call it we have to run this token against the whole history of the context. So we run uh we run this token across the full uh the whole keys. We compute similarity scores, like attention scores, and then then we project to the values and we get the output. So that's a classic attention. And what happens uh with the sparse attention? So the idea is that whenever token comes, we don't run it entirely like the entire history of of context. Uh we we send the token through the thing called lightning indexer which computes like according to this simple equation, it computes the scores, like how important each token in the history

**[6:35](https://www.youtube.com/watch?v=o0dyVFt0alY&t=395s)** uh is actually actually matter for this particular new token. Like in this example of the the orange the orange rectangles, they are more important, and we collect the top K tokens, and then we only run attention against this top K keys and values. Yeah, and the rest the the rest the rest is similar. So in terms of hard [laughter] oh yeah, and a lot of a lot of open models that are most powerful models these days, including Kimi K 3.1, are based on sparse attention implementation. It's a much more efficient implementation in terms of in terms of the memory shortage, memory challenges. Um yeah, and uh in terms of systems design, like how how how how the how how the hardware looks like when we start to actually run these models. In case of dense attention, we have to put everything inside HBM. And essentially like we read we read all the tokens from the history,

**[7:23](https://www.youtube.com/watch?v=o0dyVFt0alY&t=443s)** and then we store all them too. And with sparse attention, we only need to store top K tokens in the HBM tier. This is what we also call like hot tier, hot memory. Uh and then everything else can be offloaded somewhere else. And today this somewhere else is just CPU DRAM. Uh this is what S J Long high sparse is actually based on. They only store um active tokens. They have like a they have a basically like LRU cache, and then they store the hot tokens in the HBM, and whenever there is no space anymore, they evict tokens into the into the external tier. And the original implementation just using CPU DRAM over PCIe or NVIDIA C2C already shows 4.7 times throughput improvement in terms of decode speed, decode tokens per second. And

**[8:09](https://www.youtube.com/watch?v=o0dyVFt0alY&t=489s)** uh what we did is the the claim we are making is that High Sparse was designed, it was implemented on the CPU flooring because that's the only type of hardware from a memory tiering that exists today. And with our system people can get much more capacity and much more bandwidth for for the external warm tier. So we prototyped High Sparse on a system with our own device, like our device is called XM and in this prototype it's the bandwidth is slightly lower than what we are envisioning in the product. So this one is only 900 GB per second per GPU. And yeah, we have pre-filled GPUs, decode GPUs and they share this centralized memory pool. The pre-filled GPUs store an entire KV history entire context in it and then decode GPUs just fetch the top K tokens.

**[8:58](https://www.youtube.com/watch?v=o0dyVFt0alY&t=538s)** And yeah, and on that plot we compare what what what we we compare the chip efficiency with all sorts of existing memory tiering solutions like again CPU DRAM, CXL, NVIDIA C2C. And the biggest claim is that both capacity and bandwidth matter here. So for example on that plot it shows on the white axis it shows the batch size and on the Y axis it shows the decode throughput in terms of tokens per per second per GPU. So with the red line with the PCIe cost memory that's the most classic way of running a flooring today. The batch size becomes limited with 32, you really cannot fit more. And even if you start expanding at the CXL the bandwidth is not there. The bandwidth is not enough to to handle it. And NVIDIA C2C provide better bandwidth but they have capacity problem as well.

**[9:45](https://www.youtube.com/watch?v=o0dyVFt0alY&t=585s)** So essentially if you can unlock memory tier with the right capacity and right bandwidth you can get up to 2.4 overall increase in terms of tokens per second per GPU. And with with our with the product we are building with our final spec which is faster than than in this in this test bed. We are we we can even achieve 5x improvement in token per second per GPU at at the default phase. And that's that's a significant improvement in terms of the overall cost of tokens. And yes, so we while we are building hardware, we also working on the software stack. It's not just enough to build a fast external memory tier. It actually comes with challenges. And the challenge is that this high bandwidth session starts hurting us. So

**[10:33](https://www.youtube.com/watch?v=o0dyVFt0alY&t=633s)** memory tier is by definition external, right? That's why we have much more capacity there. And the latency of external memory tier is in the order of 1 to microseconds median latency and it can can even be more than tens of microseconds tail latency. And under such a high bandwidth, we end up having a system with very large bandwidth delay product. So implementing efficient pre-fetches is very challenging here. Like if you start using let's say TMAs or load store instructions or pre-fetch kernels, you end up burning a lot of assembly resources to hide this latency. And also there is a non-trivial amount of SRAM that needs to be allocated for the buffers, for the for the staging buffers. And yeah, and things are getting actually harder for for the modern attention designs like sparse attention

**[11:21](https://www.youtube.com/watch?v=o0dyVFt0alY&t=681s)** because this this like enlarge bandwidth delay product is also combined with very fine granular memory access pattern. Like for example, in deep seek in in the deep seek models is just 800 bytes per token and they all like scatter in memory, so you have to somehow randomly access them. And then there are also data hazards, data dependency between the top K router and the pre-fetcher. So you have limited opportunity for latency hiding. It's it's really gets challenging and even if you build the hardware memory tier, it's not just you put a pointer into this memory and then the kernel starts working. So you still need to engineer a lot of things related to data movement. And in our company, we're also working on the entire software stack designed for efficient memory tiering. Not necessarily for the hardware we're building, in general for any memory tiering. We can also run NVIDIA GPU much more efficiently than than than what you

**[12:10](https://www.youtube.com/watch?v=o0dyVFt0alY&t=730s)** can get just by like simply uploading data in in a naive way there. And we are working on our own data movement primitives such as GPU initiated DMAs, scatter gather kernels, various swapping kernels based on pretty much like everything that GPU offers for data movement, async memcopy DMA DMAs. And we we yeah we we combine them in a set of kernels. Like for example for high sparse we build our own kernel we call it pool sparse. It's based on running essentially running sparse attention from enormously large capacity long latency external memory efficiently. We also working on prefix caching prefetchers for for key value caching for prefix caching use cases. And all together is is is essentially like a single unified

**[12:59](https://www.youtube.com/watch?v=o0dyVFt0alY&t=779s)** memory tearing management library that's how we call it which consists of a lot of kernels, data movement primitives, ways how you allocate memory on heterogeneous hardware. And with with with all this we believe we can run inference stacks much more efficiently on any memory tearing architectures. Yeah so that's the most of most of the things I wanted to talk about today and in conclusion again we like HBM as amazing memory but it's really challenging to scale it and make it cost efficient. And thankfully you don't necessarily need to push it that hard because not all the data in in LLMs actually need high bandwidth memory at that level. So there are many possible architectures structuring around hardware constraints including memory tearing. And we'll so we will start seeing this model hardware co-design happening and in our

**[13:47](https://www.youtube.com/watch?v=o0dyVFt0alY&t=827s)** company we'll leverage it. We moving in the same direction. We are building efficient memory tearing solutions with all the corresponding software stack to to make sure they can be actually efficiently utilized. So yeah efficient hardware, efficient HBM tearing is still to come. We are working on this. And yeah we excited to continue pushing the boundary of model hardware co-design. Thank you.
