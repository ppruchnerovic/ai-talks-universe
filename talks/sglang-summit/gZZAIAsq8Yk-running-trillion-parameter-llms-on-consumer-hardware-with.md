---
id: gZZAIAsq8Yk
title: "Running Trillion Parameter LLMs on Consumer Hardware with SSD | Zili Meng | SGLang Summit 2026"
slug: running-trillion-parameter-llms-on-consumer-hardware-with
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zili Meng"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-09T18:33:59Z
video_id: gZZAIAsq8Yk
url: https://www.youtube.com/watch?v=gZZAIAsq8Yk
youtube_url: https://www.youtube.com/watch?v=gZZAIAsq8Yk
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Running Trillion Parameter LLMs on Consumer Hardware with SSD | Zili Meng | SGLang Summit 2026

**Zili Meng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=gZZAIAsq8Yk) · [Conference site](https://www.lmsys.org/)

## Description

Can a consumer GPU run a mixture-of-experts model whose weights far exceed both RAM and VRAM? Zili Meng of WiCi Technologies explains how InferSSD keeps routed experts on SSD while leaving attention, shared layers, and the KV cache in memory. The challenge is getting each selected expert to the processor on time.

Meng follows a cache miss from the model file through a host buffer to the GPU, compares read policies for prefill and decode, and presents an SSD benchmark on a single RTX 5090.

Chapters
00:00 Fitting frontier models on consumer hardware
03:10 Trading VRAM capacity for SSD capacity
04:08 The bandwidth gap
05:46 How InferSSD places weights and KV data
08:50 Indexing experts directly from GGUF
10:18 Reading missing experts into the cache
11:54 Scheduling reads for prefill and decode
12:28 Benchmarking on a single RTX 5090
14:50 Scaling across more drives

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,877 words · source: supa (en, exact timings)*

**[0:09](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=9s)** All right. Thank you everyone. Very nice to see all of you here. So, today I'm going to share about some things that we work on, how to enable the extremely large models running from SSD directly. So, we are trying to solve the same issue of the just talking about, but maybe from more, you know, low cost level because we are not rich to buy one terabyte of HBM in the home. So, what we are doing here is our company is called WICI. So, WICI, just like Wi-Fi. So, what we are trying to do is we want to try to lower the barrier of the local deployment, right? You know for now for a lot of large companies, for fireworks, for a lot of things, if you want to locally deploy the frontier models like a DeepSeek or a Kimi, you probably will need millions of dollars to invest on the GB 300 to invest on a huge cluster to run it. We feel like

**[0:59](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=59s)** this is too expensive for most of the home usage, small merchant business usage, and things like that. So, we are trying to rethink from another angle. How to use SSD to run the trillion parameter models. So, this is natural, right? With the increase of model size being larger and larger, we see that actually the RAM is being more and more expensive and no matter is the GDDR7, DDR5, or even HBM, the price is always increasing. And with the model size increasing even further to 2T, 3T, 5T, 10T, the price for memory will only go up. In contrast, right? If you want to deploy a large model in your home, how much can you afford? Right? Imagine everyone, how much can you afford? Maybe at most thousands of dollars, that's it. Right?

**[1:47](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=107s)** You cannot afford the millions of dollars. So, SSD is the media that we found can fit into this comfortable zone because if you want to buy a 4 terabyte of the VRAM, that's the price. And above 4 terabyte of the SSD, less than $1,000. So now the question is only how. So when we were trying to deploy this in the local device, because if you want to enable everyone can run a LLM, very large one locally, we need to solve three different issues. The first thing is that it must be the frontier capability, right? If you want to run a deep seek, you cannot do really that much on condensation, compression, lower all the you know pruning these kind of things to reduce the model quality. We want to run the original full quality model without any

**[2:35](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=155s)** condensation, without any quality reduction tricks. The second of course cheap, right? That's the key point of SSD. The third point it must it must also be extremely easy to use. So now we are in submit where everyone is very like professional expert in AI. But when we were talking to the customer, when we were talking to our end users, more than 80% of them do not even know what API means. That's the that's the fact, right? How come can you let them know configure the API from one of other like local providers? So this is infeasible. So we solve this by two tricks. One is today's main focus. I'm going to talk about how we can use one single GPU card, which here we use the RTX 5090 the the 32 gigabytes VRAM version with very little RAM, so

**[3:24](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=204s)** actually 32 gigabytes RAM as well, plus a huge SSD to run deep seek and run Muse this kind of trillion parameter wise models. And the other sides I will skip that today because like you can if you are interested you can go to our website for more details. But the high idea key idea is that we want to make sure that the access to the local AI is API free. It's as easy as you connect to Wi-Fi. So actually we made hardware. The hardware box has a GPU inside and every device as long as they are Wi-Fi capable, they connect to that box. All of your AI applications will be intercepted to local on the box. That's the easiest way we think to make it uh possible. So, SSD chip, but SSD's largest issue is the speed, right?

**[4:12](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=252s)** It's very slow. You see this is the latest the the SATA SSD, the latest PCIe Gen 5 SSD. The speed is only around 15 GB per seconds. And if you look at a DDR DDR 5 is 3 4 X higher than that. And if there are dual channel or multi channel DDR, it's even higher. If you go to the GDDR HBM, that's even even at a terabytes per seconds, right? Way higher. So, how we can solve the speed issue? Before the speed uh in the IO, we need to realize one thing. So, how fast speed on token rate do we really need? I'm sure many of you have ever have already heard many talks on we are serving with thousands of token per seconds or even higher on different cluster setups, right? That is on the data center level. This figure is I just uh pulled it in in last uh in this week from OpenAI

**[5:02](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=302s)** that how fast is the official API provider from every single LLM providers are serving all OpenAI orders. Kimi 26 This is P50 so medium numbers. 26 token per seconds. GPT 40 47 that's it. And for some high speed fast flash version, you can have a faster around 100 but for most of the normal speed is 20 to 50 tokens per seconds. So, it's really not that high. That's the typical speed we are using every day on API uh on API usage. So, as long as we can achieve some speed comparable to this, then it's already a greater success for local deployment. Anyway, you are only spending thousands of dollars, not millions of dollars, right? So, what we are trying to talk about today is that we actually design a whole

**[5:51](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=351s)** runtime try to make the make the whole thing work. What the whole things here I'm referring to? We want to run the models from SSD, then we need to understand what are the stack on SSD, right? Are there any audience working on SSD in the past? Okay, nice, nice. We do see a few of the audience working on SSD. So from the top, there are inference engines. That's where we start to collaborate at Shelong like a half a year ago. We have inference engines, we have operators, but when you go down and down, you need to deal with the file system, you need to deal with the runtime, you need to deal with the drivers, and ultimately to the SSD controllers. That's all the things we need to solve. I will briefly cover some of them, and we have already open sourced the top part that can be shared upon any devices on GitHub called Infer SSD. That's the main thing I'm going to talk today.

**[6:41](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=401s)** So why SSD might work, right? It's so slow. Why it is possible to work? So just now was talking about why it is hard to increase the HBM size, right? That is great. The reason why it's hard to increase is because of one thing, consistency. For high bandwidth memory, for DDR devices, as long as the DRAM, you are dealing with the read and the write at the same time. So you need to consider consistency. You need to make sure the next time the read operation can get the correct data that you just wrote back. This limited the scaling of the size of the no matter HBM or other DDR devices. For training, this is 100% very necessary, but this is not necessary for inference, right? Because when you are doing the inference, the model weights are read

**[7:28](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=448s)** only. You never write back to the model weights. You download a model with 1テラバイト, 2テラバイト. They're always there. So if it is read only, what you can do? The first thing, you can actually boost the read speed up by parallel read, right? Let's say you have a model of 1テラバイト. Maybe you can get four copies of 256GB of SSD and insert them into four slots and read in parallel. Then you get four 4x of the speed. That's the thing of SSD. As long as it's read only, you can boost the speed up to extremely high level until it reaches the IO limit of the GPU itself. So SSD IO rate is really not a big issue here on the condition that you have a good coordination. That's the thing we are doing, right? On the condition that you have a good coordination between

**[8:15](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=495s)** different RAID, different SSD arrays, and different things like that. The first thing is this. The second thing here is if you do SSD RAID only, it actually doesn't hurt the lifetime of SSD that much. When you say the lifetime of SSD, we talk about the write number of bytes, right? TBW. How many terabytes are you write back to the SSD? When you write it, it hurts the life of SSD. But when you write it, I mean, it still hurts a little bit, maybe 3%, 5%, but very little compared to the write. So, it doesn't hurt SSD that much, so we can use it for a long time. So, the first thing we are doing here is to solving a lot of detail issues. Let me explain this in high level first. I know a lot of you may may not work SSD in the past. Let me explain the very very high level issue.

**[9:02](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=542s)** We know SSD has IO speed of 15 GB per second, but do you know how to achieve that speed? Right? There are sequential RAID, there are random RAID. For reading SSD, different RAID patterns will lead to different speed. Usually the disk is designed for reading large files, right? You read a large sequential continuous file, you can have the highest speed. But if you are reading the experts from the LLM, they may not be placed at the same time. They may not even be aligned to the blocks in SSD. So, the first thing we did is we need to carefully place and combine the experts into different expert packs to make sure when you read the expert from SSD, you can try to maximize the IO speed of reading the expert from the SSD to the GPU. So, high level idea is just like this.

**[9:49](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=589s)** For detail, we just need to divide the expert into different functionalities and align different functionality with here, right? Different offset. If you're reading 4 KB, then you need to align them with 4 KB of the offset. If you're reading smaller than that or higher than that, you need to perfectly align it to the IO size to make sure each time you can read the continuous ones. >> I have a 4 minutes. And similar like that, you solve each of reading also need to solve the whole right? For example, in most of cases from the expert to the GPU, how will this expert be moved if you do nothing on the consumer card like RTX 5090? SSD needs to first get a file from the from the flash, right? Through the file

**[10:38](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=638s)** system, then to the CPU RAM, and CPU somehow calculates something and they send it to the GPU over PCIe. So this is a long path. And CPU can be the bottleneck, RAM can be the bottleneck, SSD itself can be the bottleneck. There are a lot of bottlenecks. So you need to solve this one by one. For example, can you try to make the GPU and SSD talk to each other directly? This is of course possible for a lot of data center cards. Like you may have heard a thing called GDS, right? GPU direct storage. But for many consumer cards, they are not supported. So we also need to design something like do this from user space. Try to make the consumer cards able to deliver the IO in from the GPU directly to the storage or at least reduce the load on CPU.

**[11:27](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=687s)** So things are like that. And in the meantime, if you our calculation, you feel like oh, it is already good enough for the CPU to handle some part of the computation because the H2D bandwidth is maybe even not as economic as doing the CPU local calculation for some certain experts. You all you can also do the partitions here. So some experts can also be calculated from CPU. And you put the dense models and other experts in the GPU. So this kind of coordination are the things we are doing. Time is running out, so I'll just I'll just briefly talk about this. So later it's dependency, right? When you try to read the experts one by one, you need to follow dependency and make sure the dependencies are fully pipelined so that you can boost the IO speed. So all the things we are doing is try to boost the IO speed and increase the throughput rate. And so does the preview policy and decode policy because preview and decode they handle with different work color,

**[12:15](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=735s)** right? Decode each token they are they have dependency one by one, but profile is not. You just try to read as many as fast as you can. Decode is different. And the batch is the similar things here just give this. So finally this is the results. So we have the benchmark for that because we are not only one working on this. We started work on the SSD based streaming of LLM since maybe early this year. But there are also some other alternatives, maybe the most famous is Strada. And there are also some other ones like Colibri and original Lama and CVP and map, right? And map also support reading of some experts from the SSD. So we we think there are a lot of alternatives, so we try to make a benchmark for that. So you can just find benchmark on our website. This is already available website.ai/lab/ssd bench.

**[13:02](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=782s)** So this is also lively updated. This data may not be the latest one actually because all of the repos are updating like very fast, right? So what you can do is that for the first time we use only one GPU and one 32 GB of RAM with one SSD. This is only one SSD result. We can deliver the deep seek at seven token per seconds. So this is already one third or one fourth to the cloud API speed that I just mentioned. If you use three or four SSDs, actually we internally have already delivered speed of 20 plus TPS. So here we are trying to demonstrate that SSD can largely reduce the deployment barrier for local users. You just imagine you buy a thousand of dollars of the chips or like device in your home and then you use it as if it's using the local device is in the cloud

**[13:51](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=831s)** devices. You have all the benefits of privacy, cost and maybe like the real time and things everything you want. We also make this into a desktop application that I strongly invite all of you to try. Because you know this inference engine we believe it should not be only for open source framework. Open source frameworks are great, but for more users we want everyone to really use it in the in the daily life. So we launch this, We try to make a GUI desktop application to use your own desktop. No matter you're using a Windows or you're using a Mac or you're even using a Linux. You can connect this just like a right? You can connect this to all of your existing applications and try to use the API that they use serve from local devices for to empower your daily workflow. So I

**[14:39](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=879s)** welcome everyone to scan this and give us feedback and see how we can make SSD revival again, right? Give the HBM Nvidia more more crisis based on the current conditions. So our ultimate goal is to scale the size even further. Now we do for 1T run like model. This is fine. We can achieve a usable speed. But what about for 3T, 5T, 10T? That's the things we keep working on for part SSDs, for the whole L pass, for even the SSD controller designs, and for how to better utilize the whole pass of controlling to boost the speed of IO. So if you're interested or if you want to talk to us on any of these directions, I'm very happy to talk you down on the further partnerships. So thank you so much. The light is already on. So if you are interested, we can talk offline later.

**[15:26](https://www.youtube.com/watch?v=gZZAIAsq8Yk&t=926s)** Thank you. [applause]
