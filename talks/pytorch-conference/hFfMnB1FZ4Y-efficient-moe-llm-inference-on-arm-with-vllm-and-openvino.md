---
id: hFfMnB1FZ4Y
title: "Efficient MoE LLM Inference on Arm with vLLM and OpenVINO - Abhishek Jain & N Maajid Khan"
slug: efficient-moe-llm-inference-on-arm-with-vllm-and-openvino
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Abhishek Jain", "N Maajid Khan"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:41:31Z
video_id: hFfMnB1FZ4Y
url: https://www.youtube.com/watch?v=hFfMnB1FZ4Y
youtube_url: https://www.youtube.com/watch?v=hFfMnB1FZ4Y
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Efficient MoE LLM Inference on Arm with vLLM and OpenVINO - Abhishek Jain & N Maajid Khan

**Abhishek Jain, N Maajid Khan**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=hFfMnB1FZ4Y) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Efficient MoE LLM Inference on Arm with vLLM and OpenVINO - Abhishek Jain & N Maajid Khan

vLLM is a key PyTorch Foundation component for high-throughput LLM serving via continuous batching, prefix caching, and chunked prefill. Efficient CPU deployment is vital for scalable AI but challenged by dynamic sequences, large KV caches & matrix ops. Unlocking vLLM potential on Arm CPUs demands deep hardware-aware optimization
We optimized vLLM with the OpenVINO backend for Arm CPUs, adding SVE-optimized SDPA & Paged Attention, U8 KV-cache quantization to reduce memory bandwidth, op-fusion to minimize data movement & KleidiAI integration with optimized threading for efficient 8/4-bit inference
Building on this inference stack, we target MoE models, hindered by varied expert sizes and memory bandwidth bottlenecks. We introduce a NUMA-aware GatherMatMul operator that fuses dynamic token/expert selection(gather) with MatMul, leveraging KleidiAI for 8/4-bit execution. It consumes indexed data directly, eliminating temp buffers & scaling efficiently to dual-socket systems
Benchmarks on AWS Graviton3e show ~2x throughput on GPTOSS/Llama models. In this talk, we present the unified stack integrating runtime, graph & Arm-tuned kernel optimizations for efficient, scalable LLM/MoE serving

## Transcript

*1,756 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=0s)** Good evening, everyone. I'm Majid. I work as a software tech lead at Visual Research India. Today, I'll be talking about efficient mixture of experts and element friends on arm using VLLM and OpenVINO. As we know, traditionally in open source, the VLLM comes with stock PyTorch as the back end. What we're trying to do is integrate OpenVINO into VLLM, which offers us as a different option for inference on arm CPUs. So, as you can see in the slide, we have divided the whole flow into three main components. The first component is the VLLM itself. The second is the connector, which we have built in. And third is the OpenVINO runtime itself. So, let's start with VLLM, right? So, VLLM has three main stages. The first is the API server. This is where the serving begins. It up-takes the input

**[0:50](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=50s)** tokens, starts processing the inputs. And then you have the engine code, which has the scheduler that schedules different inputs and starts processing one input at a time. And we also have the KV cache manager that takes care of the KV caching. And then we all have the worker node, which is responsible for loading the model and executing the inference. Let's come to the second part. That's where we have put in VLLM OpenVINO connector using OpenVINO as the platform. So, this also has three stages. One is the platform initiation stage. That's where we initialize OpenVINO as a back end into VLLM and register it as an option. We also have interfaces. That's where we let OpenVINO know how it can connect with VLLM and start using OpenVINO

**[1:37](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=97s)** features. And then we have the model loader where OpenVINO loads the model and starts connecting with the OpenVINO runtime. If we come to the final part, the OpenVINO runtime, here OpenVINO converts the model into OpenVINO IR. It's an intermediate representation, which is device agnostic, which could be used for any hardware or And then we have neural compressor framework which offers advanced compression techniques like pruning, quantization where you can reduce your model to a lower precision. So once you have your lower precision IR, that's where you dive into device specific optimizations. First we have graph transformation where we apply techniques like operator fusion, control flow optimization

**[2:25](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=145s)** for your architecture. For example, in our case it's arc 64. And then we have optimal kernel selection which selects the best of the kernel from the available kernels. Coming to arc 64 operators, we have three different kernel libraries. First is the ACL which is the arm compute library. We also have one in it where we have put in advanced digit kernels for arc 64. And now we have a plaid AI which where we have put in micro kernels for different intrinsics. And it also supports multiple data types starting from F 32 to N4. And you can scan the QR where you can see our PR where we we have enabled VLLM on arm CPUs.

**[3:15](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=195s)** Now let's talk about the optimization that we have put in the open in the framework. We categorize the optimizations into two categories. One is the linear layer optimization and the other one is the attention layer optimization. In linear layers, we have put in kernel selection based on the hardware support. So it selects the best of the kernels from available kernels. We also have support for lower precision formats now which are in data in for using plaid AI. We also have put a fuse packing and execution. As you can see to the left, we kind of pre-pack the weights in advance. And we are using the plaid AI in for an integer kernels for inference. As we know plaid AI are the micro kernels, they don't have their own threading. So we are using Intel's one TBB threading library to kind of bring

**[4:04](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=244s)** multi-threaded execution to Clari i micro kernels. And then we have attention layers. Uh first we had to enable page attention to make VLM work with OpenVINO. The previous one was a standard attention. This is the first optimization we're putting. Once we have the page attention, we put vectorized neon SV kernels for the page attention that can take advantage of the hardware features that we have in the CPU. And then we also have supported KV cache using unsigned in date, which is very important for, you know, computing the cache. There are two aspects here. One is computing the page attention itself and one is to compute the KV cache. And as you can see, we have this pull

**[4:52](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=292s)** request merged into open-source OpenVINO product. So, this presentation also focuses on our strategy to optimize MOE models on CPUs. As we know, the traditional transformer model kind of enables all the parameters, right? All the weights. But then with MOE, what you get is the router mechanism where you get to choose the experts, the right expert for that token, and then the generated output. So, this has two benefits with CPUs in general. One is the sparse activations like you see, you only activate the experts of the weights that are required for that specific token to be inferred, which means you don't have to compute the whole model or the whole model weights that are loaded into the RAM. And then you have the memory capacity.

**[5:39](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=339s)** We all know memory is expensive, and GPU has this, you know, issues with the VRAM. But then CPUs generally have better memory, and as you know, with MOE, though you're just inferring the right experts to get the output, you should you still have to load the full model into the RAM. That's where CPU, you know, come handy. What are the opportunities that we have here, right? First is the model development itself. So, you can work on MOE layer uh so with something as simple as Python, which is very easy to write and code. Uh you can have abstraction and modularity layer, meaning uh the features that you put in could be hardware agnostic or architecture agnostic, which means this could be used by any architecture uh for the target hardware. And then you also have a lot of

**[6:25](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=385s)** performance tuning opportunities here, like op fusion, pattern matching, cache locality, and constant folding. So, now I'll dive dive deep into the kind of optimization we have put in for MOE. Before that, I would like to highlight the executor design, which OpenVINO offers with NUMA streams. A lot of CPUs that come today come with NUMA architecture. Uh so, first I'll talk about the OpenVINO CPU plugin, which has the capability to detect the CPU topology and organize available cores. And then it does the stream allocation, right? So, it knows uh I have these many NUMA nodes, right? Uh for these many sockets. Now, it assigns streams per NUMA node, and then it pins to the core groups. And then you have the memory manager

**[7:13](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=433s)** that kind of does the memory partitions per core group, meaning each NUMA node has its own main memory. Uh you get very good performance if the NUMA node is accessing its own memory and not trying to access something from its subsequent NUMA's uh memory. And this is taken care by the memory manager. The final optimization is the fully connected executor, uh where uh it manages the weight pre-packing and splitting across NUMA nodes. As you can see in the slide towards left, uh in the purple, you have activation, which are your input uh tokens. You have a scratchpad, which is a temporary buffer uh for doing the memory calculations. And as you can see the dark blue, you have the weights, which are already pre-packed by OpenVINO. And that's where you don't have to compute the weights at the run time. You

**[8:01](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=481s)** already have it pre-packed. You can keep inferring uh per token. So, this architecture really helps uh uh to scale, you know, uh inference on CPUs in general. So one of the last optimization I would like to talk about is the gather matmul fuse operation for mixture of experts. Uh so as you can see towards left before transformation, let's just assume there are, you know, 10 activations that are coming in. And per each MOE layer, you have lot of experts which you can pick from. And usually we just pick one expert per layer, right? Uh for an any FFN. Now uh before transformation, you would have had to multiply each activation to the right expert per layer, and then you

**[8:49](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=529s)** have the router filtering, and then you get the output. So what happens after our transformation is that first is independent expert pre-packing. So we pre-pack all the weights independently uh well in advance. And we just use the same pre-packed weights uh during each inference at the run time. That's the first optimization we put in. A second second optimization is the routing-aware execution. Uh as you can see uh the executor uses the routing information uh to kind of cache the activations. For example, let's just say out of this 10 uh input prompts, six input prompts have same expert that it's picking up. So you can kind of gather all these input activations, and you can multiply with the pre-packed weight which you already

**[9:36](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=576s)** pre-packed well in advance. This helps a lot in terms of compute. Uh you can do the same thing much faster. And once you are done computing uh your pre-packed weights with the gathered activations, you scatter back the outputs back uh for that inference. So this uh both features uh were merged into uh OpenVINO as part of uh gather matmul fused uh you know, optimization. So uh we benchmark the results on AWS Graviton 3 hardware. Uh, it's a 64 core VCPU. And the model we use is the GPT voices 20B. And the software is what we have integrated with VL and the OpenVINO backend with VL. So, as you can see, uh, before

**[10:24](https://www.youtube.com/watch?v=hFfMnB1FZ4Y&t=624s)** transformation, uh, the throughput was 40 token per second and we went up to 250 TPS after transformation. And we also have 3.6 x reduction of TTFT. And uh, 6.2 x reduction in TPO T. Uh, so yeah, uh, all these optimizations have really enabled, uh, in uh, inference on arm. And uh, yeah, that is all I had uh, for today. If you have any questions, uh, happy to take.
