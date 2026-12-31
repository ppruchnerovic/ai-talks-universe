---
id: kK7mK4eDV6g
title: "Recent Advances in HiCache | Zhiqiang Xie | SGLang Summit 2026"
slug: recent-advances-in-hicache-zhiqiang-xie-sglang-summit-2026
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhiqiang Xie"]
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-08T17:41:29Z
video_id: kK7mK4eDV6g
url: https://www.youtube.com/watch?v=kK7mK4eDV6g
youtube_url: https://www.youtube.com/watch?v=kK7mK4eDV6g
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Recent Advances in HiCache | Zhiqiang Xie | SGLang Summit 2026

**Zhiqiang Xie**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=kK7mK4eDV6g) · [Conference site](https://www.lmsys.org/)

## Description

SGLang’s HiCache can reuse KV data across GPU memory, host memory, and storage. But when host memory is scarce, a second copy of data already on the GPU leaves very little room for useful entries. Meta’s Zhiqiang Xie explains a buffer mode that uses the host to stage transfers while storage holds the cache.

Xie compares hit rates under churn, explains why reads and writes have different priorities, and shows how the same hierarchy supports distributed serving and sparse attention.

Chapters
00:00 Why agent workloads change KV-cache demand
02:46 How HiCache indexes three memory tiers
03:58 When host memory stops being a large cache
06:16 Buffer mode and staging
07:14 Prioritizing reads over writes
09:38 Supporting different KV layouts
10:44 Comparing cache hits under churn
11:24 Distributed serving and prefix reuse
12:10 HiSparse and sparse attention

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,591 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=7s)** Okay. Okay, let's get started. Yeah, hi. Hi everyone. I'm I'm Chichang. I'm currently a research scientist at Meta. Like we work on we work on production production inference for language model like for our our recent models and other production release. So this talk is also on behalf of the SGL and high cache contributors, tens of tens of them if not if not a hundred. So we'll be covering some more of the say the the new the new some new features we introduced and and some some very very great work from the open source community. So this is yes, I believe this is the bathroom for for this talk. Like if not I can't I can't think of a bathroom as a decode for this for this topic. And so let's get started for Okay, first. So like it's it's very

**[0:57](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=57s)** easy to iterate like on this serving now is just a it's it just become much much more stable compared to we started this project two years ago. So right now right now I would say most of our most company we all have a key rate as a very very core metrics because it because it's because it's it's so important to latency, throughput, and overall cost. So here I just highlight two things like is the thing like we were like we care most about like in the in the past few years and since last year agent two of course now we are getting we are getting even more longer context, more aggressive caching use. So so priorly priorly some priorly here on the on the right side is the study from Mooncake. Like basically there's a very linear there's a very strong correlation on the larger capacity you

**[1:45](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=105s)** have basically the the higher cache rate you will be getting. And on the left side I I put a I put a view on the production. Say now there's another mass out here. So if we if you really want to get a get a very high key rate, there is also another is you can put less load. Say because the because you need you really need a longer retention to get a high cache rate. Uh in a lot of the case I see I see people if we want to get uh the hit rate, we need to we need to put less requests so we can reuse more. That way we don't violate our latency. So so therefore if we want to keep scaling, we just need to have uh have a way to retain the cache in a way. Uh so that's that's why now I believe just just every everybody is doing this hierarchical view of uh we need to have a host host DRAM and in recent release,

**[2:33](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=153s)** they have a very very aggressive basically tens of terabytes per GPU storage just to keep the KV cache for for uh I would say I believe it's around 30 hours for the KV cache retention. That is that is the that basically the motivation we build high cache. Like uh we started this project two years ago roughly uh and we released that uh we released that last summer and uh we built this in a using a very classic view of how do we how do we how do we keep the data in a hierarchical system. Say basically we have a GPU memory and then we have a larger CPU memory and then we have a we have a remote storage or local storage files. So that give us a classic view on say we have L1 L2 L3 just as CPU scene. Uh generally we have a we have a tiny tiny

**[3:21](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=201s)** L1 cache that is very fast and we have a we have a larger L2 that is a that that is a very capable and we have a very uh and we have a very large L3 just to uh to to keep the overall retention but still overall making it faster. That is uh that uh we built this uh two years ago and we started that point uh build a build a fast data plan and we build a control plan everything uh and we supported like a lot of uh backends. uh at that case we have supported in open source we have like seven seven mainstream backend used by in in the production. And we also had the paper published early this year on the overall findings. But but since since early this year we see some very different trends going on. So, for example, priorly, priorly we were building the system, uh the the classic view of hierarchical memory is

**[4:09](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=249s)** still very useful because for the for the Hopper for the Hopper grade generations, we know uh because for the GPU memory, most most of the memory we put it first, we have a we need we need to we need to accommodate for for the model weights, and then we have a we have a we have a decent amount of pool to put a GPU to put a KB cache on GPU. But uh and in that system, we normally still have still have say decent amount of host memory. In this case, in a H100 in a H100 A uh in a A GPU H100 system, we still have a terabytes host memory uh versus versus about like say 200 200 each 200 each GPU memory in aggregation. That is a very good that is very good amount of like a hierarchical hierarchical system we are building. But since still since early this year

**[4:56](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=296s)** like the Grace Hopper uh the the Blackwell is getting more and more popular uh and to accommodate for larger models, we are getting a much much a massive GPU memory. But the CPU memory doesn't really increase. So, in this case, in the in the Blackwell generation, we actually see the host memory tier to be to be roughly the same size of the of the of the device memory. So, that just mm is this kind of like very drastic change. We found our prior hierarchical view just doesn't really work well. Here I have a I have some datas to to motivate this because the reason is if we have the same if we have the same size L1, L2 uh and we are doing a lot of a lot of the cache policies, say if you if we are using the inclusive inclusive cache policy, we just we just make the we just make a duplication L on it. We

**[5:44](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=344s)** just make a duplication on L2. Uh that just make the overall capacity to be so small. And the other the other problem is uh even if we use other other other policies, say for if you use if we use write-back policy, there are some other implication on there there will be more synchronization blockings out there. So, this really keep us thinking like what should, what should the host memory do if it, if it's just as large as the, as a device memory, how can we, how can we make it, make a good use out of that? So, uh, since, since early this year we have been, we have been discussing and prototyping, iterating on the new, the new, the new mode of this high cache. We call it buffer mode. So, priorly we, we use, priorly like when we design the system, we, uh, we couple the host memory management into the memory, into

**[6:34](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=394s)** the, into the overall, uh, registry, we call it high registry. So, our, so the whole, so the host nodes they are all registered on the host, on the, on the tree, on the tree, basically a page table management as well. And, uh, with, since we, uh, with this new like a hardware, hardware platform, uh, we instead, we choose to, we choose to get rid of that part. So, right now the host memory, we just, we just want to use it as a runway instead of, instead of really caching, caching layer. We basically make the L2 cache, not a cache. We just make it a buffer, a runway, so the data can just flow in and flow out. That way we free the capacity we need, but we still get most of that, most of the benefit out of that. So, more, more specifically, here, uh, here you can see like, uh,

**[7:22](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=442s)** in, on the host DRAM now it just has two row. It does not have the host node anymore. It does not register, it does not register on the tree. Uh, we, we provision, say the host, right now the host DRAM, it can be very flexible, say, uh, regardless the system you have, the host DRAM you can provision this as, as small as a tens, tens of, tens of gigabytes, tens of gigabytes. Or if you are generous you have, you, you have, you do have that capacity, you can, you can do hundreds of gigabytes. We provision the right name, the right lane based on the, based on the, based on the memory bandwidths we have because the, because the right lane only fill up like as the bandwidth. Like if we have higher bandwidth, we can, sometimes we can use, uh, we can use smaller right lane. And but this right lane is, it only requires tens of gigabytes to get a, because it's just a streaming, it's just a streaming buffer.

**[8:10](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=490s)** On the on the other side, on the relay, we can be uh we can we can put we can put as much as uh like as much as you want, as much as you have to which basically serve as a staging buffer. Uh if the if the request coming from the storage here, we put we put and stage that on the host memory. And uh this can you can provision this based on the uh based on the queue you have in the system. The longer the queue the longer the queue the more you want to prefetch a staging that you can provision more, but it works just as well even you if you have a smaller if you have a small size of small amount of size. So this really give us this really give us a very uh we this really give us a a capacity of uh just get rid of the the original capacity need. Originally we recommended L2 to be two at least two times larger than the than than the L1 than the DRAM

**[8:58](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=538s)** DRAM DRAM KB cache pool. But right now you can you can put a you can put a whatever size you you need in in this regard. And also uh benefit a benefit of this is we also get rid of very complicated uh memory management. There's no lock right now. Nowadays there's no locking, there's no synchronization on the host memory pool. It become much more it become much more flexible. So we uh we also they also get the same size. We rework the whole scheduling policy as well. Right now it support it support a more aggressive refresh uh re uh re-refreshing and uh to be validated on a lot of like offline offline serving benchmark it gets really well. Um also the we also we also propose some new uh memory layer like the KB cache layout for the prefetching because now

**[9:46](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=586s)** because now the host memory is a runway. So we can allocate manage that and this because and we get rid of the synchronization needs. So right now it's a very composable for new layout. We uh basically like right now if you have a full attention models and now you want to support the a sliding window and now you want to support member like there are some models really have combination of them all. But someday you have a new model coming, you want you need needs to support a new memory layout your KB cache. We tested it out is really is really easy with the with the new with the latest KB cache layout. You just you just ask clouds to add a new memory layout to to work in the code. Just one day just one day you can get a new memory layout get in and you can start benchmarking and you get the same you get the same caching rate. So this is I I would say this is the manufacture of the the the easy the easy

**[10:35](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=635s)** the easy the easiness on the customization of the of the current KB cache KB cache layout for the latest So this is just a micro benchmark I used to support the point. So on the on the low loads like we the original cache mode works works works works fine especially if you if the retention is not terrible we can use write back mode. So that is that makes that give us a exclusive cache. By exclusive cache we get a higher capacity. But but on the pressure the cache mode will just fail because the because we don't we just don't have the leeway on the host memory to get to get the data to write the data. For example if the host memory got all contracted in the loading side or the writing side it will just it will just block any future cache reuse.

**[11:25](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=685s)** Yeah and at the at the end of the talk I want to speak a little bit like on the these are the these are mostly from the open source community. They work on they work they have they have done some really good job on supporting high cache to in a larger in more diverse department setting. For example context and pipeline They are we have a we have a blog talking talking more in greater details about how that how they how they working together to support or different more flexible deployment at larger scale. And we have we have we have more we have we have we have other fancy stuff on say support all kinds of and the PD in PD education style how do we how do we make good use of the decoding decoding the memory on the decoding side. And at the end I want to just just

**[12:14](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=734s)** briefly mention about high sparse. This is another endeavor. We we want to utilize the host memory for the new for the emerging KV cache, for example the sparse attention. So right now we can for for a typical sparse attention model we can really deploy something like a on the preview side you can deploy high high cache and on the typical side you deploy high sparse so you can so you really get the best of both worlds. And yeah at the end like just a few takeaways and I really want to say this is this is really a community effort like it's pushing pushing pushing this to to the to the production scale and we are being we are being using this in our in our internal production and we get a we we we basically get the ideal cache rate we always want. So yeah and I think that's it for the for the for the talk today.

**[13:02](https://www.youtube.com/watch?v=kK7mK4eDV6g&t=782s)** Thank you. [applause]
