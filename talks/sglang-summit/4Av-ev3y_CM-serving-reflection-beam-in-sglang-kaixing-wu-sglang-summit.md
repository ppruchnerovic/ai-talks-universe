---
id: 4Av-ev3y_CM
title: "Serving Reflection Beam in SGLang | Kaixing Wu | SGLang Summit 2026"
slug: serving-reflection-beam-in-sglang-kaixing-wu-sglang-summit
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Kaixing Wu"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-09T18:33:15Z
video_id: 4Av-ev3y_CM
url: https://www.youtube.com/watch?v=4Av-ev3y_CM
youtube_url: https://www.youtube.com/watch?v=4Av-ev3y_CM
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Serving Reflection Beam in SGLang | Kaixing Wu | SGLang Summit 2026

**Kaixing Wu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=4Av-ev3y_CM) · [Conference site](https://www.lmsys.org/)

## Description

Beam uses a mixture of experts and two kinds of attention. Kaixing Wu of Reflection AI explains why a fixed split of KV-cache memory wastes space when request lengths vary, and shows how a shared pool changes the number of long requests the same GPUs can serve.

He compares tensor parallelism with data-parallel attention and expert parallelism at different loads, then presents an experimental mixed-precision KV cache that uses NVFP4 for the global attention layers.

Chapters
00:00 Beam’s hybrid attention and mixture of experts
00:48 Day-zero serving support in SGLang
02:06 Why a fixed KV-cache split wastes memory
03:10 Long-context capacity under load
05:00 Two ways to partition a layer
06:08 How the best option changes with load
07:22 Testing a mixed NVFP4 and FP8 KV cache
11:14 Moving per-block scales with the cache

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,810 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=6s)** Welcome. >> Thank you. Thank you so much. Hi everyone. I'm Kai from Reflection AI and today I'm going to talk about serving Reflection B with First, I'm going to talk about our model. It's actually a 51B model with a 23 And it has like basically 256 expert and eight active per token. And also it has hybrid attention. So basically nine global and 43 sliding window layer. So basically here we need to manage two type of So we actually worked for months on this B day zero support with

**[0:55](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=55s)** And we have a blog about it. So it basically covers four parts. The first is the model support. Here we want to make sure it runs correctly, especially on the reasoning template to call structure outputs. Also we are working on the serving features like and also unified memory which I will talk more and the And the optimization like we need to we need to where I will talk more. Beyond the GPU serving actually we have like and we have like and the

**[1:43](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=103s)** Since all this with We actually are hosting our first party API with in our production that serves 1.5 trillion daily probably with like So here's thing I want to highlight uh is about the unified memory. Uh so basically I talked about we need to maintain some uh for the global attention and the sliding window and there's a way uh you need to set a fixed ratio and the default split is about 0.8 which is high. Uh but it's hard to get that fixed ratio right because different traffic may need different sizes. For example uh when you

**[2:30](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=150s)** do mass uh it's more like 500 400 token in and the reasoning output will be like 4K out and for our like normal benchmark 8K 1K uh it's actually a little bit different. So the mass is like 53 and the benchmark uh the ratio here is like 28 and for real identity where you have a long prompt and a short like a two pole uh we are seeing around 9%. So having one fixed uh fixed ratio uh is not going to work because short contacts basically need a bigger uh share uh whereas a long one uh you only need to keep a little bit. Uh and here's the rescue which enable uh unified memory. Basically instead of maintaining uh three fixed pool uh now we have a shared

**[3:20](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=200s)** pool. Uh basically one buffer and the global will basically grow one side and the sliding window will grow in another side so they can use all the free uh things together. And we run some benchmark. Uh so here we can see there's like a default 0.8 split uh on the different context length per request. Uh we want to see how many max concurrency you can get. Uh the default one uh and the unified one uh is actually on the top. So basically the unified memory will automatically get the best performance. Even if you kind of tune it uh for short or for long, it doesn't matter because the unified will always get the free token if it has one.

**[4:09](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=249s)** Uh so either a replay where we kind of replay a 64 section, we are seeing like 73% lower median TTF. And then 58 lower on P90s. Also we see 8% increase on the cache rate hit. Basically here is that when you actually the global cache being more used, we will start to kind of T-count all sections so that we have to but unified memory basically will allow the new section still comes in. There's a blog that is actually posted on Wednesday and it's a fantastic blog. If you are interested in this

**[4:57](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=297s)** feature, please read. The second one I want to talk about is parallelism. So here we have two way of splitting TP and DEP. In the TP 4, if we have like 500 requests coming, the tension basically each CPU will get a quarter of this and then it will all reduce and then it will go back to the layer, but each is like a quarter kind of inside of each CPU then we do all reduce. But on the side, because we have this DEP attention, basically the request will kind of be split and then the tension will go and the will has all

**[5:45](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=345s)** so no communication is needed here. And then it will routed to the And even the you know different will control different part of so it will be routed to a different and then we will have a go to gather result back. Um so what we found is the DP once at the high load and TP four once at the low load. Here on the high load, we did some experiment and we saw under 500 concurrent requests basically just doing DP itself, we probably see the and if we do the DP and we are seeing the

**[6:35](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=395s)** and half of the gain actually comes from with the mega MOE where basically the mega MOE is kind of moving the kernel inside of the expert kernel, moving the tokens inside of the expert kernel so that the communication overlaps with the and this is the most gains of totally 29 %. However, in another case when you have a low load in a very extreme case you only have one request, DP is bad because it will leave the GPU idle so only one GPU is doing the work while the three is just watching it. So so it will actually drop the throughput to half. Um this

**[7:22](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=442s)** Okay, sorry. Yes, the third part I want to talk is about the mix this is actually a prototype that we worked on and it hasn't been upstreamed yet. So here we go back to the TB two. We have two B 300 and this is basically the minimum replica we can hold for a beam and where the KV headroom is the tallest. If you do probably like 7.5 million and we have two way of doing one is the mix and basically you do like nine global layer but on the sliding window. Another is like all NV four and the mix probably give you another 40% on this

**[8:11](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=491s)** running server and all for give you like uh 72 uh back here still we are doing the uh fixed split on 0.1 and the emails actually looks pretty much we see a noise um so we need to go to the KL divergence the logic drift so between run and run we saw even with BF16 there are some noise uh we saw like a 0.01 noise and FPA adds a little bit and the mix adds something and all NV four adds actually a lot of the uh logic drift here so here probably like a mix is pretty good it has both of the benefits without risking the accuracy that much

**[9:00](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=540s)** another thing is like what you want to offload the section into a KV store and that basically the mix under 500 K section the mix basically still was able to kind of preserve the half only use half of the KV cache it's required and so basically you have few bytes to store and then we did some experiment on a generic replay so here we just kind of replay the eject section and remember the eject section like it will needs to wait for like new user input or like two outputs so the cape cache had to step stay there and in this case like a FPA baseline it can

**[9:50](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=590s)** only host probably like 128 section before actually the the whole KV need to be kind of evacuate and whereas the NV4 we can have more headroom it can kind of replay 266 together. Another thing is the heavy stretch test. Um basically we are just sending uh the 128k token request and we noticed that it will be able to get more. And even it's saturated, like 96 is saturated, we saw a higher lower sorry lower TTF TTFT. That means less evaction. Um However people may say

**[10:38](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=638s)** people will use in production people actually use high cache so that instead of recompute you actually offload it. But still you know NVMe for because it's smaller it can save more section into your CPU memory and given how expensive the CPU memory is so that's a pretty good deal. And then also getting it back because it's smaller, it's faster, it helps on the communication especially when you don't have NVMe NVLink like PD fast node and also like RTX 6000 where you just don't have a NVLink. Um Yeah so this is kind of our prototype and we kind of want to upstream it. So it require a lot of changes.

**[11:26](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=686s)** Basically we want to bring the NVMe for KV as first citizen as much as the PA. So basically the high cache we need to change it and the PDD zack we have to transfer the scale buffer. Also the unified memory pool we just talked about we probably need a sub pool for NVMe for and sliding window right now it's not supported but I have a PR just now. Most importantly we have to do the fuse kernel. So all of our fuse kernel is on the FA or BFCC then the NVMe for itself will require a lot of kernels rewrite and some of them need to come from like flashing for on the Dflash verify and we are just working together here. Yeah So to wrap up basically I'm talking

**[12:16](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=736s)** about a unified memory that save you from fixed KV cache. And then we have the DVP and the Mega MOE. If you have a high load, uh, that's probably like a 29%. But if you have a low load, and TP4 is better. Yeah, so basically there are two recipes in the H C line cookbook you can talk you can look at. And the lastly is the prototype that we are trying to do, uh, so that we can have more KV without losing that much of accuracy. Um, but actually in the MV FP4 KV did not give you a throughput gain because MV FP4 is basically the store which when we actually do the computation in the attention, it will be dequant to FP8.

**[13:06](https://www.youtube.com/watch?v=4Av-ev3y_CM&t=786s)** But technically you can do MV FP4 compute, but it will be risky. So maybe we will test more with the Nvidia team. Um, yeah, overall I want to thank the H C line community, Nvidia team, and most importantly Radix team to host this wonderful event and have me on this talk. Thank you so much. [music]
