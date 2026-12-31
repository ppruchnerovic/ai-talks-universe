---
id: SAYidTmCRGM
title: "EP-Overlap: Hiding Expert-Parallel Communication in MoE... - Sanket Jayant Purandare & Syed Ahmed"
slug: ep-overlap-hiding-expert-parallel-communication-in-moe
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Sanket Jayant Purandare", "Syed Ahmed"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:40:18Z
video_id: SAYidTmCRGM
url: https://www.youtube.com/watch?v=SAYidTmCRGM
youtube_url: https://www.youtube.com/watch?v=SAYidTmCRGM
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# EP-Overlap: Hiding Expert-Parallel Communication in MoE... - Sanket Jayant Purandare & Syed Ahmed

**Sanket Jayant Purandare, Syed Ahmed**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=SAYidTmCRGM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

EP-Overlap: Hiding Expert-Parallel Communication in MoE Training - Sanket Jayant Purandare & Syed Ahmed

MoE training stalls 35-60% of every step on expert-parallel all-to-all comms, and MoE's dynamically sized activations force worst-case activation memory at every layer: O(worst_case x L).

EP-Overlap hides EP comm latency by splitting each MoE layer into independent slices and overlapping one slice's token exchange with any available compute (experts, activation recompute, weight-gradient math), forward-with-forward and backward-with-backward. Under PP it also overlaps forward with backward across microbatches, where no splitting is needed. It works under FSDP and PP across all PP phases with any schedule, not just DualPipe, running as graph passes in TorchTitan's GraphTrainer, composing with GraphPP, needing no model changes, and matching eager numerics bitwise.

The same machinery hides a second cost: page stashing, which compacts a layer's worst-case activations into a page stash, cutting activation memory to O(worst_case + actual bytes used). Its stash traffic is hidden the same way, making the savings near-free.

On DeepSeek-V3 we hide 76-86% of EP comm, giving ~1.3x throughput and +4% absolute MFU, a lower bound that sync-free routing (Hybrid-EP) and CUDA Graphs should push higher.

## Transcript

*1,581 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=SAYidTmCRGM&t=0s)** Okay, welcome everyone. Um, my name is Sayed and I am an engineer in the PyTorch core team at Nvidia and it's a privilege to talk about EP overlap with my colleague from another organization, Meta. >> Sanket. >> Yeah, hey everyone. >> Sanket, who's also an engineer at the PyTorch team at Meta. So, without further ado, let me get started. Um, so uh just a recap since last year. Last year PyTorch conference, you have heard about a lot of work on MOEs and how group gems were being developed for training MOEs. One of the biggest challenges since last year was how do you CUDA graph an MOE? So,

**[0:49](https://www.youtube.com/watch?v=SAYidTmCRGM&t=49s)** good news, MOEs are now CUDA graphable. If you would like to learn more about the challenges that we needed to solve, there is a poster session going on at the poster booth. Please go check it out. But basically, we can now CUDA graph MOEs and now it's time to optimize our throughput, our run time, and our memory consumption when we're CUDA graphing an MOE. So, these are really what we're going to talk today, two optimizations. One is on how do you overlap communication and compute on the EP path and then how do you tame the activation memory when the memory blows up as you CUDA graph the MOE, how do you make sure the memory consumption is good. Okay so

**[1:36](https://www.youtube.com/watch?v=SAYidTmCRGM&t=96s)** to elaborate more on this EP problem, the overlap problem, it's really very simple. It's a dependency problem. There are data dependencies here. You know, gem computations, they depend on the dispatch the and the combine. The output layer output is depending on the combine. So, it's it's not really easy to overlap uh uh communication ops which are the dispatch and the combine that an EP back end would usually give you. And then the uh compute op here is the group jam here and this group jam can also be um quantized and whatnot, okay? And uh the second problem which is uh more about how how memory gets uh uh exploded. So, this one I need to uh talk a little bit about to explain why um why this is a problem.

**[2:26](https://www.youtube.com/watch?v=SAYidTmCRGM&t=146s)** So, a quick recap on uh how we made MOE CUDA graphable. Um CUDA graph, just to give a little bit background, it requires static addresses. It requires fixed buffers. And uh but the problem is MOE token routing it it has variable token counts. It has dynamic shapes. So, uh it's a problem for us. So, uh what hybrid EP back ends what they have done is they have used uh padded uh capacities. So, you you allocate worst case buffers. And and uh you uh put your actual tokens in that worst case buffer. So, you can see that there are memory memory being wasted. So, as you CUDA graph this uh worst case buffer, what because CUDA graph needs static addresses and it's static shapes, CUDA graph just bakes in uh this entire

**[3:15](https://www.youtube.com/watch?v=SAYidTmCRGM&t=195s)** uh worst case buffer each layer. So, as a result, you actually get a really bad memory complexity. You get a memory complexity of big O notation of num layers times worst case activation uh bytes. Okay? So, that's that's mainly the memory problem. This uh uh that that arose by uh because we we made um uh uh hybrid EP give us capacity buffers so that we can do uh CUDA graphing. Okay? So, uh how do we solve this? The the solution is uh page stashing. And page stashing, to explain what what uh this technique is, uh I would just quote our common uh saying here which is any problem in computer science can be solved with another level of

**[4:01](https://www.youtube.com/watch?v=SAYidTmCRGM&t=241s)** indirection. Uh page stashing is just another indirection. We keep one oversized temporary activation buffer. Uh we pack the routed data into this shared buffer you can see on the left uh into this shared stash pool to say, and uh we release the temporary activation buffer per layer uh for reuse. So, uh as a result, we're maintaining a single buffer that that is reused by each layer. And and uh because of that, uh we can immediately reduce the memory complexity down to uh big O of actual uh bytes and uh of a single worst-case buffer. Okay? So um now that you know uh these are the two main problems. Uh so, page stashing is the solution for uh

**[4:48](https://www.youtube.com/watch?v=SAYidTmCRGM&t=288s)** solving the memory consumption. What are some problems that come with page stashing? So, we need to talk about page stashing in terms of how it composes with pipeline parallel. So, uh this is uh a a a typical timeline of what pipeline parallel looks like in TorchTitan. Um and um Uh the one of the first challenges you you will uh see with uh pipeline parallel is that depending on what schedule you use in pipeline parallel, things can happen in different orders. It can happen in last in, first out. It can happen in first in, first out. Or it can happen in a different order and so on. And then, uh secondly, uh you can also have a problem where um uh how how do you estimate the size of the the buffer based on how how much how

**[5:38](https://www.youtube.com/watch?v=SAYidTmCRGM&t=338s)** many microbatches you have at a given point in time? So um that's how how do you solve these problems? Uh one of the the for the ordering problem, it's actually in the name. We we use paging the the instead of storing the actual activations, we're using paging because uh paging lets us um uh use page IDs um to to look up the pages right away when we are trying to stash and unstash. Also, it helps us with not fragmenting the entire stash pool as well. Um. So so yeah, to round it up, uh this is really what the technique we have here is: for every layer where we have these

**[6:25](https://www.youtube.com/watch?v=SAYidTmCRGM&t=385s)** lightweight kernels that stash the activations, and then during backward it will unstash the activation from this shared a buffer. And really, the selling point of page stashing is we have reduced the memory complexity of CUDA graphing and MOE by big O of actual bytes and just a worst-case buffer all the way from uh layers times worst case. So, this memory problem is done. We We still have to overlap our EP EP compute and communication. So, to explain that I'll hand it over to my colleague Sanket. >> Thanks, Ed. So, now we have two things to overlap in our expert parallel. First is your EP coms and second is the page stashing overhead we just

**[7:13](https://www.youtube.com/watch?v=SAYidTmCRGM&t=433s)** introduced to solve the memory problem. In general, there is dependent compute and computation, but you need to create independent compute and computation. So, in the SPMD path, what we are going to do is when we receive an input batch, we're going to just split it along the token axis to create two chunks of tokens. And then at the end of the layer we are going to concatenate them. Now, how does this help? So, as you can see in the timeline, the first dispatch can be overlapped with your shared expert. The second dispatch can then begin while the first chunk computes its routed expert. Similarly, we can do the same for combine and at the end you can use the shared expert to overlap the final combine. Now, when do we do the stashing? So,

**[8:00](https://www.youtube.com/watch?v=SAYidTmCRGM&t=480s)** stashing can be launched again in a separate stream once you're producing the routed expert outputs. So, in this way by using three streams, creating independent compute by chunking, we can overlap the SPMD part in forward. During backward, you launch the first combine with the shared experts overlapping the compute. And then finally, you also do unstashing while the combine happens. And then you can begin your expert backward for chunk zero and chunk one. And finally, the last dispatch can be overlapped by the W grad computation of experts because it does not require any communication. So, this is the strategy for SPMD forward and backward. When it comes to pipeline parallel,

**[8:48](https://www.youtube.com/watch?v=SAYidTmCRGM&t=528s)** DeepSeek had already shown us that by using a dual pipe schedule, you can overlap the forward and back backward of two different microbatches. But this technique is not limited to the dual pipe schedule. It can be used with any pipeline parallel schedule. In our uh study, we show that we can do this for interleaved 1F1B. And the strategy is simple. You take two pipeline parallel microbatches and just overlap their combiners dispatch like SPMD. And since they're already operating on different microbatches, the dependencies that they need to handle are contained within the graph itself. So, to overlap safely, we just need to make sure that we place the weights right before their consumers.

**[9:36](https://www.youtube.com/watch?v=SAYidTmCRGM&t=576s)** And in case of stashing and unstashing, we need to make sure that they're consumed in the right order. Now, Replay preserves these operations because you're just operating on different device offsets with respect to the received tokens and the pages that are being moved. So, these are the results that we see. We conduct experiments on DeepSeek 16B model on 64 GPUs and we observe around 20 to 30% of throughput gain. And we're bitwise identical. Thanks. >> is identical. Thanks.
