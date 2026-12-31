---
id: JODK1b5ZHz8
title: "From Chips to Clusters: Open-Source Simulation for LLM Serving at Scale | Zhenhua Zhu"
slug: from-chips-to-clusters-open-source-simulation-for-llm
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhenhua Zhu"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-09T18:34:36Z
video_id: JODK1b5ZHz8
url: https://www.youtube.com/watch?v=JODK1b5ZHz8
youtube_url: https://www.youtube.com/watch?v=JODK1b5ZHz8
tags: []
topics: ["Classic ML & data science", "Inference, serving & GPU infra"]
transcript: true
---

# From Chips to Clusters: Open-Source Simulation for LLM Serving at Scale | Zhenhua Zhu

**Zhenhua Zhu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=JODK1b5ZHz8) · [Conference site](https://www.lmsys.org/)

## Description

A kernel benchmark alone can miss what happens when a scheduler batches requests or an interconnect fills up. Zhenhua Zhu presents Uni3Sim, an open-source simulator that places compute, memory, and communication on the same timeline as an SGLang serving workload.

Zhu compares predicted and measured latency on several accelerators, tests where high-bandwidth flash helps, and replays a serving trace to show how a cluster design affects GPU utilization.

Chapters
00:00 Designing beyond the individual chip
02:04 From chip design to cluster design
02:52 What Uni3Sim models
06:36 Predicting kernel performance
08:28 Why the serving runtime changes latency
10:56 Modeling high-bandwidth flash
13:10 Modeling scale-up and scale-out communication
14:44 Replaying a serving trace

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,235 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=6s)** So welcome. >> Yeah, thanks for the introduction. Uh hi everyone. My name is from Tsinghua University and it's my great honor to be here to introduce now our recent work. The title is from chips to clusters and in this talk I will introduce now open source simulator for the serving at scale. So currently we are seeing the explosive growth of the model parameters and the token demand. And the large growth have drive the computer systems to move from one single chip to one machine to one super pod and to entire clusters. So what is the next step for the future computer systems? So can we further improve the performance of the next generation of computer systems? Currently the conventional computer architectures

**[0:53](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=53s)** face several aspects of the memory walls, compute walls and bandwidth walls. Fortunately we have many new techniques. For example for the compute parts we have wafer scale engine, processing memory and data flow accelerators. And for the memory parts we have 3D stack DRAM, high bandwidth flash and in super pod we have the large scale memory pool. And for the interconnect part we have the optical and electrical hybrid interconnect and currently we can also build a large scale super pod to share a large scale up to men. So we believe that this new techniques will pave the way for the next generation cluster design. So here I list some state of the art super pod design. Different companies

**[1:41](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=101s)** use different compute chips, memory technologies and interconnect protocols to build their own super calls. But the compute, memory and interconnect are diverse. For such diverse design can we automate the cluster design like the chip design in EDA. I think this is a very interesting and important question. So, towards the future cluster design, I believe there will be a research paradigm shift from the chip-level design to the cluster-level design. But the key challenge here is that the design space explodes because not only the chip, we also need to consider the interconnect design, protocol design, different memory hierarchies.

**[2:29](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=149s)** So, to explore in such large [snorts] cluster design space, I think the first step is to design an efficient simulation and evaluation tool across the design space, and then we can provide some reward signals to the agents, and then we can use the agents to automate the cluster and infrastructure design. So, that's why we propose our simulator called Uni Cube Sim, an open source simulation platform for super port and future cluster design. So here, the cube here means that we consider the product for the unified modeling for the heterogeneous compute, also the unified modeling for heterogeneous memory hierarchy, and the unified modeling for the interconnect

**[3:17](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=197s)** part considering different protocols. And on the hardware side, we consider different kinds of hardware specs including the compute unit, memory technologies, and topology design. And on the application side, I think one most important problem is how to inject the real world user request traces to the simulator, so we can evaluate the cluster performance under the real world application scenarios such as using the realistic batch size, realistic sequence lines. So here we will use the real world user request trace as the input, and we consider different algorithms including the SOTA open source large language models like KNK 3. And we also integrate our simulator in

**[4:05](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=245s)** with the SGLang and other RME frameworks. And we consider different infrastructure level optimization techniques like prefix cache, continuous batching, and PDD disaggregation. And we hope this simulator on one hand can guide the model deployment and system optimization for the future algorithm deployments. And and on the other side, we hope it can also use to guide the future hardware and super power cluster design. Okay, let's see the overview of our simulator. Let's follow one batch to see how it works. First, the request information will be sent to the SGLang and other inference frameworks. And SGLang scheduler, for instance, will pick one

**[4:54](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=294s)** batch from the request that are ready and send it to the simulator. And together with the scheduling results and we also use the RME inputs and parallelism settings as the input. And we put this input to the kernel running plan to generate the specific kernel running tasks. And for each kernel, we use the kernel performance modeling to evaluate how long it will take. And here we design the virtual memory controller to track the memory access trees and evaluate the memory access latencies. And then the memory state will be sent back to the scheduler to update the idle state of the memory space. So the scheduler will know how much space is left for the next batch.

**[5:45](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=345s)** And we here we design a unified timeline to drive kernel, memory, and internet connect together under the real SGLang runtimes. And the step time will go back to the scheduler again. And if this step takes a longer time, I think more requests will be queued and waiting until to scheduler are ready for the next issue. If multiple ranks want to communicate and we design the communication modeling part which evaluates the device-to-device and collective communication operators to evaluate the communication time. And here for each scale-up domain we also place one host and one memory pool and the memory pool is shared within the scale-up domain and here we also use the communication model to evaluate the

**[6:32](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=392s)** device-to-host and host-to-device communication time. The first part is the computation part. To evaluate the computing performance we propose a unified compute performance modeling. Here the input includes the operator information like the matrix size and the calling order and also we inject the hardware specs. One option is that you can also use some small set of the microarchitecture benchmarks to refine the modeling results. The key insight here is that we think the performance of different hardwares the we can abstract the performance by two steps. The first step is the proxy proxy metric estimation. Here we design some intermediate proxy metrics and we use this metric to quantify the workload

**[7:20](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=440s)** demand on each hardware resource. For compute part we evaluate the compute waves number, issued operations and for the memory part we evaluate the cache misses, memory traffic and concurrency. And the second step is that we design a unified architecture performance formula and we can use this formula to evaluate the realistic hardware capacity for each workload and transfer the workload into realistic service time. Here we use the interpretable and unified white-box equations to be to make it suitable for different kinds of architectures. And finally the output is the latency for each kernel. Okay, here we use more than 1,000 kernel cases from to evaluate the kernel simulation accuracy. And these figures show that

**[8:10](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=490s)** compared to the naive roofline model and the sort of pip wave modeling method, our simulators can achieve the minimum accuracy error. And the bottom figures show that we evaluate different kinds of kernels on NVIDIA GPU, MapX GPU, and Ascend NPUs. But the next question is that if we can evaluate simulate the kernel latency very accurately, is that the kernel level modeling enough? Unfortunately, the answer is wrong. It's not. Here we we sum all of this kernel latency to evaluate the TTFT uh denoted as the kernel only. But as shown in these figures, the kernel only results and the measured latency have about 60% TTFT error. So

**[9:00](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=540s)** here we add more scheduling and compilation overhead including the graph replay, graph padding, CPU overhead, and async scheduling. After adding all of this scheduling and compilation overhead, we found that the simulation results can approach very close to the measured results. That's the reason we need to not only consider the kernel latency but also need to consider the system level and infrastructure overhead. So we integrate the kernel simulation in into the existing inference framework like like SG Long. According to the workload definition and the hardware spec, SG Long will decide which request to go into each batch. And for each batch, the scheduler sequence and the model's structure will tell us

**[9:48](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=588s)** which operators need to be run. And then for the kernel operator trees, for each operator, actually we have different ways to run one single operators. So here we uh design the launch configuration and we can configure the uh the the the way the each operator is is carried out. And for the kernel trace, we use a previous two-step kernel latency modeling to evaluate each kernel latency in each operators. And then using the kernel latency operator latency plus the scheduling overhead, we evaluate the server metric evaluation including the throughput, TTFT, and TPLT. To see how well that works, we compare the measured results and the prediction latency on three hardware platforms. The

**[10:38](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=638s)** top row shows that the time to first token latency and the top top bottom shows the time for output token The dash prediction results follow very good to the solid measurement results and I think our simulation can give a very clear guidance for the future cluster evaluation. And the next is for the memory part. For the memory part, we try to build a unified memory hierarchy performance modeling, especially consider some new memory technologies like high bandwidth flash. HBM can provide permission solutions for large capacity and large bandwidth. And in existing work, they design many diverse HBM augmented architectures. For example, we can put HBM behind the HBM to cascade them together.

**[11:26](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=686s)** And we can also stack the HBM on top of HBM. And we can also use HBM to build a stack scale up memory pool. And also researchers have discussed how to use HBM in the memory hierarchy. We can use it to store the read-only ways and we can also use it to store the KV cache. So the problem here is how to systematically evaluate the impacts of HBM and the realistic serving workloads. So our solution is to propose a unified memory abstraction. And for SG RAM, it will see a logical memory pool. And the logical memory pool includes some HBM, HBM, and CPU host memory. And we extract the memory state from SG RAM and send it to the logic memory pool, and

**[12:15](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=735s)** then we build up a mapping module to map the logic memory address to the physical memory address. Then we propose two-step simulation to achieve a high uh efficiency and high accurate uh HBM simulation. The first step is that we build a resource aware analytical model, and the second step is that we build a event driven HBM simulator to accurately track the event of the HBM access. Here are some experimental results about uh when does HBM work. We found that uh the first row is one GPU and the second row is eight GPUs. We found that extra memory will have when the HBM is not enough and we can use HBM to remove the uh weight offload. But if the weights can be uh site in the entirely in the

**[13:05](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=785s)** HBM, then the bandwidth decreases for HBM. And the last part is the interconnect simulation. For the interconnect simulation, we propose a unified scale up and scale out communication performance modeling. So we consider different scale up communication protocols uh from the protocol layer, transaction layer, data link layer, and physical layer. So also we work from the uh ARM workload and generate some communication operators, and the first step is to transform these communication operators to some packets. And the second step is uh simulate how the packets are executed in the scale up network. And so we we will design the scale up packet execution layer to generate some control signals for each packet. And this packet and this control signals

**[13:53](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=833s)** will be sent to the uh NS3 substrate to model the communication latency. And we use some configurations to bridge the protocols and our communication simulators. And in previous design, for each new protocols, we need 2,000 lines of code to uh describe the new protocols. But now because we use some abstractions, you can just make some parameters configurations to tens of thousands of code to configure this protocols and use the common to evaluate the performance. And we check the simulation results against the realistic measurements using GPU clusters and 72 and Huawei UBM H cluster. And the accuracy is about 70 less than 20%.

**[14:44](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=884s)** Finally, let me show one interesting user case from So in this case, we replace the real-world user case on H400 GPUs. And we found that for real-world inference requests, it follows a Poisson distribution. So to meet SLA under queuing conditions, we need to assign more computing resources for the pre-fill part. So it will result in the relatively low average compute utilization for the pre-fill instance. So the results show that we can use this simulator to guide the researchers to assign different compute resources to different stages. And the simulator is just the first step. I think we can use this simulator to provide some reward functions for future AI-driven automations for both infrastructure and hardware design.

**[15:32](https://www.youtube.com/watch?v=JODK1b5ZHz8&t=932s)** And the test warden is now open source. Please find the QR code. You can also try it. Thank you. [applause]
