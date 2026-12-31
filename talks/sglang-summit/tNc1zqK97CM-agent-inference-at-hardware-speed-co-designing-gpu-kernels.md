---
id: tNc1zqK97CM
title: "Agent Inference at Hardware Speed: Co-Designing GPU Kernels and Compilers | Zhihao Jia"
slug: agent-inference-at-hardware-speed-co-designing-gpu-kernels
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhihao Jia"]
channel: "LMSYS Org Official"
duration_min: 17
published_at: 2026-12-08T17:41:19Z
video_id: tNc1zqK97CM
url: https://www.youtube.com/watch?v=tNc1zqK97CM
youtube_url: https://www.youtube.com/watch?v=tNc1zqK97CM
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: true
---

# Agent Inference at Hardware Speed: Co-Designing GPU Kernels and Compilers | Zhihao Jia

**Zhihao Jia**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=tNc1zqK97CM) · [Conference site](https://www.lmsys.org/)

## Description

Zhihao Jia of LithosAI describes how the Mirage Persistent Kernel compiler fuses inference operations into a megakernel. He starts with the memory-bandwidth limit for decoding on one GPU, then shows results on AMD accelerators and an implementation for Apple silicon.

Jia also examines the gap between a fast kernel that passes a test and one that is correct under concurrent execution. He introduces SentryWard for formal verification and closes with how sandbox latency affects an agent’s total running time.

Chapters
00:00 Why agents need faster inference
02:14 The Mirage Persistent Kernel
03:24 Comparing decode latency with the hardware limit
04:52 Low-latency inference on AMD
07:12 Megakernels on Apple silicon
09:20 GPU kernels written by coding agents
10:56 Correctness beyond benchmark tests
12:46 Formal verification with SentryWard
15:02 Measuring sandbox latency

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,672 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=tNc1zqK97CM&t=7s)** Yeah, thanks for the kind intro. So, I'm very excited to present some of our work uh pushing agent inference towards the hardware limits by co-designing GPU kernels and compilers. So, I'm Jinhao. I'm a co-founder and CTO at Lethos and together with my colleague Demetrius who's the CEO, we are both professors of computer science at Carnegie Mellon University and we are productionizing some of our research at Lethos. So, the problem we try to work on is ultra fast inference. And you wonder why we care about speed that much. So, our observation is that as we are shifting from chat-based LLM to more agentic applications, agents actually need 10 times faster inference. So, if you think about your chat with

**[0:55](https://www.youtube.com/watch?v=tNc1zqK97CM&t=55s)** your ChatGPT application, you can start reading the results during the model generation. You don't have to wait for it to be done. And so in this case, most of today's API provides 50 to 100 tokens. But agentic application is very different because in many cases, agents cannot immediately give you an answer. In one application, is a site reliability engineer. So, when one of your services is down, agent cannot immediately tell you what's going wrong. It needs to do some investigation and make have multiple iterations of model calls and tool calls before before proposing a fix. So, in this case, agent would require 500 to 1,000 tokens per second per user. So, 10 times speed to make it more interactive.

**[1:44](https://www.youtube.com/watch?v=tNc1zqK97CM&t=104s)** So, Lethos is based on many years of research we have done on across the entire AI stack and our key thesis is co-design. So, all the way from algorithms to the runtime GPUs compilers operating system, and way to the hardware side. So for this talk, I want to briefly share some of our research and results on on kernels and compiler optimizations. So so Today, kernel optimization is extremely crazy and I mean many of you have heard of the words mega kernel. So interestingly, whenever there is a kernel optimization, people call it a new mega kernel. But but in general it's it's not the case.

**[2:32](https://www.youtube.com/watch?v=tNc1zqK97CM&t=152s)** So we started to work on NPK, which is the Mirage Persistent Kernel, and we released the first system in in June of 2025. So it was also the first compiler and runtime to fuse ML inference into a mega kernel. So the key difference is that back in 2025, we don't have very powerful agents to write kernels. So at that time, this is the initial version of mega kernel that is 100% written by by humans. And NPK is you can think of it as a compiler. So it takes a PyTorch model as input and gives you a mega kernel. So this allows us to achieve very low engineering effort. So it only takes a few lines of Python code to micro kernelize your model, and we also achieve much better performance and zero

**[3:20](https://www.youtube.com/watch?v=tNc1zqK97CM&t=200s)** support for a variety of new models. So what what makes us extremely excited about NPK is that it allows us to eventually push the performance towards hardware limits. So in this case, we can reduce Q1 per token latency from 14.5 milliseconds to 12.5 milliseconds. And so if you think about if you think about what is the lowest minimum time we can do. So we are fundamentally limited by the the the law of physics. We cannot you know exceed the speed of light on hardware. And in this case, the speed of light is around 10 milliseconds because you have to eventually transfer the weights from HBM to different SRAMs. So this is the and you are limited by the bandwidth to

**[4:07](https://www.youtube.com/watch?v=tNc1zqK97CM&t=247s)** move all the weights. But these techniques allows us to push that towards the the hardware limits. And we have been building open source community. We have more than 2,000 stars on GitHub, more than 300 Slack members, and more than 60 contributors. So we started by supporting NVIDIA GPU and we we have been the team has been focusing on NVIDIA GPU. So interestingly, AMD has picked up our work. They help us port MDK onto AMD GPU. And they have published a paper at 2027 to describe this MDK port on on AMD. And when we release we also ranked it's very popular. We ranked number one on Hacker News. So this is a joint effort with with AMD. And the goal is to enable

**[4:58](https://www.youtube.com/watch?v=tNc1zqK97CM&t=298s)** very low latency inference on AMD GPU. And we did a case study on a DeepSeek model. So this is a extremely popular model. And with like more than 500 plus billion parameters. And we are able to push Remember that that says agents need like 500 to 1,000 tokens per second per user. And for DeepSeek, we are able to push that to more than 2,000 tokens per second per user. And this is So one thing I want to highlight is that this is done without compromising model quality. Because there are many techniques where you can you can compress the model, you can distill the model, you can do some approximation and achieve some trade-off between quality and speed. And in at least those we try to do not make that compromise.

**[5:47](https://www.youtube.com/watch?v=tNc1zqK97CM&t=347s)** And everything is at full model quality and we run it on eight AMD GPUs. So this is GPU that people can get access to. And it is based on collection of techniques. So one thing I want to highlight is I mean of course we use mega kernel to to fuse computations. So the other thing I want to highlight is that so NVIDIA GPU actually offers better software support and that are that are missing on the AMD side. So one of them is a PDL. For those who are not familiar with this called programmable dependent launch. For those who are not familiar with it, the idea is that if you have two kernels that depends on each other, so conventionally you you have to run them sequentially because the second kernel depends on the previous results.

**[6:34](https://www.youtube.com/watch?v=tNc1zqK97CM&t=394s)** So NVIDIA has a very cool technique called PDL, meaning that you can overlap the two kernel. You can initialize the second kernel while the first the kernel is still finalizing. And of course there are hardware support to make it very efficient. But PDL is missing on the AMD side. So what we really excited is that we build a system to to enable PDL at the software level. So when when AMD doesn't have hardware support, we can enable similar optimizations on the software side. So and this is also a example of why we think it makes sense to co-design the entire system stack to push a latency to the to the lowest. And so in addition to NVIDIA and AMD GPU, we also open source Lithos-Metal for extremely high speed inference on Apple Silicon.

**[7:23](https://www.youtube.com/watch?v=tNc1zqK97CM&t=443s)** So in this case we are running Megakernel on your laptop. And so this demo shows if we run Q1 27B model at full model quality, we can actually achieve more than we can actually achieve more than 200 tokens per second per user purely on your local laptop. And if you wonder how we compare with existing solutions, we are two to four times faster. And everything is the one of the key technique is to fuse the mixer into Megakernel and everything is fully open source so that you can already run and achieve 2000 200 tokens per second per user on your laptop. And so what's what's next? Once we can run fast inference on the laptop, the next stage is see whether we can run, I mean,

**[8:10](https://www.youtube.com/watch?v=tNc1zqK97CM&t=490s)** how to enable fast inference on your mobile device. So in this case, we also adapt the Lithos metal to iPhone GPU where we're using one of the iPhone 18 Pro GPU. Run Lithos metal achieve us to allows us to achieve more than 100 tokens per second per user and two X faster than existing solutions. So high speed inference is easy if the model is small, but it's very hard once you have once you have to serve a giant model. So this is a joint collaboration with with Moonshot. We try to figure out what is the fastest speed we can achieve for large frontier model. And in this case, we optimize Kimi K 3.1 Pro on Lithos. It is a 2.8 trillion parameter model.

**[9:02](https://www.youtube.com/watch?v=tNc1zqK97CM&t=542s)** And so in this case, we are able to achieve more than 900 tokens per second per user at full model quality. And so we also rank number one on on artificial analysis which measures gigantic performance. Okay, I have five more minutes and I want to switch the gear. I mean, in addition to talk a lot about kernels, what's next? So today many teams has announced that they they have extremely fast kernel and most if not all of these kernels are actually written by agents. So we are already entering a very exciting era where agents is very good at at kernels. And it's increasing common to use agents to auto generate GPU kernels and many cases they can match or out perform

**[9:50](https://www.youtube.com/watch?v=tNc1zqK97CM&t=590s)** human experts. So let me tell you why this is the case. I mean, why kernel is a very good fit for for agents. So most of the agent harness we have seen for optimizing kernels generally follow this loop. So they use LM to write generate kernels. And in this case, LM will give you some candidates. And you can you run some correctness checks, right? You make sure these these kernels give you the right results with some random inputs. And you have some uh performance checks to to make sure whether it's improved performance. And then you send these rewards back to the your agents. So why why could a kernel be a very good fit for agents? First, it's a very easy to test. You can just give some random inputs to the kernel, check if it gives you expected output. And this random test is very efficient

**[10:40](https://www.youtube.com/watch?v=tNc1zqK97CM&t=640s)** at filtering out uh incorrect kernels. And uh so the second advantage is that it's very cheap and easy to evaluate. You just run measure the kernel's performance on hardware, and you already know whether it's better or not compared to the previous kernels. So one question I have been discussing with with colleagues and and many other people is that do we think GPU kernel optimization is solved problem? An agent is solving many domains, and do we think, you know, such such as math. And uh so in this case we are trying to figure out whether uh we should keep working on kernel optimizations, whether it's already solved. I mean given the agent is so good. So uh our answer is actually uh no. We don't think agents solve the problem. And let uh let me tell you why. So one issue is that many agent

**[11:28](https://www.youtube.com/watch?v=tNc1zqK97CM&t=688s)** generated kernels, they can contain subtle bugs that escape tests. So we did a study across uh 189 kernels in many popular GPU kernel libraries. And we found that uh so so these libraries includes I mean you can imagine this includes when you are running LLM serving, you will be using kernels from these libraries. And we found that around 1/3 of these kernels actually contain bugs. And these bugs can be data race, some synchronization errors, undefined behavior, and invalid life cycles. So the consequence is actually uh very significant and and serious. Why? Because if you use agents generate to generate kernels and you rely on random tests, in this case, these kernels can pass random tests while silently give

**[12:17](https://www.youtube.com/watch?v=tNc1zqK97CM&t=737s)** you incorrect results in production. So what I want to highlight is that uh many of the we have discovered uh 60 bugs and we have submitted PRs. We we we talked to the these library providers say hey that these kernels you know likely generated by agents they're actually incorrect. And we many of these bugs have been identified by the developers. They acknowledge that these are actually bugs introduced by agents and they have fixed these these bugs. So the question is how can we prevent this from happening again and how do we uh check agent generated kernels? So this is a project in collaboration with with Carnegie Mellon and our idea is try to formally verify uh GPU GPU kernels. So in this case the kernels can be written by human can be generated by

**[13:05](https://www.youtube.com/watch?v=tNc1zqK97CM&t=785s)** agents and we send this the PTX language of these kernels into Central Word which is our formal verifier and Central Word will automatically and formally verify a serious a set of properties. It will it will tell you whether there is any synchronization issues, whether it's free of data race, whether it has safety on resource lifetime and whether this gives you functional equivalent results. So Central Word is very easy and fast to to use. Uh it only takes a few seconds to minutes. So if you give a kernel to Central Word within a few minutes it will tell you whether this kernel is correct or not. And we have been using that to discover many bugs in in real world uh kernel libraries. And so Central Word is designed to to

**[13:54](https://www.youtube.com/watch?v=tNc1zqK97CM&t=834s)** formally verify your kernel. But surprisingly we found that it also helps you improve the performance of your kernel. And why this is the case? Because so most of today's kernels uh heavily use a technique called warp specialization. Ideally you want different threads within your kernel to run different things and they have to communicate in a asynchronous fashion. So when you write a kernel, people and both both people and agents tend to be very conservative. They want to add as many synchronization as possible to make sure that everything is executed properly and audited properly. And we found that in many cases, both agent and human are very overly conservative. So, in fact, around 40% of these synchronization can be removed. So, how do we verify? We just remove the synchronization. We check whether

**[14:41](https://www.youtube.com/watch?v=tNc1zqK97CM&t=881s)** there's any data race or not. If if there's no data race, we know this is redundant and we can just remove that. So, this allows us to significantly out perform improve kernel performance. And at Lithos, we have been leveraging Century Word to formally verify the GPU kernels in our production to address many of these issues. So, in addition to fast inference, fast agents also need extremely fast sandbox. So, we build a sandbox called Lithos box, which is a new Nano VMM technique for agents. So, for all the sandbox operations include you know snapshot, branch, restore, checkpoint recovery, all of these finish in at millisecond level. So, we are 6 to 43 times faster than existing solution.

**[15:30](https://www.youtube.com/watch?v=tNc1zqK97CM&t=930s)** I will probably skip this demo for the interest of time. But okay. Yep. So, why we need So, if you think about what's the bottleneck for agents? The answer is that it actually depends. So, this is a personal agent, you know where you use your agent to help you book flight tickets. You may find that agents spend around half of the time on inference, try to you know get the model results and another half of the time on sandbox. So, in this case, if you want to fully minimize the runtime for for your agents, you actually need extremely fast model inference and extremely fast the sandbox. All right. So, overall we are at Lithos our mission is try to build extremely fast model inference and fast

**[16:17](https://www.youtube.com/watch?v=tNc1zqK97CM&t=977s)** sandbox. So, all the projects I discussed, NPK, uh Little Smatal and Central Word, they are all open source and publicly available. And you can also visit our website for uh to try our sandbox and inference engine. Okay, thank you. [applause]
