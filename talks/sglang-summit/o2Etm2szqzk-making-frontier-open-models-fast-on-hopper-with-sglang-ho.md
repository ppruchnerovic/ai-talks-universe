---
id: o2Etm2szqzk
title: "Making Frontier Open Models Fast on Hopper with SGLang | Ho-Ren (Jack) Chuang | SGLang Summit 2026"
slug: making-frontier-open-models-fast-on-hopper-with-sglang-ho
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-10T22:31:12Z
video_id: o2Etm2szqzk
url: https://www.youtube.com/watch?v=o2Etm2szqzk
youtube_url: https://www.youtube.com/watch?v=o2Etm2szqzk
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Making Frontier Open Models Fast on Hopper with SGLang | Ho-Ren (Jack) Chuang | SGLang Summit 2026

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=o2Etm2szqzk) · [Conference site](https://www.lmsys.org/)

## Description

For teams already serving on Hopper, a new model often arrives with its fastest kernels tuned for a newer GPU. Ho-Ren (Jack) Chuang explains how ByteDance approached that gap in SGLang. He follows a request through separate prefill and decode pools, shows where cached prefixes avoid work, and describes how elastic expert parallelism helps a serving fleet keep running after a GPU failure.

Chapters
00:00 Serving open models on Hopper
01:35 Why Hopper remains in service
03:09 Where new-model support falls behind
05:04 Splitting prefill and decode
07:31 Reusing cached prefixes
10:15 Speeding up the prefill work that remains
12:15 Reducing bandwidth pressure during decode
13:44 Keeping service available after a GPU fails

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,492 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=o2Etm2szqzk&t=6s)** I'll share with uh making the frontier open model and fast and on Hopper with Um let me just double check the slides. Okay cool. So uh today I will walk through the our scenario and then challenges and then what we did. And in conclusion Thanks. In conclusion I will give a like a summary if we have time. Yeah. So our scenario target users are like you know public cloud, private cloud users and then they tend to like self deploy their open models.

**[0:54](https://www.youtube.com/watch?v=o2Etm2szqzk&t=54s)** Uh and why self deploy right? So because some of the users they want to keep their data and also they want to optimize for their workload and you know it's it's all about like you know the the money they can save right? And it's always like you know which means the response time is actually very response time is actually very important. So with the you know self deploy and then also the online serving uh our goal is to actually meet their SLA including like you know TTFT, you know TPOT and then throughput. [snorts] And then we uh while helping them right we also contribute back to you know to the to the community. And and Hopper is still actually very very variable because we all know that you know black whales are also out and then but the Hopper is

**[1:42](https://www.youtube.com/watch?v=o2Etm2szqzk&t=102s)** also still full. Uh I mean it's actually is it's being occupied right? So the compute is actually very scarce and the new capacity takes years to come right and you know fabs taking power those kind of things. And Hopper's price only went up not went down. And we have seen you know, the longer GPU life cycles as well. For example, you can see A100 is still like working, right? Even after 60 years. And Hopper's contract has been like extended to like 2029 as well. So so Hopper will stay, but the new models will, you know, keep arriving. So what we are doing is basically we want to make sure the software can make like the new models still run very fast. Yeah. But the Hopper has its own

**[2:29](https://www.youtube.com/watch?v=o2Etm2szqzk&t=149s)** challenges, right? Oh, by the way, today's talk is going to just, you know, take the Hopper as a example. So this should be applied like the the lesson that we learned or the trend that we we are seeing is probably actually very general for like different architectures as well. So we all know that Hopper is slower than like a B200, right? Like, you know, by like 2.4 2.5 in terms of the compute power or like the memory bandwidth. So again, we want to actually provide the like online inference with the with this kind of the meeting hardware. That means that we need to apply a lot of very aggressive optimizations. And this works for any GPUs. Yeah. And [snorts] there is also that that's a hardware hardware challenges, right? So for software, we have also seen nowadays the

**[3:18](https://www.youtube.com/watch?v=o2Etm2szqzk&t=198s)** new models have like day zero support, right? But low things are actually for many for like latest version of the GPUs. So our our GPUs are different from theirs, right? So we still need to make sure everything can be run on our existing hardwares. So what we are doing is actually we we try to bridge this kind of gap. And this gap means actually the speed up. So for example, the gaps are like some features just cannot run on on on Hopper, for example. And then or it could be like vulnerable, but it's quite and slow. And sometimes it's just like not runnable. It doesn't support it all because of the hardware limit. For example, Hopper doesn't have the AP 4 tensor, we all know. And uh as mentioned earlier, we try to uh apply a lot of optimizations on the on

**[4:06](https://www.youtube.com/watch?v=o2Etm2szqzk&t=246s)** the on GPU, right? So, sometimes things break. So, one feature could be working, but if you put everything together and then try to extract it try to like uh press it, right? To to the to get the maximum throughput, sometimes you just break stuff. So, our goal is to actually find this the the SOTA and then uh you know, while finding it, we need to fix a lot of bugs or things and then and then we will just upstream back to the community. Yeah. So, this is actually what we did. So, we uh we have actually been contributing uh to the HSN uh since uh since 2025 and then we had uh like more than 120 uh um uh PRs actually in the community and then these are from like

**[4:54](https://www.youtube.com/watch?v=o2Etm2szqzk&t=294s)** 15 people. And I I I actually uh categorized them into like these areas and then I will be going through most of the areas today. So, the first thing is the PD disaggregation. So, uh why PD disaggregation, right? So, uh another trend that I found is like uh nowadays the the the prompt context is actually pretty long. So, the prefill can only delay the decode. And another thing is that um the the prefill and decode their parallelism is actually very different. And actually for different new models, right? It's also different like parallelism you need to turn on like prefill or decode. It's not always the same. Or this one you need to turn on PP, this one you don't. This is is is actually very different. It depends on the models. For example, uh

**[5:42](https://www.youtube.com/watch?v=o2Etm2szqzk&t=342s)** on the prefill side, the context parallel CP or uh pipeline parallel PP plus the chunk prefill, it can actually reduce the TDFT. And then on the decode side, right? So, you have the PA, you have YDP, and you don't want to turn on the PP in this case. And then they are actually very beneficial for the uh TPOT. And in between, you have the uh state transfer. And there is also another trend. So nowadays the new models it's not only about the transferring the KV cache. You also need to transfer other datas with it. Otherwise we will break things. So I can give you one example. So one case study was like we we once actually used we we once actually turned on the PP

**[6:33](https://www.youtube.com/watch?v=o2Etm2szqzk&t=393s)** with the with the PDD segregation and then because in order to make sure the state that I mentioned right working you know make sure it it correctly works and then we need to make both parallelization the same and which will damage the performance. So what so that's the reason why we just send a page and then fix it right. So so after the after the patch you can turn on like different parallelism on different nodes and then you so for sure you can get the speed up right. So in in our case we see like you know 38% of the preview throughput gain in our case. And and we also have other case like we we try to turn on like as many as possible right. We do PD, we do speculative decoding, we

**[7:21](https://www.youtube.com/watch?v=o2Etm2szqzk&t=441s)** do PP and then the the model he enabled and then the more the more problems that we see. So that's kind of also the lesson that we learned. Yeah. And so let's also talk about the preview. So we all know preview is compute bound. So what's the best? It's this just don't compute. So no computation is always the fastest even faster than any the fastest kernels in the world. So and also another trend is the long context right. So the system prompts you know and multi-turn you know multi-turn histories those are actually highly likely it can hit the a prefix cache. So that's the reason why we use the high cache and while using it we will find like you know problems or you know opportunities right. So we we try to also improve that. [snorts] So uh but the the the thing that we found

**[8:10](https://www.youtube.com/watch?v=o2Etm2szqzk&t=490s)** was like uh so the hard part is actually when restoring. As I mentioned, uh nowadays the newer models they actually come with the the KVP cache they actually come with like different states. So, when you restore the states you need to be be careful and then things may not be you know supported so at the very beginning. And so let me give you one example like the preview right we uh we we we usually actually uh turn on the you know CP the context parallelism. And then uh we have a case where uh you when when you turn on the CP and then you know the the the CP requires you to uh restore the data actually on the same GPU and then the same split. Otherwise it it wouldn't work. So, that that's kind of the um

**[8:57](https://www.youtube.com/watch?v=o2Etm2szqzk&t=537s)** the the thing that we need to actually take care of. And yeah and not not only that right? So, for example uh there is also one uh like uh uh example like uh we do we do we do PP and then uh we do PP and then the the for example when you actually switch between the stage even if you hit or you don't hit the the the cache you still need to go through the synchronization processes. And then we actually found that the the synchronization for you know from step to step is like you know two uh synchronizations. And then we found it's actually very costly. So, we also send a PR and then fixing that

**[9:45](https://www.youtube.com/watch?v=o2Etm2szqzk&t=585s)** by just merging it into one. And then that actually give us like the input throughput by like uh 37 percentage. Yeah and that's actually not a kernel problem. That's a that's a scheduler problem. It's nothing to do with the kernel meaning that when you debug it right when you use the kernel provider those kind of things it cannot find this problem. So, that reflects it to the thing that I mentioned. So, sometimes things just wrong but it it's it run silently and then but performance is slow, you don't know, right? And so how about the part that we cannot afford it, right? So we still need to compute. So when it comes to the computation, we try our best to like do the use the lowest precision on the on the on the chip. So in take the example is is right? So we we try to quant everything like from the weight to KV and then also

**[10:35](https://www.youtube.com/watch?v=o2Etm2szqzk&t=635s)** attention. So so we actually actually I designed a MLA MLA sparse attention for prefill and which is for and then we can see theoretically, you know, from BF16 to the the the peak gain is actually 2x, right? But in the reality, here is the example. So we we actually apply this kernel throughout many like very different kinds of models from like deep seek V I believe 3.2 to nowadays GLM like 5.3 flash. And then the latest data is like for 5.3 flash, we can see the up to like 1.7 to speed up per per layer.

**[11:25](https://www.youtube.com/watch?v=o2Etm2szqzk&t=685s)** Yeah. And and yeah, prefill we we also want to try to [snorts] do you know, you know, chunk prefill those kind of optimization that I mentioned earlier in the PDD segregation. And another case study is that we also auto tune the the size with different kernel configurations and then in the in the prefill phase. And these also gives us like, you know, up to up to 58 like a performance improvement as well. Yeah so and again, this is another case where if you it just it just works fine, but you you never know there are other optimizations opportunities. And the code, so I'll

**[12:15](https://www.youtube.com/watch?v=o2Etm2szqzk&t=735s)** speak a little bit. The code, the most important thing is DPA and then YEP and the quant again. And and also MTP. MTP MTP is that you can put several tokens right and it's it helps the TPLT. And then for DPA, YEP, low quant, all those things are just very similar. So it helps the memory bandwidth and then it also gives you more storage. And storage means that means what? Means the throughput as well. And the case studies here are also like we we have seen also so for the for the drafter cap. So it gives us like 2.4 X. This one is on the MTP. And [snorts] yeah. Right. So we noticed that the on MTP

**[13:04](https://www.youtube.com/watch?v=o2Etm2szqzk&t=784s)** with the default configuration, there is a hardcoded value. So which is basically changing making it more reasonable for other models as well because one constant value cannot work for all the models. And then the model that we are using is definitely not not the one that I love. So we we can like 2.4 X. And then another case study is like the AX. This is because the the D Spark, once they actually do the verifier, they they allocate one one million size buffer and then when they calculate the score, they didn't consider the the pump. They just actually you know, calculate from the beginning to the end. So it's a waste of time, right? So it gives a lot of benefit [snorts] improvement. The last one is the elastic EP. And for this one, the idea is actually By the way, this is a joint work from Tsinghua University and the

**[13:51](https://www.youtube.com/watch?v=o2Etm2szqzk&t=831s)** Mooncake and Nvidia. And this one, so previously before this when a node is actually, you know, it's down, when a GPU is down and then you need to restart all the instance and then you have no choice. But after having this, things becomes more reasonable. So you can actually still you know, the the system can still running. The the serving engine can still running. And then we will bring this on the fly. And then I don't have time to actually talk about the techniques behind, but if you are interested in the actual PRs, you can connect. Yeah. All right. And these are the lessons that we learned the trend that I mentioned. So I think I believe I covered all of them. I just have a quick summary right here. And then again, I want to thank all the contribution from like these 15 people. This is not just my work. Yeah.

**[14:39](https://www.youtube.com/watch?v=o2Etm2szqzk&t=879s)** And a special thanks to help me to put all the things together as well. And yeah, so my name is Jack and then I'm happy to collab. So you can just feel free to connect. And then I want to thank everyone for like coming and then for listening. And also thanks to the SCN community, maintainers, developers, users. And let's make the open source AI infra fast together. Yeah, thank you.
