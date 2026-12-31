---
id: LajTPHHtjZU
title: "Making vLLM Faster on Intel GPUs with Triton Kernels - Whitney Tsang & Artur Fierka"
slug: making-vllm-faster-on-intel-gpus-with-triton-kernels
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Whitney Tsang", "Artur Fierka"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:43:26Z
video_id: LajTPHHtjZU
url: https://www.youtube.com/watch?v=LajTPHHtjZU
youtube_url: https://www.youtube.com/watch?v=LajTPHHtjZU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Making vLLM Faster on Intel GPUs with Triton Kernels - Whitney Tsang & Artur Fierka

**Whitney Tsang, Artur Fierka**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=LajTPHHtjZU) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Making vLLM Faster on Intel GPUs with Triton Kernels - Whitney Tsang & Artur Fierka

vLLM is a serious inference stack for Intel GPUs, and the key open question is no longer basic enablement, but: which kernel strategies actually win on XPU? In this talk, we present our work on Triton kernels for vLLM on Intel GPUs and show where Triton can outperform SYCL on inference workloads.

We focus on the hottest serving paths: unified attention, fused MoE, batched MoE, and the benchmark infrastructure used to study kernel behavior on Intel GPUs. Rather than framing Triton as a portability layer, we treat Intel GPU architectures such as Arc as optimization targets and examine how kernel design changes when memory movement, tiling, fusion boundaries, and launch choices are tuned for XPU behavior.

The talk highlights concrete optimization themes including autotuning, tensor-descriptor-oriented kernel structure, and fusion opportunities such as QK-norm plus RoPE and RMSNorm/SiLU-gate with blockwise low-precision quantization patterns. We discuss where these choices improve end-to-end vLLM throughput and latency, where SYCL remains competitive, and what our results suggest about Triton as a high-performance kernel language for optimized inference on Intel GPUs.

## Transcript

*1,217 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=LajTPHHtjZU&t=0s)** Good afternoon, and welcome. I am Whitney from Intel Triton compiler team, and here is my colleague Arthur from Intel VLM team. Today we would like to share our experience bringing Triton kernel onto Intel GPU and the lessons we learned along the way improving VLM performance. One theme you will hear throughout this talk is time to performance. How quickly one can go from a functional kernel to competitive performance without maintaining separate implementation for each hardware vendor. Let's start with a simple question. Why so many people are paying attention to Triton? First, Triton is community is growing with increasing number of contributors. Second, Triton is receiving increasing attention

**[0:50](https://www.youtube.com/watch?v=LajTPHHtjZU&t=50s)** from researchers as shown by a steady growth in citation. And oh, you clicked. >> No, I did not. >> Okay. And third, production adoption is accelerating with now VLM contains hundreds of Triton kernels and continue to add more. These number only capture the explicitly written Triton kernels. Triton is a core component of PyTorch compiler stack for Inductor, meaning many existing torch.compile workload already rely on Triton under the hood. Existing I mean, Triton impact impact extend far beyond hand-written Triton kernels. Yeah, you click. I don't know who is

**[1:38](https://www.youtube.com/watch?v=LajTPHHtjZU&t=98s)** clicking it. [laughter] >> I will I will move the clicker now. So, what's driving this adoption? And there are really two reasons and both well described in the linked papers and VLM blog post from IBM research. The first reason is developer productivity. The the flash example on the left shows that Triton can reduce implementation complex implementation complexity dramatically from tens of thousands lines of vendor specific code to roughly a thousand lines of Triton code. Second is performance. Despite much smaller code base, Triton remains highly competitive with

**[2:26](https://www.youtube.com/watch?v=LajTPHHtjZU&t=146s)** uh optimized vendor specific implementations. Uh Triton isn't always the fastest possible solution, and that's not the point. The point is that you can often achieve near library performance with a fraction of the development effort. Uh that combination of productivity and performance is what makes Triton so attractive. >> For Intel, our major milestone came in 2024 with the PyTorch 2.4 release. Triton with Intel GPU support is now upstream, enabled by default, uh available to user all of the box. Meaning like existing Triton kernel can run on Intel GPU without developer learning a separate programming model or

**[3:13](https://www.youtube.com/watch?v=LajTPHHtjZU&t=193s)** rewrite their code. So naturally, the next question to ask is what happened if we run that same Triton kernel we just mentioned like two slide ago on Intel hardware. >> And the key result is that the unified attention kernel already runs correctly on Intel GPUs with no code changes. >> Right, and that's functional portability. >> Yes, and from the VLAM perspective, that's extremely valuable because we are not maintaining a separate implementation for another hardware platform. >> Performance portability doesn't come for free, though. While the kernel runs immediately, to get to the same performance that show on the slide, some tuning effort is required. >> The good news is that we are working from the same compact Triton code base instead of rewriting the kernel from

**[4:03](https://www.youtube.com/watch?v=LajTPHHtjZU&t=243s)** scratch. >> Turned out that the tuning effort is relatively small. >> The rest of the talk explains optimizations that helped us close that performance gap. >> Our optimization journey for unified attention consists of three major stages. Uh tensor descriptor improve memory throughput. Auto tuning improve hardware utilization and sliding window optimization remove redundant code. Together, these optimizations deliver a 2.22 x geo mean speed up and let's look at each state individually. Starting with tensor descriptor. It provide the largest gain delivering uh 1.82 x geo mean speed up. Uh traditional pointer accesses describe

**[4:52](https://www.youtube.com/watch?v=LajTPHHtjZU&t=292s)** memory as collection of addresses. Tensor descriptor provide additional structure information such as shapes and right? And this extra information allow user to allow compiler to map operation directly onto hardware feature like block IO on Intel GPU and TMA on Nvidia GPU. As a result, compiler can generate significantly more efficient code gen while simplifying the kernel code itself. >> The second optimization was auto tuning. Different hardware architectures often prefer different different tile sizes and execution parameters. Uh instead of hard coding those values, uh Triton lets us define uh a [clears throat] search space and

**[5:41](https://www.youtube.com/watch?v=LajTPHHtjZU&t=341s)** automatically determine the best configuration. In unified attention, we auto tuned parameters such as block M and tile size. It's equally important to choose the right auto tuning keys. Each unique set of keys uh triggers uh tuning process and the fastest result gets cached and reused. Finally, VLA performs ahead-of-time auto tuning. So, users can benefit from the tuned configurations without paying the runtime tuning cost. This optimization contributed another meaningful performance gain. The previous optimizations apply broadly to many Triton kernels. The last example is specific to unified attention.

**[6:30](https://www.youtube.com/watch?v=LajTPHHtjZU&t=390s)** During analysis we discovered some redundant works in sliding window path. Without diving into the implementation details, we found that certain values were being zeroed even though earlier masking logic already guaranteed they would not affect the final result. Removing that redundant works enabled further optimizations and performance improvement for sliding window workloads. The broader lesson is that beyond compiler and hardware optimizations algorithm level opportunities still exist within individual kernels. Unified attention is just one example.

**[7:20](https://www.youtube.com/watch?v=LajTPHHtjZU&t=440s)** These two PRs gave us 35 to over 200%of performance improvement in end-to-end scenarios on Intel GPUs. Using similar techniques, we upstreamed um optimizations across the LM many LM kernels including attention, MOE, Mamba, and quantization workloads. The performance um the performance improvement range from modest gain to well over 100%. Summarizing the key result is that um the presented methodology scales beyond a single kernel and can be applied across the LM code base.

**[8:11](https://www.youtube.com/watch?v=LajTPHHtjZU&t=491s)** Before we close, we'd like to thank Olena for helping establish the foundation for this work. >> And thanks Gwen for helping with the slide. And this is our time to perform a story making VLN faster on Intel GPU with Triton kernel. We have included the QR code for all the references we mentioned in today's talk. >> If you'd like to continue the discussion, our contact information is also on the screen. Uh we have 2 minutes left, so any questions? >> I have one question. >> Thank you. It's two questions. Uh he he got first the mic. >> Have you experimented with using Helion uh in your Triton implementation

**[8:59](https://www.youtube.com/watch?v=LajTPHHtjZU&t=539s)** for the auto-tuning capability? >> Uh we did and uh Helion is not doesn't perform as well right at this moment for Intel GPU on VLN this specific case. And we have a question from here. >> It's a good presentation. Thank you. And I have a question about the tensor description. Uh you mentioned that important for performance. So, my question is is that mm specific for Intel implementation or is that using the AMD and Nvidia implementation too? >> It is not specific to Intel. Uh so, I mentioned that Nvidia also have a hardware feature called TMA and it

**[9:47](https://www.youtube.com/watch?v=LajTPHHtjZU&t=587s)** will be benefit to Nvidia GPU as well as long as it's the version that have TMA in it. >> No questions. So, we'd be happy to chat more after the session or connect by email. Thank you. >> Thank you.
