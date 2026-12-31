---
id: 4XJUTp6WohI
title: "Private Inference at 200B Tokens/Day: Production with dstack and SGLang | Hang Yin"
slug: private-inference-at-200b-tokens-day-production-with-dstack
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Hang Yin"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-09T18:33:44Z
video_id: 4XJUTp6WohI
url: https://www.youtube.com/watch?v=4XJUTp6WohI
youtube_url: https://www.youtube.com/watch?v=4XJUTp6WohI
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Private Inference at 200B Tokens/Day: Production with dstack and SGLang | Hang Yin

**Hang Yin**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=4XJUTp6WohI) · [Conference site](https://www.lmsys.org/)

## Description

Phala’s Hang Yin asks how a client can check who has access to its prompts on a hosted inference service. He traces a request through dstack, from the client’s verification of the software and hardware to a gateway that checks each SGLang worker.

Yin then measures what confidential computing costs in production. CPU wakeups, encrypted copies, and communication across GPUs affect performance differently. He closes with how the team diagnosed failures from request metadata while keeping prompt and response text private.

Chapters
00:00 Who can read a hosted inference request?
01:58 Running a model in protected hardware
02:42 Verifying the hardware and software
04:54 Attestation across a fleet of workers
06:50 Measuring confidential-computing overhead
09:20 Encrypted copies and GPU communication
12:52 Closing the performance gap
13:20 Debugging without prompt contents

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,239 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=4XJUTp6WohI&t=7s)** Hello. >> Hello. All right. Hello everyone. Uh my name is Hang. Uh I'm Yeah. My name is Hang. Uh I'm the co-founder and the CTO at Phala Cloud. So today I'm very happy to be here to share about maybe a little bit niche topic, privacy. So uh we're going to talk about privacy inference uh at production level and using and our own open source project called Dstack. And uh yeah, that can reach to So far we we uh we managed to uh deliver roughly 200 billion per token uh tokens per day. So yeah, let's get started.

**[0:57](https://www.youtube.com/watch?v=4XJUTp6WohI&t=57s)** Whenever uh you're using a inference out of your control, like sending the inference data to a uh a cloud, then uh what will happen? Although a lot of cloud provider, they have zero data retention, ZDR, but zero data retention is mostly uh like a promise. How can they implement that is still not sure. And if you follow the news recently, just the recent uh recent weeks, a a bunch of inference providers has met a lot of like a hacker events. And uh it turns out they may actually uh like return your logs for quite a long time. And this can happen at any point. Can be your prompt. The operator, the cloud admin can see your data. And if they keep the data stored somewhere locally, then an attack an attacker can also uh

**[1:46](https://www.youtube.com/watch?v=4XJUTp6WohI&t=106s)** you know download it and uh extract your data. Can we make this promise to something that can be uh uh like guaranteed? So there's actually a technology that solve this problem called confidential computing. So what we can do is that confidential computing can be enabled on both the CPU and the GPU. Within one virtual machine, we call this confidential virtual machine. It actually isolates your compute workload in the CPU and the GPU side. So even if the cloud admin or even the cloud provider or you know the software developer can see what's running inside because all the memory, all the in all the data linked between the CPU and the GPU are all encrypted. So your prompt gets

**[2:33](https://www.youtube.com/watch?v=4XJUTp6WohI&t=153s)** get encrypted and your code running inside this fully isolated environment and you can be sure everything is protected properly. But how you can be convinced, right? You also want to know you're using an inference. What is the actually implementation within this virtual machine? So in this confidential computing environment, not only this is the claim that the provider can say, okay, you're running in confidential computing, but they can actually give you a cryptographic proof. So in this proof is cryptographically signed by the hardware. Hardware tells you, okay, there's a workload running in the confidential computing mode. So even if the hardware is getting attacked, they can't see any data because all the data in the memory is encrypted. And

**[3:22](https://www.youtube.com/watch?v=4XJUTp6WohI&t=202s)** here is the code running in this environment. This is the SHA-256 hash of the exact code running inside. So as a user, you can get this evidence. You can check it's signed by hardware and you can be sure what is the exactly the code running inside this virtual machine. So essentially you can check how the provider process your data. And this this process is called attestation. Even better, if we can also link your open source code back to the measurements, I mean like the hash of the code signed by the hardware, then you can actually make sure, okay, this is exactly the GitHub commitment of your of your code running in this environment and you can run your coding agent to check if there's any backdoor or if

**[4:10](https://www.youtube.com/watch?v=4XJUTp6WohI&t=250s)** there's any way to save your data to make sure it's 100% zero data retention. So connecting everything together using reproducible build you can connect the codes to the evidence and use the evidence you can make sure the hardware actually runs in the fully isolated environment and all the data is encrypted. But that is just for a single node, right? In the production no single GPU box can fulfill everyone's requirements. So we're going to verify all of the GPU workers and this is a burden for the user. So we need to some somehow scale that to the production level. So you're going to need a gateway between the user and all the GPU

**[4:58](https://www.youtube.com/watch?v=4XJUTp6WohI&t=298s)** workers. The user can verify the gateway and the gateway can verify all the workers. But then the beauty of that is now we have a gateway so we can do a lot of very deep optimization. So for example you can check the the prefix cache. So you can do cache aware routing and you can you can ensure the SLA. So if there's a single GPU is too busy we route to another GPU. And we have open source project called private AI gateway that that is designed for this use case. And then for the user you want to verify everything by yourself not just taking anyone else's words, right? So you're going to download some open source code to verify the gateway and the gateway can verify the workers. So this is the full supply

**[5:46](https://www.youtube.com/watch?v=4XJUTp6WohI&t=346s)** chain is getting verified by yourself and because everything is open source you can just spin up a coding agent to make sure everything is being verified. And we make it a client. So this client is pretty similar to a VPN. You open the VPN, you connect to a local port a local endpoint and this VPN like client is responsible to verify all the upstream all the way to the GPU. But so far it sounds too good, right? So why doesn't all the providers already using confidential compute? It turns out this process is not as easy as just throwing some inference engine like SG line into confidential computing, and that's all. Because there are a lot of problems. So first, performance, and

**[6:34](https://www.youtube.com/watch?v=4XJUTp6WohI&t=394s)** second observability. I'm going to talk about that. So the mental model here is that there are a bunch of GPUs, so CPU, GPU working together, and we even have multiple GPUs working together. So how can we make sure everything is secure, right? So if we take a closer look at what actually make confidential computing viable is that now we have a virtual machine, and in this virtual machine you have the CPU, you also have the GPU. You can deploy unmodified SG line and whatever you want in this environment. But the details matter. So first, the CPU side. Both Intel and AMD CPU supports confidential computing, but well, in most of the cases it's all good. You you you can even feel the

**[7:23](https://www.youtube.com/watch?v=4XJUTp6WohI&t=443s)** difference, but in some cases like very heavy IO and a very very heavy like concurrency, the context switch actually matter a lot. So CPU side, there are some bottleneck we need to solve. GPU side. Once the data is arriving the GPU, then essentially you can take use of almost the whole GPU. So it doesn't really give a lot of you know overhead because of using confidential computing. But the communication between the CPU and the GPU is still a bottleneck because we have another layer of encryption. And then GPU to the GPU. So NMA link fully supports confidential computing, but not InfiniBand. So that also draws a lot of optimization, especially for large-scale inference, like a bottleneck. So I'm going to break

**[8:11](https://www.youtube.com/watch?v=4XJUTp6WohI&t=491s)** them down. CPU side. So as I mentioned, CPU can run modified code. But that's because there's another layer is called the the micro hypervisor. It's being run on a very special area called the TDX module. So whenever you have a context switch, like one CPU waits for the IO and another CPU waits wake up, then it will go through the TDX module. So it can be pretty bad. So in some cases, we measure that you can only get like 30 points 13.6% of the performance compared with the bare metal. But of course, we can do a lot of optimization. Like we can batch the interrupt and we can change the Linux

**[9:00](https://www.youtube.com/watch?v=4XJUTp6WohI&t=540s)** scheduler. So when we properly protect all the interrupt, then essentially we can get a pretty good result. We can even we can even be better than the bare metal. So 111 percent of the performance. And second, this is the most critical one. The bottleneck between the CPU and the GPU. Because now we move the data between CPU and GPU through PCIe link, CPU encrypts and the GPU decrypts. GPU side, there the encryption is handled by the GPU hardware. So it doesn't have a lot of overhead. But the CPU side is handled by the software. So in some cases, like if you measure the bandwidth, the full bandwidth on the

**[9:48](https://www.youtube.com/watch?v=4XJUTp6WohI&t=588s)** bare metal can be like a 54 GB per second for one GPU. And if you doesn't do any don't do any optimization, it's just like 11. So you get 20% of the bandwidth. Also latency. For some cases, in bare metal, you do synchronize the copy between the CPU and the GPU. The the the latency is just a 0.02 milliseconds, but in some worst the case, it can be 1.17 milliseconds. So, we have to make sure all those synchronized communication can be batched and managed by another thread instead of using the unstock like CUDA copy. Another another thing is the copy engine. So, if we don't do any

**[10:35](https://www.youtube.com/watch?v=4XJUTp6WohI&t=635s)** optimization, it's just a 11 gigabytes per second. And sometimes like you load a you load a model from the CPU to the GPU, it it just take like a 5 seconds. But in the confidential computing environment, it may take 286 87 seconds. And this can also be optimized by using multiple streamings streams. And we manage to lower down that back to 8.6 seconds. So, a lot of optimization can be applied here. And then emulink. So, emulink is pretty fast, but in confidential computing mode, we don't have multicast. In most of the cases, you may not notice big difference, but in some cases especially for mega kernel. So, they may

**[11:24](https://www.youtube.com/watch?v=4XJUTp6WohI&t=684s)** heavily rely on multicast. In this case, we have to rewrite the kernel to change it back to unicast. And with some kind of optimization, we can eventually reach out reach to maybe 90% 85% of the performance compared with bare metal. So, this this is still a a work in progress. And finally, the biggest of us. So, in the large scale deployments, we have PD disaggregation or at least we have some shared KV pool to share the L3 cache. But in confidential computing environment, the media just disable all the access to RDMA. So, it means that you doesn't you don't have the KV cache offloading enabled by

**[12:14](https://www.youtube.com/watch?v=4XJUTp6WohI&t=734s)** So you need to somehow overcome this problem. Good news is that in Vera Rubin, you can have like NVLink with 72 GPUs connected using NVLink. So that won't be a big issue. And in the future, there's also going to be a TDSP. This is a This is the hardware feature that can allow quick data exchange between the CPU and the GPU. So this is still an area in research. But so far, you know, people are still trying to figure out how we can share the KV cache between the GPUs. So yeah, that's a big bottleneck. And eventually using well, this is a DeepSeek V4.1 data, but in Kimi K 3.1, the finalized aggregated results, we can get roughly 95% of the

**[13:06](https://www.youtube.com/watch?v=4XJUTp6WohI&t=786s)** throughput serving our open router on production for a few months, for a few weeks. It runs pretty stable. All right. So I'm going to make it pretty quick. So beyond the performance, another big issue we're facing is debugging, right? Observability. So now we can't see any data running in this confidential virtual machine. So what do we do? We can get some metrics from the confidential virtual machine. Metric doesn't have any user input or output. And we can also have a lot of ways to get more signals from the virtual machine. And then we can only infer what happens in this virtual machine. And then we reproduce the try to reproduce We We make a hypothesis and verify that. And if we can reproduce the problem, we

**[13:57](https://www.youtube.com/watch?v=4XJUTp6WohI&t=837s)** fix that on bare metal and then apply the fix in this environment. So it will be a little bit more tricky, but doable. And eventually this is how it looks like. You can get almost all the open popular open source models. And you can see all all like a uh all the evidences. You can verify everything by yourself. And we're all open router and at the peak we reached to 200 billion token per day. A lot of use cases like separate defense. If you give your data to a remote party, you don't want them to learn your credential your credential stored locally or you know any enterprise enterprise sensitive data. And thank you for listening to my talk. And this is Dstack and the private AI

**[14:45](https://www.youtube.com/watch?v=4XJUTp6WohI&t=885s)** gateway. It runs perfectly with Everything is open source. Feel free to take a picture, check it out and appreciate if you give it a star. Thank you so much.
