---
id: qcwLstrQrsI
title: "Dist-MoE: Fused Comm-Compute Kernels & Activation Packing... - Sanket Jayant Purandare & Shikai Li"
slug: dist-moe-fused-comm-compute-kernels-activation-packing
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Sanket Jayant Purandare", "Shikai Li"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:41:28Z
video_id: qcwLstrQrsI
url: https://www.youtube.com/watch?v=qcwLstrQrsI
youtube_url: https://www.youtube.com/watch?v=qcwLstrQrsI
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Dist-MoE: Fused Comm-Compute Kernels & Activation Packing... - Sanket Jayant Purandare & Shikai Li

**Sanket Jayant Purandare, Shikai Li**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=qcwLstrQrsI) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Dist-MoE: Fused Comm-Compute Kernels & Activation Packing for Speed-of-Light MoEs - Sanket Jayant Purandare & Shikai Li

Distributed MoE performance depends on more than GEMMs: exposed communication, irregular activation sizes, and memory movement. Dist-MoE addresses them as one GPU execution system. Fused CuTe DSL kernels combine communication and tensor-core compute, using persistent warp-group pipelines to overlap dispatch, grouped GEMM, SwiGLU, and combine at tile granularity. Its CUDA-graphable memory runtime packs dynamically sized MoE activations into stable-address arenas, manages scratch space, and makes device-side save-or-recompute decisions without changing graph topology. This sustains efficient execution under variable routing. The architecture spans BF16, MXFP8, and NVFP4, with layout-aware quantization, scale management, transposed weight paths, and FP32 accumulations where numerics require it. We explain the forward and backward pipelines from peer HBM to warp-level execution, the activation planner and dynamic recomputation protocol, and the PyTorch integration that preserves bitwise parity with the production kernels. Dist-MoE brings a production distributed expert engine to open source: fast, memory-efficient, configurable, and designed to scale without hiding its execution model.

## Transcript

*1,578 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=qcwLstrQrsI&t=0s)** For the last talk of the day, we are going to be presenting DistMoE. And in this talk, we are going to be presenting our latest fused communication and compute kernels for blazing fast MoE training. Let's get to it. So, a high-level overview, like you have your SwiGLU and which is layer gate and up projection followed by a down projection. Your experts are sharded across GPUs and you're using token choice routing. This is the current setup. Next, what are the things people want today? Your MoE should be CUDA-graphable. They should be memory optimized. They should be dropless. And you need fused communication and compute for high efficiency. DistMoE provides all of those.

**[0:48](https://www.youtube.com/watch?v=qcwLstrQrsI&t=48s)** Currently supported modes are BF16 forward and backward, MXFP8 forward and backward, and NVFP4 forward only, which is for inference. To choose our baseline, we chose Mixture of Kittens, which was the latest release from Cursor earlier this half. And they beat all the open-source benchmarks hands-down. So, for our current setting, we have a realistic setup in which each layer can have a different imbalance ratio. All the way from one, which indicates balance, up to eight, which is like the most imbalanced. And we vary the imbalances across layers. We are able to see that DistMoE can pack all these activations in a single contiguous buffer. Whereas, Mixture of Kittens suffers from

**[1:37](https://www.youtube.com/watch?v=qcwLstrQrsI&t=97s)** either under underutilization of their per-layer capacity or they overflow the capacity and have to resort to dynamic recompute. In our results, we see up to 1.4x speedup for MXFP8 training and up to 1.25x speedup for BF16 training. Then, we vary the routing imbalance for single layer to isolate the effect of recompute and we still see up to 1.3 x throughput gain. And for training we see around 1.16 to 1.14 x throughput gain. Next, we also vary the expert width. On on every single setting, even we when we increase the amount of compute, we still

**[2:25](https://www.youtube.com/watch?v=qcwLstrQrsI&t=145s)** see DistMoE outperforms mixture of experts. So, how does our public API look like? You just specify your MoE config in which you specify your local number of tokens, your model dimension, your feature dimension, your top k ratio, and the number of local experts, and initialize this config. There are three magic numbers here, which is your activation slot, your scratch capacity, which we'll come to in a bit. Next, you can also uh investigate the plan that DistMoE has produced for you. And this API is both for human and agents to optimize DistMoE memory, and you get a clear concise explanation of what each memory component does for you. Finally, you initialize your context where your memory is initialized, and

**[3:12](https://www.youtube.com/watch?v=qcwLstrQrsI&t=192s)** you just run your routed experts as you would for single device. Now, I'll hand it over to Shikhar, who is going to demystify the DistMoE kernels and show us why they are super fast. >> Uh thanks, Sanket. So, this is the hello setup for DistMoE. So, basically, you have a pool of GPUs that working in the same uh EP domain, that it provides a abstraction that is you are working with a single device. So, basically, you have a different GPUs communicated with each other through symmetric memory, and within a memory domain, that you have a dispatch buffer, combined buffer, and a small metadata exchange buffer. And the first stage is basically all the ranks will exchange their token IDs and the computer routing. And then it will come up with the specific a where to place the

**[4:01](https://www.youtube.com/watch?v=qcwLstrQrsI&t=241s)** activation, whether to do recompute or not, and also a pointer table of where to do gather, which is interpreted as dispatch, and a scatter, which is interpreted as combine. And then with those metadata information, you can start running the dispatch, and then you gather all the tokens from the expanded source, and then you run the FC13, and then you run activation, and then you run FC2, and you scatter the output back to the combined buffer. And afterwards, you scale them with the routing scores and then do a sum, then boom, you have your final output. And in the backwards, the everything works in a symmetric manner, but in a reverse fashion. And the first thing you need to know is like whether you decide to recompute or not. If you decide to recompute, that you need to redo the forward to repopulate

**[4:50](https://www.youtube.com/watch?v=qcwLstrQrsI&t=290s)** everything in the activation buffer, which we will discuss later. And if you don't want to don't need to do recompute, then you just do a empty kernel launch. And afterwards, you will reverse the process of the forward, do do FC2 de-gradient and double gradient, and then FC13 de-gradient and double gradient, which you reverse it, dispatch become combine, comment become dispatch. And then you get your final output. So, this is a low-level underlying of the kernel design. So, basically, it's designed with like targeting at Nvidia Blackwell hardware, which we decomposed different roles into different workgroups. We use the MXA mega kernel as the example. You can also have the stage version. So, basically, that you will partition

**[5:38](https://www.youtube.com/watch?v=qcwLstrQrsI&t=338s)** the computer resource within a single SM based on their different role. You will have specific task group, which is gather and the qualm roles, which is CUDA core heavy. And you will have a specific task group, which is doing TMA doing TMA load, which is moving data from a from SPM to shared memory. And you have a specific task group doing MMA, which is reading data from shared memory and populating data into tensor memory. And another task group is doing epilogue which is either like moving data from tensor memory to HBM or directly scatter data from tensor memory through the NvLink domain. And we run the FC1 to 3 and FC2 in the interleaved fashion so that each pipeline stage is balanced and no pipeline stage is stalled waiting on previous stage. And then once you have a

**[6:27](https://www.youtube.com/watch?v=qcwLstrQrsI&t=387s)** good balance of each pipeline stages working in an interleaved fashion, you'll always keep your tensor core busy and then running at the best performance possible. And this is basically the forward design. And for the backward design, our forward FC1 3 is more compute bound, FC2 is more compute bound and we interleave them together so that we have a good balance of compute and communication. And in the backward, we have the double grad which we don't involve any communication. So we instead of interleaving Dgrad and Wgrad together into a single kernel that we do similar stuff of a call a gather and quantization and do the do the TMA load and do the MMA and do the epilogue. And the backward is doing in the reverse manner. Okay.

**[7:15](https://www.youtube.com/watch?v=qcwLstrQrsI&t=435s)** And then like I said, we'll share more about the memory planning. >> Yes, for the memory, we have three major components. First is your activation memory and second is your scratch which is subdivided into on device scratch and your CPU scratch. If you exceed your activation memory, it's still a soft limit and we resort to dynamic recompute. So you never OOM. For scratch, it is a hard limit that if you can set it to the worst case imbalance factor, we always ensure that you're going to remain dropless. So how does the activation buffer and scratch work together? In forward, uh you exactly know the sizes of your activations by using the on device row capacity. So you determine if it is going to fit

**[8:02](https://www.youtube.com/watch?v=qcwLstrQrsI&t=482s)** in activation memory or not. If it is not, you just produce it temporarily in the scratch and move ahead. In backward, depending upon whether you had saved the state for forward or not, you dynamically recompute. So, let's see this with an help of an example. So, layer one produces these activations. They get saved in your device HBM. Layer two produces it, three produces it, and then we realize that oh, we have run out of activation uh memory buffer. So, you just compute that in the scratch space, and then during backward, you replay them. And you start consuming the activations in the reverse fashion they were produced. Finally, we are going to show some isolated DistMoE benchmarks, and we have four metrics here. The useful GEM work,

**[8:52](https://www.youtube.com/watch?v=qcwLstrQrsI&t=532s)** your end-to-end iteration time, the NVLink bandwidth that is measured, and finally your HBM. So, we are able to achieve around three petaflops per GPU with our NVFP4 mega kernel for inference. Then we are able to achieve up to two petaflops for our MXFP8 stage kernel for training. Then we also did a lot of benchmarking with different imbalance factors, and our main statement is that we have sublinear time scaling. That is, even with 8x imbalance, your your time only grows 4.2 4.82x. Next, even when you're varying expert width and adding more compute to your experts, so even when you add 4x of your GEM flops,

**[9:39](https://www.youtube.com/watch?v=qcwLstrQrsI&t=579s)** your time still increases only 1.45x. So, this is sublinear time scaling. With extensive benchmarking, we have also published an in-detail blog where it is interactive. You can play around with different memory budgets. You can understand each and every component of memory, and finally understand why uh why things are saved for backward when they are saved. And finally, also deep dive into the kernel design. So yeah. Thank you. [applause]
