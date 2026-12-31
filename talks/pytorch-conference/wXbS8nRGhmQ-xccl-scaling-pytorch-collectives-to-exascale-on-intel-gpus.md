---
id: wXbS8nRGhmQ
title: "XCCL: Scaling PyTorch Collectives to Exascale on Intel GPUs... - Panagiotis Kourdis & Tanima Dey"
slug: xccl-scaling-pytorch-collectives-to-exascale-on-intel-gpus
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Panagiotis Kourdis", "Tanima Dey"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:41:28Z
video_id: wXbS8nRGhmQ
url: https://www.youtube.com/watch?v=wXbS8nRGhmQ
youtube_url: https://www.youtube.com/watch?v=wXbS8nRGhmQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# XCCL: Scaling PyTorch Collectives to Exascale on Intel GPUs... - Panagiotis Kourdis & Tanima Dey

**Panagiotis Kourdis, Tanima Dey**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=wXbS8nRGhmQ) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

XCCL: Scaling PyTorch Collectives to Exascale on Intel GPUs with TorchComms - Panagiotis Kourdis & Tanima Dey

At the 2025 PyTorch Conference, TorchComms was introduced as a next-generation distributed communication library for scalable, fault-tolerant, heterogeneous AI training. XCCL extends that vision with native Intel GPU support through a new in-tree backend built on Intel’s oneCCL library. This talk covers XCCL’s journey from backend integration to validation on Aurora, Argonne National Laboratory’s exascale supercomputer. Running TorchTitan and other AI workloads, XCCL achieved over 90% scaling efficiency across thousands of nodes, demonstrating reliable large-scale PyTorch training on Intel GPUs. We will highlight key engineering innovations, including a stream-ordered asynchronous execution model that overlaps computation and communication for improved scalability and utilization. We will also discuss bridging gaps between PyTorch collective semantics and oneCCL, plus the CI and testing strategies combining mock-based validation with real Intel hardware testing.  Attendees will gain practical insight into building a production-grade PyTorch accelerator backend. We will also compare XCCL with NCCL and RCCL and share lessons learned from deploying XCCL at exascale on Aurora.

## Transcript

*1,509 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=0s)** Hello everyone. My name is Panos, with Tanima, we are going to present we are part of Intel's PyTorch distributed team. And we are going to present about XCCL and how we scale PyTorch to exascale with Intel GPUs using TorchComms. Uh I believe some of you are aware of the backend for XPU devices for Intel GPUs. There is a corresponding distributed backend for doing distributed communication within Intel GPUs called XCCL. It's already part of upstream PyTorch for some time now, and we have used it to scale up from single node up to exascale class AI infrastructure with supercomputer that will be uh give a brief overview later.

**[0:49](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=49s)** Uh Moreover, we use XCCL backend to support all the LLM stack from Torch Titan pre-training, fine-tuning, and also the serving frameworks. Popular serving frameworks like vLLM and S Lang. And also one of our key objectives is to make the user have a nickel like experience where everything works out of box. You just change the backend name that is and everything in the script was works out of box without any any further changes in your in your script. Uh we have used this software stack with with the XCCL backend in the Aurora supercomputer. Uh it's a exascale level system, and there have been a lot of AI for science

**[1:39](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=99s)** using this system that has reached also the ACM Gordon Bell Prize finalist stage, which is considered similar to if I make an extreme connection like Nobel Prize for supercomputing this this award. In addition, last year Meta announced the TorchComms library, the new collect communication support that's going to take over the legacy CDN the infrastructure. And we have already a production ready implementation in upstream torch comes that we we will share the results later. To give you a brief overview how XCCL backend works in torch comes we

**[2:26](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=146s)** leverage 1 CCL which is our communication library similar to nickel. It has a light C API layer where it's happening under the hood all the calls use giving bare metal performance. 1 CCL does all the heavy lifting detects the topology scale up scale out then all the collectives work for for any configuration that your system is configured. As of now torch comes with the XCCL backend is sub is delivers the full collective communication library all the ops from synchronization ops to reduce reduce operation point to point and and all to all

**[3:14](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=194s)** type collectives. We have also enabled in the upstream torch comes once you if you are in the same making PRs everything goes through the Intel hardware also that we have support there for validating that all the PRs are functional and pass through our Intel hardware. Both on Intel client it's upstream already both on Intel client and data center platforms are being validated in currently. And we use this stack to do end to end training with high scaling efficiency and proven convergence. We will share some results at the that was later of this talk. In this slide going to give a brief

**[4:04](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=244s)** overview of the Aurora system. Uh it's a system that was delivered about around 1 year ago for open research. It's uh it's more than 10,000 nodes. It's a dual socket system with two CPUs per node and in total there are like more than 60,000 GPUs. And the node configuration is basically you have eight uh six GPUs Intel Data Max series which are which are consist of two independent tiles where you can use to uh as independent GPU device. So, you have a total of 12 independent tiles you can use as GPU devices having maximum 12 franks on every on every device and we use this platform for our as our vehicle for proving TorchCom

**[4:53](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=293s)** scaling uh with uh with the XCCL backend uh because it has a lot of uh bandwidth and performance that allows this kind of training and proving convergence at large scale without any issues uh NANS or other hangs or other types of failures at large scales. Uh I'll now hand it over to Tanima where she's going to give some training results and scaling observability on the on the Aurora supercomputer. >> Thanks Panos for the introduction and the context for TorchComs and XCCL backend. Um so, we evaluated um

**[5:43](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=343s)** the TorchComs and its scalability based on two use cases. So, the first use case is a simpler DDP based model Cosmic Tag it's one of the CNN based image segmentation model from astrophysics research from Argonne Lab. Um we enabled the PyTorch DDP training using the TorchComms backend using for training into precisions, the single precision FP32, and then mixed precision training using BFloat16. Um so we have demonstrated the convergence for this model training in both of the precision, uh reaching about 80%of uh accuracy. And uh we also have evaluated the

**[6:34](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=394s)** scaling part of uh of these uh distributed, you know, the DDP training on thousands of uh nodes from Aurora supercomputer. Um so we were able to scale this model in both precisions up to um 2,560 nodes. Um so which translates more than almost 31,000 ranks or processes. Um so for this particular configuration, we were able to use all the 12 cores on all these nodes and um demonstrating, you know, the scaling efficiency of uh a large-scale distributed training. So in the chart on the right-hand side, we are showing the scaling efficiency of this model um using um the TorchComms

**[7:25](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=445s)** backend. So it's using in this scale-out configuration. Um on the x-axis, we are showing the number of nodes being used for the training in these two um precisions ranging from 1 to um 2,560 nodes. Um and then on the y-axis, we have the scaling efficiency. Basically, how the scaling efficiency is calculated, you have for n number of nodes, you have the average throughput, which is normalized with respect to one node, um and then you just uh do in terms of percentage. So we can see that as we scale from 1 to thousands of node, we are able to maintain, you know, XCCL backend using torch comms is able to maintain about 90%of scaling efficiency.

**[8:15](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=495s)** Our second use case um includes the Llama 3 8 billion model from torch titan implementation. Um in this study, we wanted to uh measure the parity for uh torch comms based XCCL backend with respect to C10D based backend. So, um we have measured um the both the functionality side using, you know, convergence test and then the performance scaling side. Um so, we are using here in these results, we're using Llama 3 8B model using the base FSDP2 configuration. Um we are not exercising any parallelism here, but parallelisms are functional using the backends. Um and um the convergence both the convergence and performance evaluations

**[9:04](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=544s)** were using the same C4D uh C4 data set that is uh default um uh comes with the Llama 3 model. So, on the left-hand side, um we are showing the convergence loss trend. Um so, the both the C10 it's it's uh the C10D FSDP loss trend and the torch comms based uh loss trend, they are overlapping. So, torch comms based torch com torch comms based XCCL backend shows the same loss trend as the as the default backend. And then on the right-hand side, we have the similar um results as cosmic tagger um showing performance scaling in the scale out configuration um showing uh the scaling efficiency from

**[9:52](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=592s)** one to up to 128 nodes. And then um two set of bars for each uh number of nodes. Um so, here you can see that the C10D based performance um scaling efficiency is the same as, you know, torch comms. So, torchcoms has the same functional and performance parity with respect to the default C++ D based backend for XPU devices. And so, this is just to summarize RCCL is the backend that extends the torchcoms backend interface that is used for nickel and glue and it's using the one C CL API library calls underneath to

**[10:40](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=640s)** provide all the basic collectives that you need to run any LLM codes in on the Intel XPU devices. Moving forward, we have plans to enable some advanced communication feature like fault tolerant feature feature and you know, RDMA features. We are currently migrating the RCCL backend from torchcoms base implementations to upstream core pytorch as the next generation as an RCCL 2 backend. We also have another talk on RCCL on Aurora on exascale computing. Sam will be talking on the Sam has a talk on this tomorrow

**[11:30](https://www.youtube.com/watch?v=wXbS8nRGhmQ&t=690s)** at 5:30 and we also have a number of posters out in the on the hall. You can learn more about the RCCL backend and some of the more work on on the pytorch ecosystem if you're interested. Okay. I think that's all we have for today. Any questions? Please let us know. We'll be happy to answer.
