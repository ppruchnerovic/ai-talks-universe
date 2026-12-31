---
id: oy2Kv_f-uZ0
title: "Fast Models, Diverse Workloads: Optimizing SGLang for Intel GPUs and Xeon CPUs | Mingfei Ma"
slug: fast-models-diverse-workloads-optimizing-sglang-for-intel
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Mingfei Ma"]
channel: "LMSYS Org Official"
duration_min: 28
published_at: 2026-12-08T17:33:35Z
video_id: oy2Kv_f-uZ0
url: https://www.youtube.com/watch?v=oy2Kv_f-uZ0
youtube_url: https://www.youtube.com/watch?v=oy2Kv_f-uZ0
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: true
---

# Fast Models, Diverse Workloads: Optimizing SGLang for Intel GPUs and Xeon CPUs | Mingfei Ma

**Mingfei Ma**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=oy2Kv_f-uZ0) · [Conference site](https://www.lmsys.org/)

## Description

Mingfei Ma shows how different model shapes and agent workloads affect the choice between an Intel GPU and a Xeon CPU. He explains how Crescent Island’s memory budget affects concurrency, how SGLang selects and fuses GPU operations, and where AMX and memory locality matter on Xeon.

Chapters
00:00 Flash models and agentic workloads
03:34 Why an agent task consumes more tokens
04:44 Crescent Island’s compute and memory design
08:50 Budgeting GPU memory for KV state
10:18 Hardware-aware execution in SGLang
12:58 Attention and expert kernels
15:54 Fusion and graph replay
20:26 When Xeon is a practical choice
23:54 CPU inference with AMX and AVX-512

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*3,264 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=7s)** Hello everyone. This is Mingfei. I'm a software engineer in Intel. Previously I worked on the PyTorch CPU optimization and I'm also the PyTorch module maintainer for that part. Today my topic is the flash model diverse workloads optimizing the HBM on Intel hardware. So you guys must have noticed that the models are changing very fast and so as the workloads. And this increases request for our deployment framework. So as for the hardware, so today I'm going to talk about how Intel is going to leverage the software stacks on the HBM project.

**[0:55](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=55s)** But my talk today contains four parts. Firstly I'm going to talk about the flash models evolution and also the agentic workloads. And the next part is to introduce our newly designed Intel data center GPUs and also our software stacks on HBM XPU devices. And the third part is about how optimizations on Intel CPUs and also our specific optimizations on Intel Xeon data center CPUs. For the final part I'm going to discuss our future platforms and roadmaps and so on. So many of you should have been noticing

**[1:43](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=103s)** that recently there are a couple of flash models that are really really popular. For example DeepSeek V4 V4 V4.1, the Qwen 3.8 and also the GRM 3 5.3. Those models a common character that the model is not very super big in the terms of the weight size. They all have active parameters at around a dozens of only a few dozens of billions. It's not super big. But they have been performing really well. So this type of models is creating a new opportunities for the hardware. For example, the CPUs that are not super powerful.

**[2:32](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=152s)** We can say that currently the data center CPUs with the PCIEs, they can also serve those type of models pretty well. So here this diagram actually shows the open weight models usage compared with the closed weight. This chart is cited from the Wasa AI gateway. It covers the period of 3 months from July to September this year. As you can see open model weight is comes from servant 31% to 78% There are some variations in between, but you can see the overall trend is very clear. The open source weight is

**[3:21](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=201s)** growing very fast. This typically indicates that those type of open source models are actually being used in our daily life. So here on this slide we show three numbers. They come from an research paper from Anthropic last year. It indicates the characteristics of the genetic workloads. For example, compared with the baseline which is the chat interaction workloads for agents, it will typically consume four times more tokens. And for the multi-agents it is 15 times more. This generally indicates that the genetic workloads are more

**[4:10](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=250s)** consequential. It takes more steps. For example, you have to do the planning, do the the tool calling, and also the evaluation. The more steps and it means more tokens. So this type of change proposes new requires requests for the software as well as the hardware. On top of everything, you'll be considering that you would be needing a bigger cubic cache right? So you will also be expecting that your hardware, your GPUs to have a bigger memory. Here is what we present you with the newly designed Intel data center CPU. The code name is Crimson Island. Here I listed the spec. The flops is 1.3 thousand tera teraflops

**[5:00](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=300s)** in the FP8. And it has a 1.5 terabyte memory bandwidth. 32 XE cores. We leverage the SGL on our software optimizations for the D zero support of all the all those newly published models. I wouldn't exaggerate that this type of CPU is super powerful, but the most magnificent significant advantage of Crimson Island is that it has a memory capacity of 160 gigabyte. So the market is expecting some type of CPU that is cheap enough and big enough in memory, and Intel is trying to offer

**[5:48](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=348s)** something even cheaper and something bigger. As long as you guys remember this number 160 I'm okay with my job here. So what kind of advantages will have you have if you have a bigger GPU memory? I listed four points here. So firstly very obvious you have the weight able to be fully loaded on your GPU. This is to say that to serve the same type of model you can use less GPUs. And on most of the cases you don't have to do the kinds of tedious offloadings of the weight or the activations or so on so on so forth.

**[6:38](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=398s)** And the next is the KV cache, which means that you can use a longer context in your which is resident on your graphics memory. And also the bigger KV cache it means that the cache hit rate for prefix caches is also higher. This actually is the biggest advantage of a larger memory larger memory capacity from the technical point of view. And also for the third part you can have a higher concurrency. For example, when you are trying to decide how many concurrent requests to run in a single batch you have to consider a couple of factors such as latency, throughput, and the memory capacity right?

**[7:25](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=445s)** For our Grok-1 GPU the usually memory limitation is not the first one is not the first one to hit the boundary. So, finally you have also a better flexibility, which means that you can do the parallelizations on your will expert parallel, tensor parallel, data parallel, and so on so forth. >> memory I mean so >> Here uh I I I need to clear clarify the concept. We are trying to sell the Intel

**[8:14](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=494s)** GPUs here. And the GPU has 160 gigabyte memory. So this is the most important concept I want to pass to everyone. Intel is trying to sell a CPU that is very very sorry a GPU that is super cheap. Yeah. They are that this is probably because I work on both the CPU side and also the GPU side. So sometimes I miss spoken the concepts. Sorry. So if the GPU memory doubles, how about the KV cache? This is a typical theoretical memory budget calculation. As you can see, we compare the

**[9:03](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=543s)** four CRI cards against the four 80 gigabyte GPU GPU. So on the CRI side, we will have 640 gigabyte of memory in total. Well, on the other side, you will have 320. For the three models that listed on the front page, you can see that for DeepSeek V 4.1 it cannot be actually loaded on 80 gigabyte GPU because the weight is too big right? And for CRI, yes. For the last row, as you can see, for GRM 5.3 after you fully loaded the weights, there is only 14 gigabyte left for

**[9:50](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=590s)** for the KV cache, which is typically not useful. So if you want to deploy this model, you will also be needing 8 cards. And for our CPU CRI devices, you will have more than 300 gigabyte of memory left for KV cache. This is already good enough. So this diagram shows the chart that how we leverage the H software. Actually the core concept here is so we built everything inside we try to be the first citizens. And the handles the scheduling, the cache management and also the executions.

**[10:40](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=640s)** On the right hand side you have the all kinds of applications. For example the agents and the chat interactions and so on. And on the right hand side you have the Intel GPUs. We try to abstract those runtime concepts inside PyTorch XPU which is also a official release of PyTorch. So which it covers the memory management and the device management, stream management and so on. And we implemented highly efficient kernels inside a standalone project which is called the It covers kernels such as attentions, GEM, MOEs and so on. And on top of everything we built the inside

**[11:27](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=687s)** where we we also embrace the current change on upstream which is to try to replace the TCP PC BCG which is the breakable Here we present you with timelines that we do this XPU devices enabling optimization. So we started this job probably around two years ago and with the initial device enabling and after that we have implemented a native backend for the attention part and also for the part. After that we enable the executions, which covers both decode and

**[12:15](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=735s)** pre-fill. And uh most recently, we have uh also implemented performance kernels for uh the linear attentions, which is the GTN for uh Queen III series. And also we have uh optimized for MX active for data type. For the speculative decoding part, we implemented several uh most popular algorithms such as the D spark and the MTP and so on. Uh in the near future, our priority will be uh the performance tunings for our CI requesting Island GPU cards. So talking about the kernels, how uh as I mentioned, we try to be the first

**[13:03](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=783s)** class citizens inside while at the same time not breaking uh the patterns of the other devices. Uh that is to say for the attention part, we uh typically we implemented uh XPU native attention backend, which covers the dense attention. Some people call it for for attention. It's the same meaning. Uh it is basically a reflection of the Flash Attention III algorithm. And for uh other attention variants such as the sparse attention, uh linear attention, uh the SWA DeepSeek V4 series and also the QIC in the Queen III 8, we implemented those them on par with the

**[13:56](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=836s)** The other important component for the kernels is the MOE. We actually optimized every single step on the MOE execution, which covers the talking routing and a group uh expert computation. Some people refer it as a group gem uh and also finally the combination. We have done several CRI specific performance tunings for the MOE parts. So uh for example the group tunings we we tune those gem kernels uh considering about our prioritized models such as the DeepSeek series and the Queen series and so on. And also the second part is about the

**[14:43](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=883s)** dynamic expert scheduling which it means that uh for each of the expert it will have different numbers of tokens, right? Uh for the expert with uh fewer activations it is typically uh memory bandwidth bound workload, right? And for the expert with uh a lot of activations it will be typically be uh computational bound. And we try to balance the flops and the memory access. And the idea is actually quite simple. We firstly do a uh sorting based on the number of activations for each of the expert. And we pick one from the top and we pick one from the bottom and we try to parallel up for each of the X cores.

**[15:31](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=931s)** And finally we have also implemented several mega kernels. Some company refer it as mono kernels. It's the same thing. To uh reduce the number of kernel launches uh for the decoding part. For the other optimizations we also done the small operator fusions such as RMS norm and so on. Uh actually nowadays we have web coding this type of job is fairly simple. We can just tell the agent that firstly try to find what kind of fusion patterns does NVIDIA have. How is uh AMD is doing this type of job. And uh then the next question is do the

**[16:21](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=981s)** same for me. This is how we handle this type of task. And on the other hand, we also enable the graph executions. Actually, we have enabled every single features with the CUDA graph for the XPU graph. As I have previously mentioned, our current priority is the hardware specific optimizations on Kryo Island. And this contains such as deep kernel fusions, which is basically the mega kernels, and also the SRAM aware tiling. It means that we have we need to try to keep the

**[17:09](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1029s)** active data in the registers, shallow memories, and also the L2 cache as much as possible to reduce the amount of memory access to the global memory. And also maybe one maybe some of you might be thinking that Kryo Island is a PCIe card, and the PCIe bandwidth is going to be a bottleneck. Yes right. So we have been implementing highly efficient collectors based on the PCIe configurations such as the all reduce and all gather and so on. Aside from the typical text generation workloads, diffusion is another big

**[18:00](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1080s)** topic. If some of you are working on the diffusion part, if you see this number 160 GB memory, and you can see you can quickly the first thing comes to your head is that it perfectly fits the diffusion workloads because you don't have to do the all all the kinds of offloadings on Kryo Island, such as the DIT offloading, activation offloading, so on so forth. You don't have to consider those type of concepts anymore because you can typically load all those memories on your GPU. This is going to be a big advantage. And for the diffusion part, it requires several other algorithms such as the stage attention, which is typically a context attention

**[18:48](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1128s)** execution, and also the ring attention, which is typically the sequential parallel among the different among multiple GPU cards. And for the Xilinx diffusion project, we also enabled XPU graph on it on par with the CUDA graph. You can check the Xilinx cookbook for our support model list. And I have listed several of the models here, Q3 series, Llama, DC, and several diffusion models such as Flex and the image and so on. We have been doing a lot of day zero

**[19:37](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1177s)** support jobs on Xilinx project as well. Most recently, last month on October the 15th, we have enabled the new Spark Open on Xilinx XPU with MXFP4 data type on day zero. I actually I cannot put that performance numbers here because this product is still not released. But I can say that the performance is very promising first the preview part and also the decode part. [clears throat] And I would say that this is not the stop. We are going to continuously improve the performance to the peak. So

**[20:26](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1226s)** let's put the GPUs aside and Intel also has other CPUs. For the Xeon part, [clears throat] we have been doing a lot of work on as well. Here we are not trying to say that CPU is stronger than GPU. This is not practical. It's not real. We are trying to prove that with proper optimizations, CPU can also be good enough for a certain type of workloads. One good advantage when you are trying to use the CPU is that you can leverage your existing infrastructure, which means that when when your GPU devices are very busy, you can also use your CPU data centers to do some

**[21:18](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1278s)** low level drop. This is our concept here. And also another advantage is that the memory heavy models because on on on the CPU data centers, you can plug in more memories as much probably two terabytes. This is going to be very big and you can hold some of the most big open source models on the single Xeon data center CPU. But the speed is not very fast. I I have to I have to confess. Overall, you can serve something like one to four concurrent requests on the CPU devices. It's not going to be very big.

**[22:09](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1329s)** And we implemented our CPU kernels based on Intel Xeon AMX, which is typically a gym matrix engine. And another thing that we brought into Xilinx is the NUMA aware execution, which is to say that the CPU data center actually has several memory domains which is called the NUMA. Basically, you have to avoid remote access, which is going to be slow. So we map the tensor parallel concept from multiple GPU cards to the multiple NUMA nodes. And also we implemented several collectives based on the shared memory, such as the all-reduce and

**[22:58](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1378s)** all-gather. Here is the timeline that we do the DR project. Firstly, we implemented the AMX attention and also we have enabled low precision support. Aside from BF16, we also support int8, FP8, MXIP4 and int4. We have also enabled our CPU graphs on Xilinx CPU backends can covering both preview and decode. And also we support FP8 KV cache. For the MXIP4 execution, it is actually not native. We are using a weight-only quantization sphere.

**[23:45](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1425s)** For the future work, we are targeting the next generations of the which is DMR. For the CPU kernels, we leverage the both AMX, which is matrix multiplication, and also the AVX-512. It covers the SIMD executions. We implemented the attention kernels, the MOE kernels, and the low precision gems, and also the NUMA NUMA communication collectives inside Xilinx. Our next generations of the young called the Dharma Rapid and this is the seventh generation. It has many new features and

**[24:34](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1474s)** on top of everything I think from my perspective the most useful feature is the director copy from a TMM to the AM. TMM is the register for AMX and the ZMM is the register for AVX 512. So before DMR if we want to copy data from TMM to ZMM we have to pass the memory. This is going to be slow. Actually it is the very major reason that why CPU is performed less efficient nowadays because it doesn't really have a director copy from the AMX engines to the AVX 512 engines. And from the seventh generation of the

**[25:22](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1522s)** young DMR it has a tile move instruction which means you can directly copy the data from TMM to ZMM. This is going to be very useful for the low bit quantizations or gems which means that if you have if you are running four bit you have to chunk your K dimensions with different groups right? For each of the group you have to you know apply a skill. This is where the data is loaded from the AMX to the AVX 512. Aside from this director copy also has many other new instructions such as the data new data conversions as I listed on the right hand side.

**[26:12](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1572s)** Here is several of the performance status and you can see for some small models you can directly run the young is good enough. And for in the in the our near future we are trying to prioritize the next generations of Intel data center GPUs, which is the Crescent Island, and also the Intel data center CPUs, which is Diamond Rapids. We will continuously improve the kernel performance. And here you can see Intel has been contributing to for quite a long time. And now from from the beginning we have merged more than 300 PRs and Intel will remain committed to community and we will

**[26:59](https://www.youtube.com/watch?v=oy2Kv_f-uZ0&t=1619s)** continuously improve the performance on Intel hardware. This is our commitment. Thank you for seeing this all for today. [applause] Yes. >> How many of the latest generation of GPUs can be connected with high speed PCI card? >> You mean how many CPUs? >> How many GPUs like? >> It has different configurations. You can use eight cards or four cards. This is the configuration. Eight and eight and four. Okay, thank you all.
