---
id: upebjTEhmo8
title: "Science at Inference Speed: Fast, Open Model Inference for Science Agents | Prasanna Balaprakash"
slug: science-at-inference-speed-fast-open-model-inference-for
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Prasanna Balaprakash"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-08T00:20:54Z
video_id: upebjTEhmo8
url: https://www.youtube.com/watch?v=upebjTEhmo8
youtube_url: https://www.youtube.com/watch?v=upebjTEhmo8
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: true
---

# Science at Inference Speed: Fast, Open Model Inference for Science Agents | Prasanna Balaprakash

**Prasanna Balaprakash**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=upebjTEhmo8) · [Conference site](https://www.lmsys.org/)

## Description

Prasanna Balaprakash explains why a science agent that alternates between inference, tools and experiments puts different demands on a server than a chat session. Using the scientific method as an executable loop, he shows how PrimaLabs tunes the serving stack against the time a complete task takes.

Chapters
00:00 Open-model inference for science agents
02:02 The national labs and the Genesis Mission
03:38 The scientific method as an executable loop
06:26 Why science agents are a different workload
07:00 Matching the engine to the hardware and workload
10:12 Tuning the serving stack layer by layer
11:48 Measuring time per task
12:48 What science agents need from SGLang

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,145 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=upebjTEhmo8&t=7s)** Primal Labs. At Primal Labs, we do research and develop advanced adaptive inference stack for for maximizing tokens for for for different accelerators. And before launching Primal Labs, I was computer scientist, director of AI programs at Oak Ridge National Lab and Argonne National Lab. These are two major US Department of Energy funded funded labs. In the United States, there is totally totally 17 national labs in in the United States and these are the two major labs and I spent 15 years there looking at various types of AI, AI for science, AI for scientific discovery workloads. And then launched Primal Labs with the mission of of of of maximizing

**[0:56](https://www.youtube.com/watch?v=upebjTEhmo8&t=56s)** the performance of various accelerators for for inference. Today, I have the perspective of of what the industry is heading and I'm coming from a background where scientists started using systems and tools from industry to accelerate scientific discovery. These systems, these tools are not originally designed for that. And what I'm going to talk about is what are the gaps, what do we have today and where we need to go to use the existing and and and the future tools that are primarily developed for industry industry workloads to accelerate science and scientific discovery.

**[1:42](https://www.youtube.com/watch?v=upebjTEhmo8&t=102s)** So this particular work, so we are part of the Department of Energy's Genesis mission. This it's a I will talk about it in the next slide, but but so the partners are Savannah River National Lab, Oak Ridge, Pacific Northwest National Lab and the industry partners are NVIDIA and Primal Labs. Okay. So, what you see here are 28 user facilities in the United States run by Department of Energy. Okay? So, the the first three are the supercomputing facilities prior to AI, the major buyers of high performance computing before even cloud it was National Labs. National Labs use these big supercomputers to generate to to simulate um a plasma to to simulate various types of of natural phenomena.

**[2:31](https://www.youtube.com/watch?v=upebjTEhmo8&t=151s)** So, that that thing still runs and now there's a lot of emphasis on AI enabled discovery using this kind of big frontier supercomputers, but then the rest you can see the different types of experimental facilities. Right? So, various types of experimental facilities that goes from um neutron beam to x-rays, very very powerful x-rays to study materials at a scale that we cannot do otherwise and so on so forth. DOE Genesis mission is all about unifying these experimental facilities, the simulation facilities across the country into one this one one discovery platform. Right? So, previously this this were all run as a separate set of facility and units. Each had its own research agenda. But today the DOE Genesis mission project is all

**[3:19](https://www.youtube.com/watch?v=upebjTEhmo8&t=199s)** about unifying all these user facilities, researchers across all the US National Labs and and build this kind of hive mind to accelerate scientific discovery at the pace that was not possible previously. So, what you see here is a a typical scientific discovery loop. So, for example, take material discovery as an example, right? So, you want to design a new material for let say quantum computer, right? So, a quantum material that satisfies certain properties so that you can take that and put it in a in a in a in use that material to design uh quantum computers. So, typically what happens is you know you start developing theories around those materials. These theories are mathematical models, sort

**[4:06](https://www.youtube.com/watch?v=upebjTEhmo8&t=246s)** of understand the material properties and then sort of say okay you know how can we design different types of materials and then you start from the from the sort of hypothesis and then you move towards experiments. So you have density functional theory and quantum Monte Carlo to generate to to to run simulations at a very very fine scale to understand how the atoms atoms and and and and their properties and then the structure of the atoms and the structure of the materials behave, right? So then you after running the simulation you run thousands of simulations, right? So different different types of simulations for different types of materials and then you go and and identify the right set of materials and then go and do lab experiments. You go and synthesize that material and then see how it works,

**[4:54](https://www.youtube.com/watch?v=upebjTEhmo8&t=294s)** right? And then you sort of do this in an iterative fashion to say okay you know how can we improve this material, how can we bring new type of material into into quantum, right? So this is a typical loop and this loop can take anywhere between several months to several years, right? So this is what happening in in in in various places. But then AI is fundamentally transforming the way in which science is performed not only across DOE labs but also everywhere. So now if you look at science agent now the science agent is used by scientists to generate hypothesis, right? So previously coming up with new hypothesis was

**[5:42](https://www.youtube.com/watch?v=upebjTEhmo8&t=342s)** sort of an expert expert role, right? expert job. You need a PhD to do that, right? But today you can do that very very cheaply. So now the bottleneck is elsewhere. So you are pushing the bottleneck towards computational campaigns, right? So these large scale experiments, large scale simulations. Again agents can help there and you we have different types of models to sort of reduce the computational expense of the simulation. And then you analyze the results and and then you sort of refine. Right? So whatever you see here as a loop now you use agents across the entire spectrum. And that's why I say this is fundamentally changing the way in which AI is done across across scientific disciplines. My thesis and based on what I have observed so far is science agents are a

**[6:32](https://www.youtube.com/watch?v=upebjTEhmo8&t=392s)** new workload class. These are not chat. These are not coding workloads. These are not voice workloads. These are not video generation workloads. Science agents are very very heterogeneous and it presents a sort of a new class of workloads that typically industry don't see in day-to-day day day day-to-day workloads or day-to-day scenarios. So want to sort of say walk over like what is the what are what how this is different. Right? So the first one is agent loops. Right? So we talk about agents, we talk about coding agents and typically coding agents sort of goes few days, few weeks. But science agent loops can run for months.

**[7:19](https://www.youtube.com/watch?v=upebjTEhmo8&t=439s)** Because you need to run simulation, you have to go and do real experiments and then you have to come back. So this agent loop has to have capability to run and keep the memory for for months. And then the long context. Right? So typically we talk about long context. Oh you know we have a monorepo, we have a large repo and we want to keep the context. Here we are talking about long context where every second you will have thousands of images generated by experiments. And and those thousands of images need to be in the context so that you can decide what experiment to run next. Right? So the long context that we are talking about here is very very long and very very big.

**[8:06](https://www.youtube.com/watch?v=upebjTEhmo8&t=486s)** So final search again I said like hypothesis, each one can now go on explore its own sort of hypothesis. So then we need the coordination across different agents and this can span across multiple modalities, not just text, not just images, it's image and text. Even like videos, videos not like the the the usual videos that we see, but these are videos that are generated through experiments, videos that are coming out of simulations, very very high dimensional data sets. And then structure output and then chat is again, you know, the the one that we know, but this is more science science oriented chat. And then these kind of things need to run across different types of hardware, right? So different types of GPU generations, memory. So you have different types of GPUs, different even like at the edge

**[8:54](https://www.youtube.com/watch?v=upebjTEhmo8&t=534s)** you have you have a very small hardware. You can you you cannot afford V200s, V300s kind of you know, those kind of hardware, right? So the experimental facility you cannot go and put a thousand node cluster to steer the experiments. So you need to process things at the edge. Precision. So I want to specifically mention precision because we sort of take it for granted in coding workloads. KV cache precision or even model precision, but when it comes for science, we need to be extremely careful about what we are losing in terms of of of of quantization and other things. And then the engine, right? So when we talk about serving engine inference, which is specific to this conference, they're talking about different types of batching, scheduling, KV caching and and parallel assembly and speculative decoding, right? So how do you do

**[9:41](https://www.youtube.com/watch?v=upebjTEhmo8&t=581s)** speculative decoding for a high dimensional image? How do you do speculative decoding for a model that is multi-model with graphs and and and images and and and and and videos, right? So just to think about it, like it's not like one particular optimization that will work well, right? So this is this no free lunch, diverse workloads, diverse set of hardware that we need to deal with and diverse size, diverse serving engine settings and and and configurations that one need to optimize. So what we do at Primal Labs is look at the whole stack you know sorting from workload, serving particularly serving engine, adapting the serving engine for multiple modalities, image, text, and and scientific modalities

**[10:30](https://www.youtube.com/watch?v=upebjTEhmo8&t=630s)** and then kernels and hardware and then look at various types of of of of responses, right? So latency, throughput, energy per token, token cost, and correctness and so on so forth, right? So this this various metrics and this is not like oh we need high throughput. I we need 1,000 tokens per second. Yeah you need 1,000 tokens per second for specific applications, but if you are at the edge constraint scenario, what matters more is token is is is energy, right? So we cannot afford that kind of energy at the edge. Similarly correctness is such an important thing, right? So you cannot sacrifice correctness for your performance or for the cost and so on so forth. One thing that we are doing specifically is how to do the kind of adaptation in an online fashion. It's not like you you set it and then you

**[11:17](https://www.youtube.com/watch?v=upebjTEhmo8&t=677s)** leave it as as a serving engine, a static serving engine, but how do you how can we adapt the the hardware, underlying hardware, how can we adapt the kernels, how can we adapt different models for different use cases and and and various types of inference engine settings and serving settings and and and workloads, right? So based on those workloads. So we do this dynamically so that we are not just saying okay this hardware will serve only this kind of workload. So some of the results so we have adapted those type of techniques and sort of push the boundary for various types of models. For example the memo model is 3.3x faster than the next provider. It's in the artificial it's it's artificial benchmarking. The Metron is such an important model although its

**[12:06](https://www.youtube.com/watch?v=upebjTEhmo8&t=726s)** intelligence index is smaller, it's such a good model to be deployed at a very resource constrained environment, right? So it can run on smaller GPUs and we can get lot done at the edge using Nemetron model again, you know, we optimize those models for various types of hardware and again when we put that in analysis we came out as number one in terms of in terms of performance. So you can go and try it out. So we have a serverless platform and and we are also on Open Router for some of the models. So you can go today and try try some of the models where we do this kind of you know online adaptation and and and optimization. Okay, so what do we need? What is the ask? Tesla community. So the first thing is

**[12:54](https://www.youtube.com/watch?v=upebjTEhmo8&t=774s)** KB life cycles are long and we have to take into account this kind of multi-model nature of the data. How can we develop this long KB life cycles? Determinism is such an important thing for these type of workloads. So how can we enable more and more determinism for these workloads and and and you know developing open science agents and traces and benchmarks so that the community can can can use that and and and improve the improve the engine. So with that thank you for the attention and really happy to take questions offline.
