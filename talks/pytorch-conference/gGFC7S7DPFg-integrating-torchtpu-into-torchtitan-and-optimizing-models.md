---
id: gGFC7S7DPFg
title: "Integrating TorchTPU into TorchTitan and Optimizing Models... - Aleksey Vlasenko & Will Constable"
slug: integrating-torchtpu-into-torchtitan-and-optimizing-models
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Aleksey Vlasenko", "Will Constable"]
channel: "PyTorch Foundation"
duration_min: 13
published_at: 2026-11-12T15:43:41Z
video_id: gGFC7S7DPFg
url: https://www.youtube.com/watch?v=gGFC7S7DPFg
youtube_url: https://www.youtube.com/watch?v=gGFC7S7DPFg
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Integrating TorchTPU into TorchTitan and Optimizing Models... - Aleksey Vlasenko & Will Constable

**Aleksey Vlasenko, Will Constable**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=gGFC7S7DPFg) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Integrating TorchTPU into TorchTitan and Optimizing Models for TPUs - Aleksey Vlasenko & Will Constable

Describe the process team took to add TorchTPU support into TorchTitan and optimizing select models to run on TPU.
We'll also demonstrate performance of the models on TPU and how that compares to GPU performance.

## Transcript

*2,010 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=0s)** All right. Uh, hey everybody. My name is Will and I work on PyTorch at Meta and I'm here today with Alexi from Google. And I've had the pleasure of working with Alexi and his team over the last few months enabling Torch Titan on TPU. So I want to share our story. Uh, starting with why we started, why we use Torch TP, why we use Torch Titan in the beginning and uh, what we built and then how we optimize models and Alexi is going to talk a little bit about the performance and scaling results and a few other goodies. So Torch Titan is a reference training platform in PyTorch. The models are implemented in pure PyTorch ops. This makes it very easy to actually retarget it from CUDA to another platform. Uh it's also compiler friendly and the config system in Torch Titan makes it really easy to replace any module

**[0:48](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=48s)** practically anything in the entire stack with a device specific implementation if you want to or even a different implementation for one model or one recipe and not another. Simple FSDP is also an important part of Torch Titan that makes it easy to trace collectives into a graph and that's important on XLA because XLA expects uh collectives to be in the same graph as compute so it can do scheduling. There's also a graph trainer framework. I don't know if you heard the talks earlier in the day, but the graph trainer framework lets you capture a full trainep graph and uh optionally even an optimizer graph can be included and you can do more optimizations at that graph and then lower it to XLA. So what do we build? We started off with a fork of Torch Titan that lets us move faster also while Torch Titan is making

**[1:37](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=97s)** a lot of changes upstream. We can stay insulated from those. And we built extensions on top of Torch Titan's existing extension points. For example, we built the TPU grouped experts, which is ane layer with optimized routing and dispatch uh and combine operations for TPU as well as a palace fused W1 W3 GMM. We also integrated tokamax splash attention uh for best performance uh for attention. And we have a palace uh fused linear and cross entropy loss layer. For parallelism, we use simple FSDP. We also take advantage of torch TPU's uh topology aware device mesh builder which creates process groups with awareness of the way that the ranks uh are sorted in

**[2:27](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=147s)** terms of the Taurus topology. So you can actually create proper rings that are fast and this makes the collectives two to four times faster in practice. So definitely use it. We support both the standard torch titan trainer and also the torch uh torch titan graph trainer. The torch titan trainer works really well and gets great performance as long as you use simple fstp and optionally torch compile. The graph trainer also lets us capture a full trainep graph and do other optimizations. Um, it supports using XLA's layer scan. So, we can reroll all of the layers into a layer loop and stable HLO while loop. Uh, helps resolve compile time for large models. We also have a graph splitter that lets you take the full the full trainep graph and cut

**[3:15](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=195s)** it into chunk by chunk uh a few layers per chunk or one layer per chunk again to make the compilation more efficient. And we provide configs for all the different models we optimized. We built endto-end training demos with good loss curves uh and good performance for a variety of models uh on different scales. And Alexi is going to talk more about that in a minute. [snorts] Here's how we optimize the models. Uh the first step, I think the most important step is to get a good loss curve baseline. Since some of these optimizations would change numeric or change reduction order, you want to make sure that the optimizations didn't break something. So fit your batch size, use full activation checkpointing if needed. Uh even CPU offloading which is pretty fast on TPU. Uh then start to tune your kernels. Uh Tokamax provides a great uh splash attention kernel and uh other GMM

**[4:05](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=245s)** kernels, but these can still be tuned for your model's tile sizes. PyTorch operations may not always lower optimally, so you should look at your profile traces to find any extra transposes or copies and make sure those are removed. Uh if you've got extra HBM then take advantage of it. Cash it in for more throughput. Use selective activation checkpointing. Uh find operations that are expensive to recomputee and instead of recomputing them, just save them. And then tune XLA flags. There's a lot of XLA flags. I won't list them all here, but you can look at our recipes to see which ones might be important and control things like uh how the FSTP collectives are overlapped uh and device kernel performance, VM prefetching, things like that. So, with that, I want to hand it off to Alexi to talk about what the performance results

**[4:53](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=293s)** are and some scaling results. >> Okay, awesome. Thank you. uh to validate the that the torch titan works works well works efficiently and to walk you through about one of our stories here is a case study we did for flux model flux is a diffusion model is 12 billion parameter models uh it's one of the first models that we optimized and we documented our journey in great details so here I would want to present it. Uh so first uh one of the selling points of torch in the first place is that uh you can run your model unmodified or mostly

**[5:44](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=344s)** unmodified and uh the model will will work using eager mode. So it won't be fast but it will run and that's what we establish as a baseline. So we uh run model mostly unmodified uh on eager mode with FSDP2. So the next step u is enabling different fuse. If you heard previous talk defer fuse is u uh functionality enabling to to GPU that you can enable by some flip and it will automatically combine some of the ops in a bigger groups that are executed uh in XLA as a chunks and it will be more efficient. So we had like 15% improvement and improvement varies from model to model. for some models it might be bigger.

**[6:33](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=393s)** [snorts] So the next improvement is like when you switch from FSDP2 that's not very compile friendly to simple FSDP that is designed to be compile friendly. So and that gives you like pretty significant boost and uh on top of that uh you can enable custom splash attention kernel. So in torch titan the way we integrated just like a flag flip uh out of the box uh torch tpu provides uh splash attention sdpa uh but if you switch it to more efficient tokamax kernel you can also do tile um uh size tuning that gives you additional boost over what you have out of the box. Uh you can also enable torch compile

**[7:20](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=440s)** blockwise and uh based on compile optimization you you can do uh tweak and do some small rewrites uh when you inspect your graph to get better speed. So and with that like we were able to do four times better than the baseline. So the next question is like does it scale? Uh so TPU's main uh advantage is that uh they built for scale. So each TPU is connected to all of its neighbors in three dimensions through very fast uh ICI network and it makes algorithms like FSDP very efficient. And here like the scaling we are displaying here is done

**[8:10](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=490s)** through simple FSDP. Uh we did two very different three very different models with different architecture. Muse Glimmer is a uh modern LLM like it's a deep dense LLM. Uh Llama 405B it's a uh large dense LLM and Quen 235B. So, and yeah, I think Quen is the most interesting use case here because like we did an extensive study for it like we run it from 64 chips up to 8,000 chips. Yes, the the small nuance here is that uh since you're running FSDP your uh per uh device batch size stays fixed and you you as you add more chips so your global

**[8:59](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=539s)** batch size grows larger and at some point it doesn't efficient or effective to train your model using this regime. With this experiment, we were able to validate that the framework holds and it can scale up to like 8,000 chips. That's the largest that we validated. We also uh besides Tosh Titan, we're also building integration with world and to titan trainer is a uh one of the world's building blocks along with VM sampler that VMTPU was announced earlier today. Pre orchestrator also works with TPU and TPU weight sync is a specialized component that can move weights very efficiently. Yeah. And to summarize that uh Tosh

**[9:49](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=589s)** Titan is uh where Tosh TPU proves that uh it's capable to run large scale production uh uh uh model training on the models that are ideatic uh PyTorch models without modification from single host to multipod and uh the way you can adopt it like it's it's a reference implementation you can use it in few different ways. So we provide out of the box recipes with tune flux and performance you can expect. So you can just like run that. So if the model that you want to run is not there, we also have highend phase transformers back end. I tested 500 models uh that work and uh they not just work, we also

**[10:40](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=640s)** provide uh out of the box optimizations. So you won't get as performant as uh this onboarded model, but it's still going to be good. And we also have model on boarding skill. So you can on board your model. Yeah. And we out of time. You can see our road map. Uh so uh productionization, bigger, better model, new hardware, uh new levels of parallelism. Uh yeah, and that's it. Thank you. [applause] Okay. Questions? Yeah, just >> uh like for

**[11:34](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=694s)** >> Yeah. Uh curious about the optimizer that you guys used for the training examples. I also saw HSTP for the quen 3 model. Uh just curious on like if all of the collective like examples that you guys have is are on the GitHub that you're linking to. So optim optimizer wise we are still using Adam W but one of optimizations is that uh like it's compilable. So you you can uh compile it as part of the graph or you can compile it just as a block. So regarding HSDP that's a function of u uh like TPU to titan what it means that some of the examples so up to 1,000 chips we run pure FSDP and it was one slice and for all 10,000 chips like we

**[12:23](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=743s)** run HSDP meaning that like it's uh chunks of 10,000 chips slices that are like interconnected using ICI and between them they're talking between using DCM which is like networking. So >> awesome. Thank you. Uh yeah, sorry one question unless someone else has to go. I just I'm curious. Are there explanations on the like the GitHub that you guys are linking to for these recipes? >> Uh it's just recipe with flax and no explanation. Uh yeah, feel free to reach out. I'm not sure like what kind of Yeah, I think the biggest question is XLA flux. It's a >> okay >> it's a known issue. Yeah, we will try to figure out what we can do. >> Did you ever experience with muan or

**[13:11](https://www.youtube.com/watch?v=gGFC7S7DPFg&t=791s)** experiment with muan? Uh >> not on to titan but for customer we built an optimized version and we will add muon to to titan. >> Thank you.
