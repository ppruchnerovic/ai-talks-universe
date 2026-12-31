---
id: SfQ4Ho2TC3g
title: "Lightning Talk: Distributed AI Without the Infrastructure Tax - Yahav Biran & Maen Suleiman"
slug: lightning-talk-distributed-ai-without-the-infrastructure
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: ["Yahav Biran", "Maen Suleiman"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-04-20T20:21:03Z
video_id: SfQ4Ho2TC3g
url: https://www.youtube.com/watch?v=SfQ4Ho2TC3g
youtube_url: https://www.youtube.com/watch?v=SfQ4Ho2TC3g
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Lightning Talk: Distributed AI Without the Infrastructure Tax - Yahav Biran & Maen Suleiman

**Yahav Biran, Maen Suleiman**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=SfQ4Ho2TC3g) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightning Talk: Distributed AI Without the Infrastructure Tax - Yahav Biran, Annapurna Labs & Maen Suleiman, Amazon

Running distributed AI workloads in production requires solving three problems: package compatibility, hardware abstraction, and network configuration. AWS Neuron Deep Learning Containers (DLCs) address all three by providing open-source, production-ready images for Trainium and Inferentia.

This lightning talk shows how DLCs eliminate common failure modes. We'll cover three layers: First, how DLCs solve dependency hell by versioning PyTorch, Neuron SDK, XLA backend, and PyTorch PrivateUse1 dispatcher together as a tested contract. Second, how Dynamic Resource Allocation (DRA) in Kubernetes abstracts hardware complexity—enabling Neuron core slicing, multi-tenant workloads, and topology-aware scheduling without manual device mapping. Third, how pre-configured EFA drivers settings ensure zero-copy data movement, avoiding silent performance degradation that can cost 10x throughput.

We'll demonstrate scaling from laptop to 32-node cluster using the same container image and simple Kubernetes manifests.
Attendees will learn how to eliminate weeks of setup time, achieve 65-80% cluster utilization, and deploy workloads confidently. We'll share the GitHub repository and extension patterns.

## Transcript

*1,628 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=0s)** How many people are deploying serving models um at scale? And I'm talking about scale, not not experiment, like hundreds of users. Okay. And um and uh how many times So, there is one, so I'm going to just going to talk to you, so um how many times did you have to uh work through the process of deploying it from the point where the researcher um it's ready until it runs uh efficiently. Exactly. Exactly. I mean, normally, I would uh I would like Maybe maybe in few years, many people will raise their

**[0:48](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=48s)** hands, and they will be able to share more pain. But uh but but essentially um as an experienced model uh uh uh um building model serving uh internally, we faced uh uh issues, challenges, specifically around the that uh that point, and what I'm going to share with you today how we are think we are trying to uh to solve it. Again, for those who have just joined, my name is Yaav Biran, and I'm a customer engineer in the Annapurna ML team over at Amazon. So, in the next 10 minutes, uh I will show you how to minimize the infrastructure tax uh this in AI deployments. And distributed AI is a

**[1:37](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=97s)** mouthful uh uh um statement, but the point is how you take a single serving, a single um unit single compute unit that serve the model, and expand it multiple nodes across network, etc., with and and this is specifically on the infrastructure, right? I'm focusing on the infrastructure, not so many on the specific platform, whether it's VLLM and other. Okay? So, the talks that I'm referring to starts at build time dependency conflict. It continues in deploy time with hardware complexity, and then it compounds when you need to scale out to multiple instances. And and

**[2:26](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=146s)** the reason that it's I'm talking about the scale out, I'm referring to where you want to take a tensor that sits whether it's By the way, everything I say here can can be valid also to GPUs. Uh but but I'm in in in the neuron context, every bit that you have on the neuron core that you want to transfer to a remote neuron core, that will require some configuration. talk uh through today. The solution will be DLC, deep learning containers. It's a project that we built for build time. Neuron DRA, DRA stands for device resource allocation. This is a Kubernetes construct. It's a new construct Kubernetes community

**[3:15](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=195s)** developed for all accelerated compute, GPUs included, and and and then and other network components. And so and and then yeah, so we're going to talk about that in a second. Okay? So, these are This is the problem, right? to the solution, that's the that's the the problem. The first part is the dependency complexity. For those who tried to use neuron, but also to be fair, other with other accelerator on on GPU, there is a lot of moving parts in terms packages. In our case, we have the Neuron SDK, the Neuron back back end, the PyTorch, and other libraries. They all need to work together. For

**[4:05](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=245s)** those who participate in the previous session, we are trying to minimize that friction by going native. uh with the PyTorch community, but it's not always the case, and for that, we added this this part, right? So, if you have a version version, sorry, mismatch, that will cause the unexpected issues during your build, and and so on. Second one is the hardware complexity. We are now at this today, we have Inferentia 2, we have Trainium 1, we have Trainium 2, we have Trainium 3. Same same story you can tell about GPUs with L4, L4TS, P.

**[4:54](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=294s)** Uh so so there is a lot of hardware complexity that is that is coming, and how do you know how to schedule the work the specific work to a specific hardware, especially when you when you run the infrastructure from the guy the guy that runs the infrastructure will not know every specific option. And then the third one is the network right? So, when you want to expand whatever you have on a single box, how do you expand it on on network, and this is not just a standard scale out exercise. It requires a little bit more details. So, the results of this problem is that ML practitioners like yourself are

**[5:43](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=343s)** spending time understanding those topologies and instead of serving those models and uh benefit So, the the solution here is a is a three-layer. I'm I'm starting from here. We have a project called the Neuron deep learning containers, right? That we are managing with that we are managing ourselves and our partners over at the uh and that are here today. And and and we add all the all the packages and basically we are creating a tested contract with with you. So, um so you don't have to start building everything from the from the beginning.

**[6:32](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=392s)** In the middle, if you is you we are adopting a like other vendors, including Nvidia, a dynamic resource allocation that abstracts away the hardware complexity. The Neuron DRA drivers enables the Kubernetes native scheduling where where are defining those templates and I'm going to show you an example of that template, right? And then basically you are as the as a as the practitioner, the scientist, the engineers are basically just reference them and and use them. So, we are abstracting away those those uh semantics. And at the top, we have EFA. EFA stands for elastic fabric adapter, which is the Amazon way of saying

**[7:23](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=443s)** InfiniBand, okay? For those who use other other platform. And so, this InfiniBand requires also an extra configuration that makes you are are uh checked. So, let's look at each layer. This is just an example. This is our VLLM and DLC, right? And this is just an example of what we what we have. It's a It's a It's It's It's a lot It's It's a cognitive load that you need to take care of that. And and you don't need to, right? You don't need to. What you need to do basically is just pull the the choose the more the DLC that the deep learning containers from a GitHub, use it, and uh

**[8:14](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=494s)** extend it. We are also open-sourcing the Dockerfile, so you can you can customize it yourself. The key insight here is that you don't you don't need to debug compatibility and start deploying the models with the with the specific asset. On Now, I'm going I'm I'm double-clicking on the on the second problem, which is abstracting away the hardware complexity. This is what you have before the array. So, for those who take the picture, this is not a good example. It just show you that how difficult it is. I'm just for for those who are the Kubernetes construct, you need to specify node selector, anti-affinity, and affinity, basically telling the the

**[9:02](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=542s)** scheduler what to do and what not to do. Okay. And so, we're moving away from that. So, what we want to do instead is you the ML ops will abstractions of each instance, right? So, for example, here we are saying, "I'm going to use four four four devices, right?" These four devices, I'm not going to tell I'm not going to ask the the the developer to know about all the details that I showed before. It will be allow you to specify the the attributes that we are publishing and you as the as the scientist, all you need to do is just specify the template, right? And And why is that? It's It's important because

**[9:50](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=590s)** that if I'm If I'm the ML ops, I'm going to de- This is the common pattern. I will define four types of claims, small, medium, large, extra large. So, you don't have to worry about all the weird things that I wrote here, okay? All you need to do is just specify it. And this is the the DLC as an example. That's all. The The third thing, which is super important, if you want to have an EFA, right? If you want to do disaggregate inference, for example, right? And you want to move a tensor value from one machine to another machine, you need to make sure that the neuron device or device are in with close proximity to the fabric that is going to run. This is

**[10:39](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=639s)** also valid to other to other platforms, right? So, if you don't do it, it will find a a different device, but it will do a cross NUMA traffic and that will cost a a that will cost in throughput. So, instead, what you have to do, same approach with the claim template, we're extending it and you basically add another a another request here. So, and and what we are doing, what the EF what the DRA will do, the component that runs within Kubernetes, it will make sure that neurons that you ask here will be in close proximity with the four EFA, basically on the same NUMA. Okay. And I don't think I have time for for for this thing, but that's basically

**[11:27](https://www.youtube.com/watch?v=SfQ4Ho2TC3g&t=687s)** the Kubernetes the Kubernetes flow. Treats and the with LC 3D LC as the tested contract, right? So, don't have to don't be don't walk too much on the on the build complexity. Use the array for the right abstraction boundary with your ML ops. Large extra large t-shirts t-shirts that you have also the network DRA in place to to have this to have this colocation correctly. Thank you very much.
