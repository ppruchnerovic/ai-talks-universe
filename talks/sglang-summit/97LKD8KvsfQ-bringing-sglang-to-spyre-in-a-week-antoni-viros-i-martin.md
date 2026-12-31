---
id: 97LKD8KvsfQ
title: "Bringing SGLang to Spyre in a Week | Antoni Viros i Martin | SGLang Summit 2026"
slug: bringing-sglang-to-spyre-in-a-week-antoni-viros-i-martin
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 12
published_at: 2026-12-09T18:34:28Z
video_id: 97LKD8KvsfQ
url: https://www.youtube.com/watch?v=97LKD8KvsfQ
youtube_url: https://www.youtube.com/watch?v=97LKD8KvsfQ
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Bringing SGLang to Spyre in a Week | Antoni Viros i Martin | SGLang Summit 2026

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=97LKD8KvsfQ) · [Conference site](https://www.lmsys.org/)

## Description

How did two developers bring SGLang to IBM’s Spyre accelerator in under a week? Antoni Viros i Martin of IBM Research follows the work from an existing PyTorch backend to the first serving benchmarks. Coding agents adapted the attention implementation and ran tests while the team worked out which SGLang interfaces needed changes.

He shows what the port reused, where CUDA assumptions got in the way, and how Granite and Gemma compared with the existing production path.

Chapters
00:00 Porting SGLang to IBM Spyre
01:24 How Spyre appears to PyTorch
03:56 Earlier work with coding agents
04:46 Connecting the Spyre backend to SGLang
06:10 Reusing attention and shape handling
07:26 Compatibility patches and device registration
08:52 Granite and Gemma benchmark results

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,119 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=8s)** Hello everyone. Thanks for coming. I'm Anthony. I'm a staff scientist at IBM Research. My work is mostly on the Spy accelerator, which is chip that we have in developing similar to like, you know, J new from AWS or like TPUs from Google. Okay. This is better? Okay. Yeah. But yes, so today I'm going to be talking about how we brought S Lang support to Spire in essentially a week. You will see that most of the work was actually not done by me. It was done by my colleagues Gal and Itai who couldn't make it here today, but they asked me to present anyways. So here I am. I can [clears throat] answer any questions so I know what the code is and how it works. So a little bit of the contents for

**[0:55](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=55s)** today. First, I'm going to speak about what Spire is, how we support PyTorch in Spire, and how we have used AI previously to like enable models for like the last year essentially. [snorts] Then I'm going to talk about how we actually deployed the S Lang plugin. Then I'm going to speak a little bit about where humans were still needed, which, you know, I would like to say like this was 100% AI, but there was still like some human intervention. And of course, I'm going to show some results at the end. So where do we start? Well, we start with the Spire chip. So it's a AI accelerator based on a data flow architecture. That means it's more similar to a GPU than it is to like a GPU. It currently has like 128 GB of DDR memory on our current version. The new one is

**[1:43](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=103s)** going to have like 96 GB of HBM instead. And, you know, it essentially has a matrix compute chip inside it so you can like do like fast matmuls in FP16 and FP8. And also we have S Ram on each core of the of the chip, which means that you get to like essentially control your cache as a as a developer instead of like trusting that the compiler will do the right thing like with an NVIDIA chip for example. Um on the PyTorch side, we have Torch Spire, which is our PyTorch implementation of the Spire runtime. Essentially, it is a two two-folded like dragon. Like on one side, you have the runtime for Spire. So like, you know, how to initialize the card, how to like allocate tensors,

**[2:31](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=151s)** how to like deal with the memory in general, how to move data from the you know, your CPU which could be like x86 or like Power PC or like SD 90X which is like the mainframes, right? To like how like you know, everything else. And then of course, we also have the compiler itself, which unlike other hardware providers like Google or AWS, it's actually based on inductor and not on Triton. So instead of like integrating at the FX graph level, we integrate a little a little deeper on the what we call the loop level. Yeah, I can explain more about that later. I don't have the time for that today. But essentially, the way we wrote the SG line implementation is that we have a lot of code that we already run in production for like you know, other inference providers. And we have a lot of like kernels coded in

**[3:20](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=200s)** PyTorch. And that does also a instinct way of like how we actually code kernels for Spire. Like we used to have our own language for that, but then we realized something like Killion would be a lot better to actually like kernels for our device. So we have Killion Lite and language that is basically just PyTorch with some extra like operations that you can basically write kernels and like they compile to the most efficient kernel you can get on the device. And we have agents just with all this code read the SD line plugin interfaces and just write the what we call SG line Spire which is like our SG line plugin. So before I go into details on that, I'm going to mention a a bit about how we have used agents before on Inspire. So, the main thing we have used it for before this is that we said when we

**[4:08](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=248s)** started the Torch Fire project, we said we want to be running the top 10,000 encoders and the top 10,000 decoders in Hugging Face like by number of downloads by the end of the year. So, I have this plot here which is only up to September. They just told me yesterday we actually got the 20,000 like on Monday, but I couldn't update the slides anymore. But essentially like this keeps going up until we actually basically have hit the 10,000 more supported models for both encoders and decoders. And of course, this is very helpful to like work as a reference for XLA implementations and get them running on Spider as well. So, yeah, pretty much we have this and then how we actually use this for like XLA

**[4:55](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=295s)** implementations. So, pretty much we have the XLA code on one side. So, we have you know the RIX cache, prefix caching, scheduler and everything that's all untouched. We we don't have to touch anything there. The only thing that we need to touch is how to register the platform. So, how we register like you know teach XLA how to allocate tensors on Inspire, how attention it's run on Inspire because for better or worse Mad Mols on Inspire do not expect the same layouts for tensors that like GPUs expect. So, we need to like basically transpose a bunch of things that you would not need to do in GPUs and that means a lot of logic needs to change in some places. We also need to change how the KV cache is stored again to do the same Mad Mols requirements. And finally

**[5:43](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=343s)** the way to dispatch operators is also a little different. We don't have CUDA graphs, we don't have a bunch of these things that usually like use on all like XLA implementations. So, we have to like change a little bit how that works, right? And of course, all this coding XLA Inspire has to use the Torch Fire as I mentioned for like tensor allocation, Torch compile, how to like actually specify this special layout I was mentioning on the on the and everything else. Now, what actually got reused. So, we got attention, which we already hard coded for VLLM and like other inference engines. And we just essentially copy pasted it or like the agents I guess copy pasted it. It's basically like one to one code reuse, which is very nice. Save hours of

**[6:32](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=392s)** time of course. For the KV cache, we reuse like you know PyTorch allocation that was already on SGLang, but well just changing the layouts like you know same shapes essentially but the the logical shapes are the same. When you actually like store those things in the device, they're a little different but again doesn't change how the code actually runs. We also had kernels for RMS Norm, totally embeddings, linear layers, MOE, everything. We also reused those one to one. There was no change there, pretty simple. And the nice thing about SGLang is that we get all the prefix caching for free essentially. And that is also unchanged so we just use the And all in all it's about 1,500 lines of code total. Just you know

**[7:20](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=440s)** pretty simple. That's what that's why it only took like two people, a swarm of agents in one week to do this. All right, so now onto the what the humans had to do, right? So, there's four things that humans still need to play a part on like think for things that the agents couldn't do by themselves. There was like two patches to remove some code dependencies. I'm not sure exactly what they were. I mean something guys probably have to do with like code graphs and something like that but we have a blog post at the end which you can check where the actual patches are. And then we also had to add patches to register the spider device and like how you can actually run you know SGLang like other inference engines assumes you can run everything on your device. And sadly the current spider chip does not run some integer math

**[8:08](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=488s)** on the device. So we had to like change some things to make sure that we can run some of the integer math on the CPU, bring it back to like the device and then like makes sure everything syncs together correctly. And then uh another thing that another limitation that we have is that up until like two days ago, TorchSpire did not support dynamic shapes for compilation. Uh as of two days ago, we actually do and I didn't again, I didn't know that when I wrote the slides, so I couldn't actually put it here. But we had to like do a lot of uh as some extra logic to like bucket attention and make sure that things are tied to the right shapes and everything to make sure that everything runs. Again, this is no longer a problem starting this week. Uh we already have support for dynamic shapes and I think the PR for SGLang Spire is already up, so hopefully it will be merged uh pretty soon. All right, so as far as results, um essentially the the main result here is

**[8:58](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=538s)** that we achieve parity for the two models we tried to get running. So that's Granite uh 8 billion and Gemma 26B, which is the MOE model. Um we essentially got them at the same latency as BLM uh pretty much again in just a week. And then we also compared that to like the HF like the hugging face model implementation and we got like about 3.6 x throughput on, you know, just reusing most of the kernels we already had for everything and just using the SGLang interfaces. So in general, what this shows is that um AI agents work pretty well um if you have a lot of code that you can just use to teach them uh and like you know, just tell them, okay, this is your new API, this is all the code we already have, get it together, fix it

**[9:47](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=587s)** up. You know, this is something that for other inference providers took us like months to do. With SGLang, the interfaces are cleaned off that in a week everything was pretty much done. Um again, uh future work, dynamic shapes, as I was saying, it's just merged. So hopefully by next week the PR in SGLang Spire is merged as well and we have that working as well. And something that's going to take a little longer is we are also adding support for Triton kernels in TorchSpire. Uh I think it's planned for like three to six months from now to be working. Um so that's going to take a little longer, but the idea is that we can reuse all the Triton kernels already in SG Lang or like you know they were that was we were just saying to the uh hugging face kernels team people. So there's a lot a lot of kernels in Triton written all in the world. We should be able to reuse those. Um yeah um the QR code goes to the blog

**[10:37](https://www.youtube.com/watch?v=97LKD8KvsfQ&t=637s)** post that we published yesterday on the PyTorch blog about this work and then you also have the GitHub link to the open source SG Lang Spire codebase. Most of our top layers of the Spire project are open source like you know TorchSpire is open source, SG Lang Spire is open source, HF adapters like the code that we use for like run hugging face models is also open source. Um we are planning to open source more of it uh over the next year and we're also launching a new card in I think May if everything goes correctly so far. I mean we're still waiting for like you know the the card to actually come out of the fab and like get to us and test it, but you know if everything goes right it should be there. Thanks for listening. Uh I think we have time for one question maybe or two but maybe not um yeah yeah. Okay but yeah thanks for coming.
