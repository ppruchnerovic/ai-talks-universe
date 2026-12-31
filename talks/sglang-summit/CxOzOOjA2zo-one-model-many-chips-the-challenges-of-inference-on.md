---
id: CxOzOOjA2zo
title: "One Model, Many Chips. The Challenges of Inference on Heterogeneous Compute | Piotr Mazurek"
slug: one-model-many-chips-the-challenges-of-inference-on
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Piotr Mazurek"]
channel: "LMSYS Org Official"
duration_min: 12
published_at: 2026-12-08T00:39:47Z
video_id: CxOzOOjA2zo
url: https://www.youtube.com/watch?v=CxOzOOjA2zo
youtube_url: https://www.youtube.com/watch?v=CxOzOOjA2zo
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# One Model, Many Chips. The Challenges of Inference on Heterogeneous Compute | Piotr Mazurek

**Piotr Mazurek**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=CxOzOOjA2zo) · [Conference site](https://www.lmsys.org/)

## Description

How fast can a model actually run on a given chip? Piotr Mazurek walks through Liquid AI’s approach to measuring memory bandwidth, instruction latency and compute throughput. He applies those measurements to prefill and quantized decoding on Apple silicon and to matrix multiplication on AMD GPUs.

Chapters
00:00 Designing models for different chips
01:48 Keeping real hardware in the design loop
02:30 Identifying memory and compute limits
04:06 Measuring individual GPU operations
06:58 Benchmarking with realistic inputs
08:00 Designing the forward pass
08:16 Prefill and quantized decoding on Apple silicon
09:44 Matrix multiplication on AMD GPUs

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,414 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=7s)** Hey everyone, my name is Piotr and today I will be talking about one model manage chips. So the challenges that we face at Liquid AI with deploying inference on many different types of compute units. So let's start with what is Liquid Liquid AI. Liquid AI, we are a foundation model lab and our purpose unlike most of the neo labs is to build efficient and general purpose AI running at every scale. So not only in the data center but all the way from wearables to phones to laptops to data centers, yeah. We are fairly popular. Like recently like two days ago we crossed 60 million downloads on Hugging Face like people seem to really like our models. And our most our latest model is called Liquid Foundation Model or LFM 3. It was released around two weeks two weeks ago and we released like the text backbone, excellent vision model,

**[0:56](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=56s)** audio to audio model and like Omni so text, vision, video, video and audio and audio to audio and like text models. Like it has a really good reception on Twitter. Like a lot of people like it. There's a lot of like projects built on top of this. We also released like a dev style like decision models that you can run like locally. They all run like very very fast. And LFM 3 was designed to run on everything from an iPhone to a B 300 like data center. And we are mostly focusing on like batch size one inference. So if you run this locally, you are the only user at least until we before we have this swarms. So it's always batch size one and we also have like lot of clients for our low latency stack. So if you want to have the decision within let's say like 50 milliseconds, we have like clients like Shopify that are using our our models for a very low

**[1:46](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=106s)** low latency low latency low latency inference. And LFM models are designed with this principle of like hardware in the loop. So basically when we design the models, we have like 14 different types of silico all the way from smartphones to cars, laptops and the data centers like GPUs. And we are like trying to optimize our architecture in such a way that it will like run uh like fast on like as many of these like chip chip designs as like possible. And our models are doing a pretty good job. Like you can see with artificial analysis, we are on the Pareto frontier on and between like the intelligence and the latency for on the on-demand inference. But like the big challenge we face is okay, so we have like all these chips, like dozens of chips. How do we know that we utilize them properly? And at Liquid, we uh operate under this idea of like the roofline first

**[2:34](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=154s)** inference design. So like for those of you who don't know what the roofline is, when you analyze a chip, so you look at the chip and then basically like chips are very complicated, but they're at the end of the day they're like three numbers that we care about. One is like how much memory is on the chip. So like what what is the size of the model that we can keep? Second is what is the memory bandwidth? So how fast we can move stuff from DRAM onto SRAM onto the chip itself? And last but not least, what is the performance of our arithmetic units? So how many flops we can do within the second? And like roofline model is this idea that our kernel, our forward pass will be bottlenecked by either either the speed of memory, so how fast we can move like the weights from DRAM onto the SRAM, or by the arithmetic units, but how fast our tensor cores can do the math ops, yeah? And like when we analyze the chip, we want to analyze which of these bottlenecks is is is the

**[3:23](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=203s)** problem for us. So why don't we have more tokens per second? And one issue with like designing for like a lot of category junior chips is like the official spec is kind of fake, right? Like so H100 like it will advertise it is advertised that it provides you basically one petaflop of performance. But like in practice, when you do torch.mm, like the best you can do is like 760 like three quarters of this performance, you will be unable to get it to run faster, yeah? Like the flops are not flopping as fast possible as advertised, memory is slower, yada yada yada. And this provides this problem. Okay, we want to optimize for this a lot of these chips, but they have like they don't provide the real tech specs. So how do we operate? Like how how how do we optimize here? So we have this like physics first providing framework at Liquid where we basically

**[4:11](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=251s)** the way we operate is that we say okay, we want to identify the most basic operations for our forward pass. Then we want to find the minimal instruction that enables us to run this operation. Then we profile only this instruction and we establish like the what is the physical limit, how fast our kernel can go. And like we especially we when we guide the agent, we don't want to give it like the like a fake fake goal, right? We want to give it like reasonable goal so we don't torture the model. Model welfare very important yeah? So the way let me show you how we do this in practice in a high level. So it's like slightly simplified but like the high level idea is like that. Yeah? So let's say like we want for example to know what is our latency of accessing like some sort of a cache. Let's say like L2 cache. So for L2 cache in PTX, the PTX has this like semi-public ISA.

**[4:59](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=299s)** So we can find okay, I want to access L2 cache. So I will run this instruction and I will run this instruction alone. And you can do this for example between H100 and MI325 and you can see that okay, on MI325 runs slightly faster. It's like slightly above 2 GHz and H100 is like slightly below 2 GHz. So if you combine these two, you can see that the end-to-end latency will be like slightly lower on like 30% lower on MI325, which is like very important information when we try to design our kernels for a lot of compute units. And like we do the same for example for the peak memory bandwidth, yeah? So we design like what is like the most basic operations such that it will enable us to establish what is the upper bound for the memory bandwidth. So we are doing this coalesced memory access, the most

**[5:47](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=347s)** optimal case and we establish like what is the upper bound, yeah? For example in H100, you can see that we are basically 95% there, yeah? Like in the most ideal case. But even if you do the most ideal case on on AMD, like AMD advertises 6 6 terabytes a second, it's physically impossible to achieve more. Yeah? Which is like very important information. Like we when we do the kernel and our kernel doesn' perform faster than 5 terabytes, it is because this is the physical limit. It's impossible to go further. Then the thing important is like the teraflops. So I showed you before that like the matmul on H100 is like doing like 760 teraflops. Yeah? But we would like to know, okay, if I exclude if I exclude all the memory all the memory movement going from global memory to local memory, what if I like prefill the the registers and I just run the tensor core? I want to

**[6:36](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=396s)** establish what is like the upper physical bound of like the the TFLOPS I can achieve. So and it also provides like really really important information. If you try H100, you can get close to like this like one petaflop that they advertise. We're nearly there. But if you try to do the same with AMD, like it's physically impossible. Even if pre prefill the registers, it doesn't go faster than than this. Yeah? Like which is very important information. And you need to be very very careful what do you measure. Because for example on AMD, it is uh there is a a lot a lot of gap if you use like a unrealistic numbers. If you only do like matmul with zeros, you will basically get this is like for FP8, you will get basically get 2.5 like petaflops they advertise. But the moment you like introduce like slightly more complex numbers, yeah? Like the more bits that you will flip when you add or do the

**[7:23](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=443s)** multiplication, the more power it will consume and like the the GPU in practice will be like power capped and we'll be just unable to provide enough FLOPS. Just like and this is like very important information when we design our kernels because it will never be possible to do have 2.5 petaflops. The upper bound is here and it's impossible to go anywhere further. Yeah? And so this is like a joke, but not really. Right? So like basically like if you have a lot of chips and you don't have that much time to to work on them, we can utilize this sort of framework that says, okay, let's gather all the important information and we tell like, hey, this is like use this measurements, design a forward pass, match the roofline, make no mistakes. And you know, it takes you pretty far. Yeah? It's obviously like slightly more complicated in practice, but the high level idea kind of like this. Yeah. So some examples like

**[8:12](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=492s)** like what what we like achieved with this sort of framework, yeah? So for example, like the popular frameworks for the local inference is like MLX and Llama C++. And we care a lot about like a quantized models and if you do like a quantized prefill with this sort of like frameworks, you are like capped but like something that is like very very far from roofline. But if you like profile the chip, this is our M5 profile and you are and you analyze and you says okay, part of this chip is is Apple Neural Engine, part of this chip is like GPU. My GPU has like 65 teraflops, my Apple Neural Engine has like 16 and you analyze this this chip from first principles and you you design a kernel from the this principles, you can move like much much closer to to the roofline, yeah, which is like very big difference. Like it basically halves your time of of the prefill.

**[9:00](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=540s)** Yeah. Another example is for example we as I told you we care a lot about quantized models, yeah? And quantization has this problem in Llama C++ and the MLX that it doesn't like each other with with quantization. If you do quantization drafters, they they are not very fast. So here we have a drafter that says acceptance of like five and if you try to run this with the quantized model, you will get only like 70% performance improvement in terms of throughput. But if you are smart and you design like the the kernel like from first principles, you can go like all the way to 2000 which is like way better product, right? Like if you try to to show your model to to like some silicon company, it's much better to show okay, my model is doing 2000 tokens like decode on your local device, yeah? Much better product, it's much more wow. Yeah. Another example, this is like a side project of mine, like you can even

**[9:47](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=587s)** optimize like the the MatMul, yeah? Like it's like the if you take the the MatMul that is like given from from on on AMD and you like analyze the the MI 25, can even accelerate like such basic operation as as as a MatMul, yeah? So for example if you only care about like some particular shape, you can for example do that. Yeah. Okay, so summary is like basically if you work with a lot of lot of chips, you can measure the most basic operations to calculate the physical limit of the hardware. And then you can push the the you can push the software to match the physics, yeah? And models already today since like basically are like pretty good enough to to design like a forward pass in this fashion. You just need to know how to profile the chip. But once you know it's like a sky is the limit and physics is the only limit yeah? Okay, that will be it. Thank you very much. [applause]

**[10:38](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=638s)** Do you guys have any questions? Do we have time for questions? Should have few more minutes. >> Any question from the audience? >> There is a question here. >> Are you doing any special finding? >> Sorry? >> Are you doing any special plugins for profiling various hardware or is it >> So like you can do this for any sort of hardware. I did this like for all sort of chips like ARM chips, like Qualcomm chips, like AMD chips. You can do this for anything. You just need to know how do you like if ISA is public, it's very easy, yeah? Like you just like follow like the ISA to like run like the basic instructions and then you inform agents by this and you can very get very very close to the

**[11:27](https://www.youtube.com/watch?v=CxOzOOjA2zo&t=687s)** By torch >> Sorry? >> Can you use by torch for that? >> By torch? By torch? Like the in in PyTorch is like higher level, right? You would like to run at the ISA level, so instruction set architecture level to know like the most basic operations to run them. >> And then for the kernels, we have a DSL or yeah? >> You don't need a DSL, yeah? You just said like okay, write a metal kernel, make no mistakes and just works. Like software is free. No more questions. Okay. [music]
