---
id: 70LtV7cdCoY
title: "Lightning Talk: Accelerating PyTorch Models With Torch.compile's C++ Wrapper Mode - Bin Bao, Meta"
slug: lightning-talk-accelerating-pytorch-models-with-torch
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Bin Bao"]
channel: "PyTorch Foundation"
duration_min: 14
published_at: 2026-04-20T20:21:00Z
video_id: 70LtV7cdCoY
url: https://www.youtube.com/watch?v=70LtV7cdCoY
youtube_url: https://www.youtube.com/watch?v=70LtV7cdCoY
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: true
---

# Lightning Talk: Accelerating PyTorch Models With Torch.compile's C++ Wrapper Mode - Bin Bao, Meta

**Bin Bao**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=70LtV7cdCoY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightning Talk: Accelerating PyTorch Models With Torch.compile's C++ Wrapper Mode - Bin Bao, Meta

This lightning talk introduces torch.compile's C++ wrapper mode, a powerful feature that reduces CPU overhead and significantly improves model performance. As modern GPUs become increasingly powerful and compiler optimizations make GPU kernels run faster, CPU overhead has become more visible as the bottleneck. By generating optimized C++ code instead of Python, cpp-wrapper mode directly tackles this challenge.

While CUDAGraphs can also reduce CPU overhead, it is not always applicable—especially with highly dynamic input shapes. In these scenarios, cpp-wrapper mode provides a robust alternative with significant performance gains. Benchmark results from the OSS Huggingface suite demonstrate that cpp-wrapper mode delivers a 39% speedup over default torch.compile.

Attendees will learn when and how to leverage cpp-wrapper mode to overcome CPU-bound limitations and understand how this feature fits into PyTorch's performance optimization landscape, enabling them to build faster machine learning applications.

## Transcript

*2,096 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=70LtV7cdCoY&t=0s)** My name is Min Bal, I'm from Meta, and today I'm going to talk about accelerating PyTorch models with torch.compile C++ wrapper mode. So, I will start with the motivation, and then dive a little bit deeper into the technical details, some of the challenges for this problem, and how And towards the end, I'm going to show more data, and then I'll mention the future work. So, if you're in this talk, I I assume you all care about how to speed up your PyTorch model, right? So, obviously, in order to speed up your model, first you need to understand the bottlenecks of your model. Roughly speaking, like PyTorch models, like if they have bottlenecks, then roughly speaking, they can be categorized into three groups, right?

**[0:48](https://www.youtube.com/watch?v=70LtV7cdCoY&t=48s)** Compute-bound memory-bound and CPU-bound. So, for compute-bound, it basically means like your model uses some heavy ops that consumes a lot on your GPU. And to to optimize that, people can use like faster hardware, or you you can use like lower precision and quantization, those things. To help with the memory bottleneck, and people can use technologies like kernel fusion which TorchInductor is really good at. And also, a lower precision can still help here because you just basically have smaller data footprint. Right? And then, another kind is called CPU-bound, which means like your kernels are still waiting for your CPU side to finish all the work before you can

**[1:36](https://www.youtube.com/watch?v=70LtV7cdCoY&t=96s)** launch your kernel. You uh you're kind of wasting your GPU resources waiting for the CPU side. So, I want to mention that uh like which kind of bottleneck it is for your model is highly your implementation dependent, right? Like some models, they may be like compute-bound, some may be memory-bound, CPU-bound. And also, the dynamics can change as you optimize through all those bottlenecks, right? Let's say your model is compute-bound, but then as you optimize it, then suddenly you start to see like CPU part becomes the bound. For the CPU-bound, uh one common technology called CPU CUDA graphs, and that I think there was a talk yesterday from Daniel from Nvidia.

**[2:25](https://www.youtube.com/watch?v=70LtV7cdCoY&t=145s)** And then, basically, it says like CUDA graphs works well when it works, but sometimes it doesn't apply. So, here it comes another solution, we call it C++ wrapper. A a quick dive into, like, you know, recap about torch.compile architecture. So, basically, we have TorchDynamo as a back front end that captures graph. And then, we use a graph and feed it into AOTAutograd, which does, you know, further like backward capture, and then decomposition, functionalization. And then, we feed the graph to TorchInductor. So, what comes out of TorchInductor, this compiler, is basically two parts, right? Like, one is compute kernels, basically like Triton by default, is what gets executed on your GPU. And the

**[3:14](https://www.youtube.com/watch?v=70LtV7cdCoY&t=194s)** other part is wrapper code. And by default, code is in Python, and what it does is like it orchestrates all the kernel launches, you know, prepares things, does tensor allocation, synchronization, things like that. So, remember, it's by default it's in Python, right? And we all know Python is kind of slow if if compared to C++, so C++. The idea is quite simple here, right? In order to cut your CPU side of overhead, why don't we just replace Python with C++, right? And then, we can save the overhead from like running your Python execution. So, for those who heard like AOTInductor before, like a quick mentioning here is AOTInductor

**[4:04](https://www.youtube.com/watch?v=70LtV7cdCoY&t=244s)** is a solution we had for non-Python deployment. So, if you look at that, it's you know, it goes through the export path, it's not really like torch.compile path, it's a it's a different export path. a graph, and you compile it you you you compile it in a binary, and you can use it from C++ for a non-Python environment's inference. So, what's different here is C++ wrapper is really works with torch.compile. It's still like in the this like JIT compile domain, and it gets compiled. It's not a really like ahead-of-time compilation. And then, but the good part of that about that is you can still live with Dynamo graph breaks, right? You can just compile like each sub graph into C++. So, obviously, it works with

**[4:56](https://www.youtube.com/watch?v=70LtV7cdCoY&t=296s)** torch.compile means like it works inference both. But they two thing really shares the C++ code back end generation part. So, how do you enable that? Well, it's quite simple, there's a config for Inductor, you just set C++ wrapper to true, or you can use with this environment environment variable. Actually, you will need a C++ compiler on your host. So, let me dive a little bit deeper into some of the challenges, right? Like, with C++ wrapper, suddenly now you start to see the separation between compile time and run time, right? With Python, you don't Uh with C++ wrapper, like now we have to compile your C++ code at the compile

**[5:45](https://www.youtube.com/watch?v=70LtV7cdCoY&t=345s)** time, and then at the run time, you kind of run what's being compiled. Uh for the major part of the wrapper code is kind of straightforward, right? But then, what gets tricky is for the kernel parts. Remember I said the kernels are generated as Triton. Triton's basically in Python. So, how do we use that in your C++ wrapper, right? So, there are two ways to solve this problem. One is say, I kind of eagerly compile my Triton kernel at the compile Right? At that time, uh there's like no real execution, what you can do is it's based on your the the the input to your Triton kernels, you can generate the some random inputs based on the size, based on the stride, state, D

**[6:33](https://www.youtube.com/watch?v=70LtV7cdCoY&t=393s)** type, all those things, and use that to eagerly trigger Triton compilation auto tuning. That's one solution, but there's problem with that solution is sometimes, let's say, your tensor may be an integer tensor, which is going to be used as an indexing into your other tensors, right? Randomly generating inputs for for those might cause IMA issues. And also, sometimes like real inputs gets you better like tuning results. So, another way in against like, you know, comparing to the eager compilation is we call it lazy compilation. So, basically, at the C++ compile time, C++ compile time, you don't really uh compile the Triton kernel first. What you do is you just generate a bunch of those stop functions calls, and then

**[7:21](https://www.youtube.com/watch?v=70LtV7cdCoY&t=441s)** at the run time, the first time you see the code, you're going to trigger actually Python compilations into those kernels. So, you at the compile time, you just basically can still only compile C++ code. At the run time, you you rely on the calling back uh trigger those Triton compilation and auto tuning. So, that's what we call like lazy compilation. Uh Yeah, there's a model once features like, you know, TMA on those kernels. Similarly, we can do something like this, you know, we we basically generate those stop function calls at the then trigger corresponding like, you know, Triton code into at the run time. I'm going to skip that just sorry. Uh

**[8:10](https://www.youtube.com/watch?v=70LtV7cdCoY&t=490s)** Also, for torch.compile, there's uh the compile PyTorch compiler team tried really hard to make sure it composes and PyTorch features, right? One of them is custom ops. So, then how do we handle that in this context, right? How do we do that in with C++ wrapper? So, there are two kinds of ways we can register custom ops in PyTorch. One is more like the tradi- you write your kernel in C++, you call the, you know, registration APIs and kind of register your your ops. And that is actually a easier path for the C++ wrapper because under the hood, you still have the C++ code. Right? So, all we need to do is at the compile code gen time, we generate code and trying to do the lookup at the run time.

**[8:58](https://www.youtube.com/watch?v=70LtV7cdCoY&t=538s)** C++. There's another group of custom ops basically registered through Python. And then, at that, you don't really have C++ implementation for those code. So, how do we call that at a compile time? Sorry, at a run time, right? Uh with the C++ wrapper, what we do is we generate a, you know, corre- and it's we can call back into Python at the run time. So, we still rely on Python to do the op lookup, and then call the ops at run time. Uh I mentioned CUDA graphs at the beginning, so it's another technique people can reduce CPU overhead. So, how compared to each other, right? So, basically, my view of this is they they they compose. Like, they can help each other. It's not a, you know, one against

**[9:46](https://www.youtube.com/watch?v=70LtV7cdCoY&t=586s)** each other. So, the because like CUDA graphs, sometimes it works, sometimes it doesn't, then for the CUDA graphs, like let's say your model has breaks. Dynamo graph breaks, then you have 10 sub graphs. Right? Maybe five of them can use CUDA graphs, five of them cannot. Then well, you can easily apply the C++ wrapper on the rest of the CUDA graph non-CUDA graph graphs. So, they should really like help each other. So, let's jump into the result part. This is measured on three benchmarks suites that we commonly use in a lot of like torch compile like papers or online like nightly [clears throat]

**[10:33](https://www.youtube.com/watch?v=70LtV7cdCoY&t=633s)** dashboard. So, basically hugging face team and and torch bench. Measured on three different kind of GPUs and they all use the same kind of CPU. So, the the Let me explain the number. So, basically it's a speed up over the default inductor, which is a Python wrapper. Right? And then H100 on This is a geo mean of all the like benchmark suites in that in that suite. Right? And then hugging face we see like 4% improvement and and teams in one and torch bench like 8%. You may think the number is not really that large, but uh it really depends on your Like teams and teams to be tends to be like smaller speed up

**[11:22](https://www.youtube.com/watch?v=70LtV7cdCoY&t=682s)** because they use more the original models. They use more like compute heavy apps like convolution. Right? Remember at the beginning like if you if your model is a compute bound, then CPU overhead may not be that much. But if you're like on the other hand, if you're then like there tends to be like smaller models. It's not heavily like compute bound. CPU bound tends to be more like obvious. So, that's why you see torch bench has a larger bar over there. And what's interesting is about like if we move on to the B200, right? Because your faster. And then remember that I said that if you want to reduce your compute bound, one way is to to bump up to a you know faster hardware. So, that's exactly what's happening here. Like if you have

**[12:10](https://www.youtube.com/watch?v=70LtV7cdCoY&t=730s)** B200, suddenly you start to see more CPU bound here. That's why you see you know larger B200. And then at the last but not the least is we can do something similar on the MI300 side, right? So, which means this technology is really not specific to any GPU. It's really across platform. Yeah, I'm going to skip this and cuz time. And quickly mention like you know It's not all like all good. It's we we are trading something for this good performance, right? One thing we're trading for is a compilation time. Because we have to use C++ compiler. And then there are techniques we can be used to to reduce these uh compilation you know, precompile headers and and

**[13:01](https://www.youtube.com/watch?v=70LtV7cdCoY&t=781s)** code splitting not doing like inlining or lower optimization level and things like this. So, there's a bar here that basically shows like you know, each techniques can help us to further reduce the compilation time. So, roughly speaking at this stage is is about you know, 1.3x to to 2x slow down comparing to default inductor in terms of compilation time. Yes. Now it comes to this end. Basically, it's available already today on nightly. And I have linked some IPRs. IPRs if you want to dive into some technical details, you can take a look over there. So, for future work uh Like one thing is we have to make it composable with more non-default

**[13:49](https://www.youtube.com/watch?v=70LtV7cdCoY&t=829s)** optimizations. The coverage is just not there yet. And then also we need to further reduce compilation time. Okay.
