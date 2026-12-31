---
id: XZmTpF8JVmc
title: "CoHDI: Bridging Kubernetes and Disaggregated Memory for Memory... Naoki Oguchi & Hidetsugu Sugiyama"
slug: cohdi-bridging-kubernetes-and-disaggregated-memory-for
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 22
published_at: 2026-11-25T00:48:08Z
video_id: XZmTpF8JVmc
url: https://www.youtube.com/watch?v=XZmTpF8JVmc
youtube_url: https://www.youtube.com/watch?v=XZmTpF8JVmc
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# CoHDI: Bridging Kubernetes and Disaggregated Memory for Memory... Naoki Oguchi & Hidetsugu Sugiyama

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=XZmTpF8JVmc) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

CoHDI: Bridging Kubernetes and Disaggregated Memory for Memory-Aware LLM Inference - Naoki Oguchi, Fsas Technologies Inc. & Hidetsugu Sugiyama, Red Hat

LLM inference is becoming memory-centric, where capacity, bandwidth, and data movement dominate performance and cost. Techniques such as continuous batching and prefill/decode disaggregation (e.g., vLLM, LLM-d) improve efficiency within a node, but introduce a new challenge: managing large-scale KV cache across distributed nodes.
At the same time, disaggregated memory technologies like CXL enable memory to scale beyond node boundaries, creating an opportunity to extend Kubernetes with memory-aware orchestration while preserving its model.
We present CoHDI, a CNCF sandbox project that bridges Kubernetes and disaggregated infrastructure. CoHDI provides abstractions for memory-aware resource management across GPU HBM, DRAM, and CXL, and acts as a mediation layer with runtimes like vLLM to enable coordinated placement of compute and KV cache.
Using a vLLM prototype, we demonstrate early results showing the impact of tiered KV placement on concurrency, latency, and GPU utilization.

## Transcript

*2,161 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=0s)** Hello everyone, my name is Nongi from Exas Technologies and he is Hidema from Red Heart. Uh today we we will introduce Kodi a sandbox project that bridges Kubernetes and composable disagregated infrastructure. Our focus is memory aware inference. In particular, we will explain how dynamically composible CXL memory can provide elastic cable cache capacity form inference platforms. A Kodi is a sand CN share sandbox project uh that enables Kubernetes to

**[0:51](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=51s)** dynamically compose disagregated hardware resources. Kodi is composed of three separate components composable resource operator, composable DR driver and dynamic device scaler. And we have also added modification to Kubernetes itself. uh we will explain how Kodi covers growing cable cache demand in LM inference. Let me start with the problem. Aentic AI and long context workloads generate increasingly large cable cache

**[1:40](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=100s)** working set. These caches improve inference efficiency because previously generated context can be reduced. However, the entire working set cannot always fit in GPU high bandwidth memory. To cope with it to cope with this uh one option is to add more GPUs. This increases HBM capacity. But it also adds expensive compute resources. Even f additional compute is not required. Another option is to use local DM. DM provides more capacity at a lower

**[2:30](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=150s)** cost but its capacity is fixed to each server. Cache can also be evicted to storage but restoring the cache from storage or recomputing it can increase latency. The key requirement requirement is that uh cable cache capacity need to scale independently from GPU compute. To address this limitation, uh we can extend cable cache capacity by using multiple memory tiers. LMD uh provides an architecture for disagregated inference. Prefield and

**[3:20](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=200s)** decode can run on different GPU worker while cable cache data is transferred and reused across the system at the same time. LMD enables K cache to extend using multiple memory tiers. HBM is the fastest tier, but its capacity is limited and expensive. Local DM provides a larger W tier. CXL memory can provide an even larger capacity tier. Technologies such as Nick Shield and RDM support cable transfers between inference components.

**[4:13](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=253s)** However, uh simply adding DM or direct attached CXL memory does not completely solve the problem. This is because a user may have different LM models on the inference platform and different models and workloads have different cable cache capacity requirements while local DM and direct CXL memory are statically assigned to individual servers. As a result, one worker may run short of cache capacity while another worker has unused memory. The total capacity may be sufficient but the memory is attached to the wrong

**[5:03](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=303s)** place. So demand mismatch leads to shortage and stranded capacity. Composible infrastructure takes a different approach. CXL memory is placed near resource pool and attached to the worker node that needs additional capacity. In other words, composible infrastructure turns fixed CXL memory into elastic capacity that follows cable cash demand. uh composable infrastructure enable enables this uh by breaking away from the traditional fixed server model. A server is disagregated into individual

**[5:56](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=356s)** components such as CPUs, memory and accelerators and connected through a PCI or CXL switch. These components work as resource pools. Then by configuring the switch through software we can dynamically compose these resources to create parameter system with the required configuration. Here is uh where Kodi comes in. Kodi is a software that enables enables Kubernetes to manage composible infrastructure. Let me briefly explain how Kodi works. When a port is scheduled, the

**[6:49](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=409s)** composition process is to the dynamic device scaler then evaluates the resource requirements such as GPU and CXL memory. Based on those requirements, the composer composable resource operator requests a necessary resources from the composible infrastructure. The requested GPU and memory resources are then dynamically attached to the worker node and made available to the workload. This is a basic concept. Now let's look at the actual runtime sequence in more detail. This slide shows the runtime sequence

**[7:42](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=462s)** for allocating CXL memory to an LM MD worker. I will explain the flow in four phases. In this example, we are using AM cache to manage CXL memory. The first phase is discovery. The CXL DR driver publish the CXL resources currently available on each node through resource slices. In this case, we start with no available CXL memory on the nodes. Compatible DR driver also maintains information about resources that can be

**[8:32](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=512s)** composed from resource pool. The second phase is scheduling. When an ARM cache part is created, the Kubernetes scheduleuler checks resource slices for worker nodes, but there is no available CXL memory on the nodes. On the other hand, scheduleuler finds available resources in the resource slice for composible infrastructure. The third phase is composition. If the part becomes pending state requiring resources, DDS identifies attached request. CO then requests a

**[9:22](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=562s)** composable infrastructure to attach CXL memory from from the resource pool to a worker. The final phase is allocation and publications. After Linux recognize the newly attached CXL device, the DR driver publish the updated resource information, Kubernetes can then allocate that CXL resource to the AM cache port. In this way, Kodi translates Kubernetes workload demand into physical CXL memory comp composition. This time we used AM cache to manage CXL memory.

**[10:10](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=610s)** Once CXL memory has been attached, the next question is how ADM cache use uses it. First the CXL DR driver assigns a device device tax resource to the AM cache instance. cache then provides provisions to host side cache tiers. The first tier is local DM managed by local CPU backbend. The second tier is CXL memory managed by DAX back end. DAX back end maps the device DAX region as a fixed size C arena. storage manager uh could coordinate the

**[10:59](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=659s)** movement of cable cache chunks between these tiers. This slide shows the uh cache behavior observed while submitting a sequence of prompts. In this configuration, Kach chunks are demoted after DM utilization exceeds 80%. After the second prompt, DM usage reaches 84%. Here the cash manager then begins moving chunks out of DM tier. We can see the number of A1 eviction increasing here.

**[11:52](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=712s)** The important behavior appears when the first prompt is submitted. Again, the number of blocks read from L2 increases from 105 to 135. Here this indicates cable cache data retains in the CXL tier is being accessed again for the repeated prompt. Finally uh this page shows uh initial evaluation results. At the first stage test, we have compared the read write performance of attached CXL and SSD.

**[12:44](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=764s)** Left finger shows attached CXL memory is 10 times faster than SSD in random read. Right finger shows sh memory is 18 times faster than SSD in light. We are now testing the performance of AMD but AM cache is still need optimization for accessing CXL memory. To summarize, growing cable cache demand requires memory capacity that can scale independently from GPU compute. CX CX memory provides an additional capacity tier

**[13:33](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=813s)** composible infrastructure places that capacity where it is needed and coding makes this process controllable from Kubernetes. uh together uh these technologies enables a more elerastic memory aware M inference platform. Okay, now uh let's hands on. Hello uh I'm Haris, chief architectctor. Uh thank you Anaki. uh let's build on the what we just discussed and uh look deeper at uh what Kodi brings a kubernetes on the large scale. Kodi uh composable hardware in this

**[14:20](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=860s)** infrastructure now enable the Kubernetes to dynamically compost this side Jbomb sh memory pool in addition to the Jbomb G GPU pool that includes other PCI device such as RDMA Nick and SSD as we saw earlier uh the Kodi stacks learn the three key component in the Kubernetes control plan dynamic device scaler and composer D and the composable resource operator. When the BM workload port is scheduled in the QS, the dynamic device scaler determine the precise resource required while the composer resource operator request and directly attach them through the composal infrastructure manager with

**[15:08](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=908s)** the red fish API. Meanwhile that the composer DI driver obser hardware detail keeping the cubant test updated with a live view of the infrastructure capacity. At this stage we need to focus on the composibility for the desired device such as the six memory and the GPU and other PCI devices. Right now the three vendors are working in the Kodi community to enable the merge vendor environment. Looking ahead in the future, there's the opportunity to discuss uh power monitoring with the keer team who is now adopting direct fish API. In short, coding allows the kubernetes to seamlessly scale the physical hardware on demand whenever workload are developed.

**[15:59](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=959s)** So right now the large scale LM inference often suffer from the severe resource imbance because hardware configuration fix in the thration system we face a severe overprovisioning code is designed to solve the challenge. Moving from the current state, phase two illustrate here introduce a cloud native composibility using the codiating JB GPU pool and the Jbomb shakes memory pool via PCIe or CXL on eCPU host. This allow us to handle not only the scale out but also scale up and scale down power workload such as VM through the Kod's dynamic scaling functionality. This overcome the severe overprovisioning and resource imbarance

**[16:47](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=1007s)** for the AI workload. By the way, the you can scan the this QR code on the slide to find the Kodi software provided by the Fujitsu FAS in the catalog. Fly takes it a step further by breaking distance barrier. Here we leverage the open shift control plane over open APN or Fing network such as a ND IO APM to achieve the scale across capability between the multiple sides enabling the advanced architecture like a precaration over wider area optical network. Let's deep dive uh into the cross-side KB cache transfer in the PD disagation

**[17:35](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=1055s)** over open APN optical network. The core design principle here is to preserve the local GPU and RDM affinity while transferring the KB cache between site A running the prefer instance and the site B running the decode instance. When handling the distributed LM inference by transferring the massive KB cache data between two DNA site, we typically worry about the CBR latency bottleneck. However, by combined GPU direct RDMA with IM or photoing network via Damage network gateway, we can seamlessly transfer the KB cache data across sites. This allow us to achieve the high speed and low latency cross- sight KB cache transfer like a two distance site operating the right next

**[18:23](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=1103s)** to each other breaking the distance barrier. Even after breaking through the distance barrier we still face a major challenge in this with LM computing which is a GPU overprovisioning issue at the decoder site. To address this, Kodi directly provide the J bomb to the both highspass BM decode and the prefer staging tier. Expanding the memory capacity for the highsp cash occur much more frequency for identical inquiries allowing us to bypass the prefer resca in the decod node. As a result, we can deploy the decoder node with a few GPU and the large CX

**[19:11](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=1151s)** memory, reducing the both GPU cost and power consumption at the decoder site. You'll be able to deploy the decod node in the smaller data center without upgrading power capacity. Unlike a massive AI data center backed by the Kodi oxate 6 memory pool, these record nodes maintain the high concurrency across the medium token context, eliminating out of memory crash and preemption penalties. Managing the CX memory pool per port with Kodi unlocks the two powerful way to extend the KB cache beyond the native GPU memory using a CX memory. One is a highp pass B decode instance with the CX memory offload.

**[19:59](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=1199s)** The core rule remain clear actually cash reuse pay off whenever fetching from the shakes memory is cheaper than recmp computing the GPU. The other one is staging tier in peripheral instance where the SSD are currently available and now we are working on the CX memory support. Actually the marvel is now working on actually it and within the kodi community. So this leverage the direct peer-to-peer DMA with a vent special extension to the open data pass probably they will talk about next cube EU to summarize our uh presentation here the key takeaways. First codina bring

**[20:49](https://www.youtube.com/watch?v=XZmTpF8JVmc&t=1249s)** the diamond composibility for the CX memory in addition to the GPU and overcomes the uh fixed cost uh hardware resource imbalance and the second unlocking the synergy with the highspass BM by Kodi. They got the node become the pure pure memory band workers that maintain the high concurrency across the million token context without out of memory crash. Finally, we break the uh through the distance barrier by achieving the low location computing via the all network like entity APN. Thank you very much and we are welcome to any question.
