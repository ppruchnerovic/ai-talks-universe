---
id: 8K8uElgHP4U
title: "Faster LLM Serving Startup with fastsafetensors - Takeshi Yoshimura"
slug: faster-llm-serving-startup-with-fastsafetensors-takeshi
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Takeshi Yoshimura"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:40:18Z
video_id: 8K8uElgHP4U
url: https://www.youtube.com/watch?v=8K8uElgHP4U
youtube_url: https://www.youtube.com/watch?v=8K8uElgHP4U
tags: []
topics: ["Enterprise adoption & strategy", "Inference, serving & GPU infra"]
transcript: true
---

# Faster LLM Serving Startup with fastsafetensors - Takeshi Yoshimura

**Takeshi Yoshimura**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=8K8uElgHP4U) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Faster LLM Serving Startup with fastsafetensors - Takeshi Yoshimura

As models grow, startup time has become a bottleneck for PyTorch inference systems like vLLM. A large model can take minutes to load, which slows down experimentation, deployment, autoscaling, and failure recovery.

This talk presents fastsafetensors, an open-source library that accelerates safetensors checkpoint loading. fastsafetensors treats loading as a data-movement problem: it removes per-tensor copies, coalesces fragmented I/O, and skips host staging. The result is 4.8x to 7.5x faster model loading and up to 28 GB/s of NVMe read throughput. It already plugs into existing LLM serving systems, for example:

`vllm serve Qwen/Qwen3-0.6B --load-format fastsafetensors`

We will highlight community contributions that have transformed fastsafetensors from its original NVIDIA GPU-specific loader into a portable framework: parallel loading, 3FS integration, ROCm support, a universal wheel with runtime CUDA/ROCm detection, Windows DirectStorage exploration, and unified-memory support.

Attendees will learn how fastsafetensors works and how to make model loading fast, portable, and practical.

URL: https://github.com/foundation-model-stack/fastsafetensors
PyPi Downloads: 1.3M (May)

## Transcript

*1,676 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=8K8uElgHP4U&t=0s)** All right. Good afternoon everybody. My name is Thomas. I'm speaking today on behalf of Takeshi Yoka Yoshimura about faster serving with fast LLM serving startup with fast safe tensors. To set the stage, why this is important or what I'm talking about is everybody or most of you might have seen a screen like this where you try a small screen like this, but I hope you can read it, where you try to spin up a VLLM instance with a particular model. In this case, it's a Qwen 3.8 20 se- 3.8 model. And what you see here is actually at the bottom, this is the relevant piece, and this is the loading of the weights of the model. In this case, it's using the safe tensors, and as you can see the the

**[0:49](https://www.youtube.com/watch?v=8K8uElgHP4U&t=49s)** loading is progressing, and roughly at 50%it is taking a couple of minutes. And this is particularly becoming a problem if you have a workload that very dynamically needs to spin down and spin up, so scale up and scale down your server instances because in such a scenario you would have always have to wait a couple of minutes until your server is actually ready to serve any model. To illustrate this, or to set the stage right, this is one benchmark that we did, or that in this case the team did, on the DGX Spark on the left for the TP 1K where the safe tensor is in purple color. And as you can see, the load time for this News Glimmer 30 billion model takes about 6 minutes, or 6 plus minutes. And for a Qwen 3.8 model that you saw before, it takes about 6

**[1:38](https://www.youtube.com/watch?v=8K8uElgHP4U&t=98s)** minutes. On the other hand, even for TP2, in this case with two nodes connected with the ConnectX 7, the load times is also on the order of a couple of minutes. And you actually want to bring down this load time to a couple of seconds. And this is what fast safe tensors gives you. So in this case, this orange bar here is very at the bottom because the load time fast safe tensors is only a couple of seconds for every of those models. So, what is fast safe tensors actually? And it already is in the name. So, as the name suggests, it's a fast version of safe tensors. Safe tensors is a term that you might be familiar with. This is a common storage in which you can save tensors for your LLM model. In particular, on Hugging Face, there is

**[2:28](https://www.youtube.com/watch?v=8K8uElgHP4U&t=148s)** roughly 50%of the models use or come with safe tensors for their for their weights. And it is an open library, but actually it has a couple of downsides. And therefore, the safe fast safe tensor library was developed, which initially released at 0.5 in October, already received 2 million downloads per accumulative over this period of time. It is integrated in v LLM, so you can issue v LLM serve using the {dash} {dash} load format fast safe tensors, and then it just works out of the box for you. Now, what is the safe tensors? And then afterwards, I can explain to you what the fast safe tensors is. The safe tensors is a very simple and efficient

**[3:16](https://www.youtube.com/watch?v=8K8uElgHP4U&t=196s)** file format for checkpoints. It basically consists of a header. This goes first, and then the body. And the header contains meta information of the tensor tensors that are stored. For example, it contains which tensor it is, in this case tensor A. It contains the D type of this tensor, in this case Bfloat16. It contains the offsets where the data is actually stored within the file. So, it contains two pointers basically into the body of the file. It contains the shapes, which then can be used to compute the strides and so on. And it contain can contain multiple of those tensors. So, there could be tensor B with the metadata. There could be tensor C, tensor D, and so on. However, the safe tensors did use a sub-optimal deserialization process. In a sense, it used mmap, which caused high

**[4:08](https://www.youtube.com/watch?v=8K8uElgHP4U&t=248s)** host memory pressure on a Linux system because what happened is that every tensor was loaded sequentially. So, it was a sequentially loaded into the host memory and from the host memory put on the device the tensor by tensor. This changed with recent versions. So, the recent 0.9 release candidate 1 introduced a new feature what's called prefetching where this strict sequential order is also relaxed. Now, to this fast safe tensor library. The key design of the fast safe tensor library is that actually you don't have to do the sequential nature anymore. So, you don't do tensor one, then put it on from the host to the device, and then tensor B and so on, but you can rather do this all in parallel. So, the mmap approach is not needed any

**[4:57](https://www.youtube.com/watch?v=8K8uElgHP4U&t=297s)** longer. Also, it contains a extensible copier interface, which means that you can per your hardware, per your specific hardware, can use different ways of copying chunks from your safe tensor file down to the device. And this is extensible, so it really depends on on the hardware system that you can have. Furthermore, the sharding of this library, so if you have a model that is sharded, which is the typical use case of an LLM model, the sharding can happen on a device-to-device fashion, meaning that you can use NVLinks to speed up your communication between the devices. There have been optimizations, so this library I have to say is an open-source library published in this case by IBM.

**[5:45](https://www.youtube.com/watch?v=8K8uElgHP4U&t=345s)** You can use it. It's it's in the open, and it contains optimizations for various different platforms. It contains optimizations for GPU direct storage from Nvidia. It contains AMD ROCm hip file unified memory system for the DGX Spark architecture and many more. Also, there's a plan to support IBM's accelerator which is the Spire, which might have heard of. So, putting all of this together and also considering the latest SafeTensor 0.9 release candidate one, instant tensor 0.2.1 which is another alternative approach for a faster SafeTensor version and this fast SafeTensor 0.5, this is what has been measured. For the TP1 case, so tensor parallel one,

**[6:34](https://www.youtube.com/watch?v=8K8uElgHP4U&t=394s)** all of those variants bring the load down time down to on the orders of seconds. So, from minutes down to seconds, which is quite impressive and quite nice result. However, there are still differences that have been observed. In particular, the fast SafeTensor in this case still has a slight edge with being couple of seconds faster than the than the others. This is though model specific, so you can see that for the news model, the situation is slightly different than for coin 3.8. For TP2, it shows a similar picture. So, also when scaling to multiple nodes in this case, so to two nodes, the situation is similar. You reduce your load time down from initially a couple of minutes down to a couple of seconds. Same trends appear not only for the DGX

**[7:22](https://www.youtube.com/watch?v=8K8uElgHP4U&t=442s)** Spark, but as I mentioned before, there have been optimizations for other hardware architectures as well, in particular A100s and H100s, and they all show very similar trends. So, summarizing what has been done in this fast SafeTensor, SafeTensors is a great format to store model checkpoints. It is widely used and it's a great format. However, it had downsides when it comes to actually using it and loading the tensors from the SafeTensor format. This is where fast SafeTensors comes in. It's an open source library published under this link, so please feel free to check out the code here. It enables the load time to be reduced from a from the order of minutes down to the order of seconds by leveraging the actual low-level hardware

**[8:10](https://www.youtube.com/watch?v=8K8uElgHP4U&t=490s)** infrastructure. So, the NVLink communication or sp-or fast NVMe SSD drives. It works across many hardware architectures, like AMD, like Nvidia, or as well as IBM's Power architecture. If you have any questions, feel free to reach out to Takeshi or any of the other authors of this work. And with this I make it the end, and thanks for your attention. Sure. >> Okay. >> Yeah. Um does this support SG Lang as well? >> Yes. So, the fast safe tensors is integrated into VML. You can use it with this {dash}{dash} load {dash} format fast safe tensors, and also the equivalent exists for SG Lang. So, it's

**[8:59](https://www.youtube.com/watch?v=8K8uElgHP4U&t=539s)** integrated into both. >> Is it hardware specific? >> I'm sorry? >> Is it specific for some hardware? You mentioned Apple. Does it support that? >> Well, it supports various platforms. >> Is the speedup coming from during the DMA directly from the NVLink? >> So, the speedup is coming from multi- multiple different aspects. The first one is that you don't do it sequentially, so you don't load the tensors one by one. This is one source of the speedup. The second source is that if you have sharding, you put the entire tensor on one device, and then use the device interconnect to do the sharding, so the NVLink part. This is one aspect. And the second one is that when you copy the chunk to a

**[9:48](https://www.youtube.com/watch?v=8K8uElgHP4U&t=588s)** GPU, you use a library called DLPack to directly instantiate the tensor on the device without any without any overhead from the CPU side as well. So, there's actually three sources of of speedup. There There is a paper Yes, there is So, if you go to this repository, you will also find a paper to an archive pre-print where there's a breakdown and there's more detailed description on this approach. Thanks. Go ahead. No, the format is the same. So, the format is yeah. So, you can use the safe

**[10:35](https://www.youtube.com/watch?v=8K8uElgHP4U&t=635s)** tensor format just it's a different way of loading. The format is the same. And I think we are on time. Thanks, everybody.
