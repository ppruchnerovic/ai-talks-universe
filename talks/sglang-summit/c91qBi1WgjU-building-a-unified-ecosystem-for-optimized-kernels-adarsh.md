---
id: c91qBi1WgjU
title: "Building a Unified Ecosystem for Optimized Kernels | Adarsh Shirawalmath | SGLang Summit 2026"
slug: building-a-unified-ecosystem-for-optimized-kernels-adarsh
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Adarsh Shirawalmath"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-09T18:34:19Z
video_id: c91qBi1WgjU
url: https://www.youtube.com/watch?v=c91qBi1WgjU
youtube_url: https://www.youtube.com/watch?v=c91qBi1WgjU
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Building a Unified Ecosystem for Optimized Kernels | Adarsh Shirawalmath | SGLang Summit 2026

**Adarsh Shirawalmath**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=c91qBi1WgjU) · [Conference site](https://www.lmsys.org/)

## Description

A kernel can run beautifully on one GPU and still be painful to ship. Adarsh Shirawalmath of Hugging Face shows how his team builds kernels for different accelerators and PyTorch versions, tests them, and makes them available on the Hub.

He follows two integrations. SGLang can load an alternative build of FlashAttention-3, while Miles can select kernels for an RL training run. He compares the Hub build with the native wheel and the PyTorch fallback, and shows how to package dependencies for an offline cluster.

Chapters
00:00 Hugging Face kernels for SGLang and Miles
02:48 Build tools and accelerator compatibility
04:14 Inside the Nix-based kernel builder
05:48 Managing PyTorch versions and testing kernels
06:46 Loading a Hub kernel
08:26 FlashAttention-3 in SGLang
10:38 Selecting kernels for Miles
12:34 Training results and offline clusters

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,054 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=c91qBi1WgjU&t=7s)** Hey guys, thank you for making to the talk and welcome to the SG LAN Summit 2026. My name's Adarsh and I'm a machine learning engineer at Hugging Face. And I am a maintainer for SG LAN and we have a new project called Kernels that we're trying to integrate into SG LAN and Miles and other projects. So my topic for today is building a unified ecosystem for optimized Kernels. And I'll I'll come to the topic next, but a brief about me. I'm a machine learning engineer at Hugging Face. I've been contributing to SG LAN for about two years now. So one of the early contributors to SG LAN. And yeah.

**[0:55](https://www.youtube.com/watch?v=c91qBi1WgjU&t=55s)** An acknowledgement post. So these slides built upon Siyak who's the maintainer for diffusion diffusers and Arithra. And the Kernels team involves Daniel, David and Siyak. And thanks to the SG LAN and Miles maintainers who reviewed these integrations. So why do we need optimized Kernels? You know we Kernels are something that makes you know [clears throat] run your programs faster on a particular hardware. And we need them you know to for increase per byte arithmetic density, spend less time communicating tensors, you know optimizing communications and keeping the GPUs warm, making the

**[1:41](https://www.youtube.com/watch?v=c91qBi1WgjU&t=101s)** GPUs go And the whole premise of Kernels seems very messy in the in the sense that maintaining them is pretty hard. There is no structure. It's completely arbitrary across different organizations, different teams. The the entire ecosystem lacks a proper specific structure for kernels. And that's something we want to solve with the kernels project. Uh the agenda is uh today I'll go over what kernel building is and how do we distribute it, uh how to load kernels like a model and how kernels are integrated into Lang and Miles. Uh firstly first uh you guys must be using hugging face models hub and datasets hub to you know

**[2:29](https://www.youtube.com/watch?v=c91qBi1WgjU&t=149s)** pull in upload models, pull in models, upload datasets, pull in datasets. Uh we want to do something similar with kernels as well. So we built kernels hub where you know you can upload models uh upload kernels and uh use them whenever you need like it. So building and tuning kernels. Uh building kernels isn't much fun. Uh they lack a unified structure uh or different random organizations, arbitrary structures. Uh then build tools are scattered. You have C make, NYX, Basil. Uh there are endless build times. You build across different uh Cuda, Torch variants uh and it's it's endless. If you've ever tried building Flash Attention 3, you know it takes hours and hours to build.

**[3:17](https://www.youtube.com/watch?v=c91qBi1WgjU&t=197s)** And endless support uh for different so there's like a entire matrix, right? Uh for different Cuda and different Torch versions, you have to build like the entire matrix. So uh this is where kernel hugging face kernels comes in. Uh it's essentially tooling to build and distribute and use compute kernels. Uh and all of this happens uh when we have a predictable structure for for your kernel format. Uh we ensure reproducibility. Uh that's the main idea. Uh native PyTorch compatibility and we can share it via the hugging face hub with the community. Uh there are two parts inside the project. Once the kernel builder, this

**[4:05](https://www.youtube.com/watch?v=c91qBi1WgjU&t=245s)** is the actual tool that you know, used is used to compile and build kernels and the kernels library itself that allows you to call these kernels and use them within your project. The kernels are the next base builder. It supports multiple back end CPU rock metal TPU CUDA and multiple PyTorch versions. We have compute support for different computes like CUDA and rock and yeah, the kernels are distributed via the hub. And yeah, so this is the main part of how the actual structure for the kernels looks like. We have I have taken example for relu. So the way we enforcing enforcing structure into kernels is basically we have this

**[4:53](https://www.youtube.com/watch?v=c91qBi1WgjU&t=293s)** particular format that we we we want to push developers to you know, look into and I'll I'll briefly go over through the format. We have the build dot normal that's like the brain of the build. It contains what CUDA versions and what torch versions the kernel can support and the builder takes this build dot normal and builds the kernels based on this. The flake dot text is the next build environment. Flake dot log are the picked pinned dependencies. The relu CUDA you can name it whatever you want, but that's the actual CUDA kernel. Torch XT is are basically the torch bindings and declarations and then you have the Python API within the relu. Then you have your tests and benchmarks. So this is like a structure that we want to enforce

**[5:41](https://www.youtube.com/watch?v=c91qBi1WgjU&t=341s)** for all kernels that are supported on the kernels project. The many PyTorch mess so each each of these torch versions requires a new binary build and it gets quite messy. But what we do is we use PyTorch stable API. So one binary we target one binary and that sort of uh works out of the box for at least two years using the ABI uh stability. And we maintain popular kernels on kernels community. So it's a organization on the hugging face hub. Uh you can you guys can check out there are many kernels we support such as flash attention three uh and we have a support coming up for a lot of more kernels like KDA.

**[6:30](https://www.youtube.com/watch?v=c91qBi1WgjU&t=390s)** Uh so this is the kernels hub just like models hub and data set hub. You have the kernels hub where you can now go and download kernels and you can use kernels from. Uh I'll quickly show how to use kernels here. Uh so it's it's a very it's a very intuitive way of using them you know all you do is uh you you import the library uh there's a function called get kernel that resolves what hardware you have and what build it can pull in from the hub. Uh and yeah this is essentially uh uh I'm trying to pull in the Galileo fast kernel here. So you do a kernels get get kernel and then you mention the kernel name. So there's kernels

**[7:18](https://www.youtube.com/watch?v=c91qBi1WgjU&t=438s)** community activation and then the we pull in the Galileo fast. And you can just simply assign the uh kernel from there. And then I'll quickly skip over uh and yeah. So this is uh this is the kernels layer API uh and essentially instead of you know calling it calling kernels at the module level you can also uh replace layers with kernels. And this is uh how you can do that. Uh you're basically decorating the actual layer with a use kernel forward from hub uh and the name of the of the layer and you can you can define a mapping and then the builder kernelizes the layer using the mapping.

**[8:08](https://www.youtube.com/watch?v=c91qBi1WgjU&t=488s)** So, it's essentially replacing all your layers with uh kernels and it's a very easy way to do that. And I'll quickly go over uh SGLang and its integration with kernels. Uh so we did a small POC with the Flash Attention 2 uh kernel. And SGLang ships its own Flash Attention 3 variant. It's a forward only fork. Uh it adds attention sinks for GPT over S type models, uh attention jump for jumped attention, and uh QE for absorbed for deep seat style models. And we packaged it with the kernel builder and it exists on kernels hyphen community slash SGL attention Flash Attention 3. Uh it is also published on the And it has two entry points for uh it's

**[8:55](https://www.youtube.com/watch?v=c91qBi1WgjU&t=535s)** standard for Flash Attention 3. And loading uh Flash Attention from hub in SGLang is quite simple. So it's currently a non uh it's a opt-in only method, not default. So you can you know switch on a flag and it uses the kernel from hub. Uh it's default as of now, but you can always try it. You can just use you can just set uh SGL SGLang use SGL FA3 kernel to uh uh false and then it will pull in the kernel from hub. And uh you can pin the Docker image as well. Uh so SGLang uh POC was proof of concept. It was opt-in. Uh you can set it by SGLang use uh SGL FA3 kernel by setting it false. Uh the default FA3 stays on SGL kernel

**[9:45](https://www.youtube.com/watch?v=c91qBi1WgjU&t=585s)** package. We haven't changed that. Uh it's the same kernel either way. So there's no difference between what's pushed to hub and what exists on the native package. Uh it's it's both it's both are the same things, log process same KL uh remains the same. There's no this new numeric variation in uh both of these variants. It's just a better way to uh build, store, and distribute your kernels. Uh and where it pays off, when there's like a new torch or CUDA version, uh, or there's like a no, other there's no compiler, uh, you can simply if the kernel exists on hub, you can just pull it and use it. Uh, hub kernels wins when there's the meal, the wheel is missing. Uh, and yeah. And we have a miles as well with kernels. Uh, we used hub kernels for FSDP auto

**[10:35](https://www.youtube.com/watch?v=c91qBi1WgjU&t=635s)** training. Uh, why miles want hub kernels? Uh, so the image installs a lot of kernels, Flash Attention, Flash Attention 3, Apex, Causal Convolution, Mamba SSM, Transformers Engine. And all of these are out-of-band wheels. There's no modification. So we already had all of these famous kernels supported in current community. So uh the the image build times were longer for all of these kernels. Uh, and the main goal was to have one pre-built variant, one pre-built variant per Torch CUDA API matrix. Uh, and when there's no compiler in the node, you can just pull in, pull it in from the hub. So the RFC was raised in August and then we merged the

**[11:23](https://www.youtube.com/watch?v=c91qBi1WgjU&t=683s)** actual implementation in October. Uh, and we have three phases here. Uh, the phase zero works out of the box. No changes needed. You can just use the Attention Implementation flag with kernels community and it'll just fetch the Attention Flash Engine kernel and you can simply use it with FSDP. Uh, and then we have the kernel backend hub uh, that we merged in October. Uh, we we have a couple of famous kernels that you can simply swap and use. Uh, FLA, Causal and Flash [clears throat] Engine too. Uh, and yeah. So one of the things with the kernels project is we don't want numerics to change, right? RL is pretty brutal on numerics. So the default stays native, hub is opt-in.

**[12:12](https://www.youtube.com/watch?v=c91qBi1WgjU&t=732s)** Uh, it's non-strict. If the kernel fails, it'll fall back to the default native kernel. And it'll skip when there is true on policy mode or its deterministic mode. We won't use the hub kernels. We can it falls back to the native implementation. And yeah. So when so the main point of this slide is to make people understand that there's no difference in the native implementation and the implementation of the kernel on the hub. Both are the same. Instead of it's just a better way of distributing kernels. So you can see the log prop diff between the

**[13:00](https://www.youtube.com/watch?v=c91qBi1WgjU&t=780s)** wheels present native reference and kernels back and hub. It's there's like no difference and even the KL matches. The tokens per second has has a significant increase, but there's essentially no difference. It's 100% reproducible and yeah. And it's pretty useful for offline clusters as well where you don't want to fall back to getting it from the hub. So so the kernels project it picks up it picks up the kernels from the cache if you already have it in cache. So it's pretty useful for offline clusters and we can resolve it in real time get whatever variant you want. Yeah, these are some resources. I'll we'll share the slides later, but these are a couple of resources.

**[13:48](https://www.youtube.com/watch?v=c91qBi1WgjU&t=828s)** And yeah, these you can get these slides from this link. And yep. Thank you so much for joining me. It was great having you all. Thank you. [applause]
