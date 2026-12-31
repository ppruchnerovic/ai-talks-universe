---
id: dwRWL0SOMX4
title: "Portable High‑Performance LLM Serving: A Triton Backend for... Burkhard Ringlein & Jan van Lunteren"
slug: portable-highperformance-llm-serving-a-triton-backend-for
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 24
published_at: 2026-04-20T20:21:04Z
video_id: dwRWL0SOMX4
url: https://www.youtube.com/watch?v=dwRWL0SOMX4
youtube_url: https://www.youtube.com/watch?v=dwRWL0SOMX4
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Portable High‑Performance LLM Serving: A Triton Backend for... Burkhard Ringlein & Jan van Lunteren

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=dwRWL0SOMX4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Portable High‑Performance LLM Serving: A Triton Backend for VLLM - Burkhard Ringlein, IBM Research & Jan van Lunteren, IBM

Today, vLLM is the de-facto industry standard for serving Large Language Models and is widely adopted in production.

However, for most of the past, vLLM’s state-of-the-art performance was largely dependent on hand-written CUDA or HIP kernels. These kernels have typically been carefully optimized for a specific GPU platform and may pose a serious obstacle to the portability of vLLM across different hardware.

Leveraging Triton, we introduced a “Triton attention backend” to vLLM that produces highly competitive performance across GPU platforms with a single code base, without involving hand-written CUDA or HIP kernels. The Triton attention backend became the default for AMD GPUs and is used in scenarios where other attention backends have missing features. Additionally, this backend automatically selects appropriate specialized kernels based on model type or request length.

In this talk, we will present our recent advances that consistently deliver high performance on both NVIDIA and AMD GPUs with a single Triton-only code-base. We will present the engineering and science behind this Triton-only backend, including system aspects, kernel improvements, and launch grid optimizations.

## Transcript

*2,912 words · source: supa (nl, exact timings)*

**[0:00](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=0s)** Good morning everyone. Thank you for joining this session. My name is Bingline. IVM research and together is my colleague Jan. We are looking forward to talk to you to the tighten attention backend we buil for VLM and the bigger context of portable high performance LLM serving. So we hear it morning a lot open source AI is growing. So this community is a witness of that. But I want to have my own slid. So I created another plot with number of model architecture numbers on huging phase as a proxy for how open source AI is growing. But only the model architectures are growing also the hardware backend p supports are growing. I guess now are more than 15 because a lot of backends are hidden under private one usage and so we have rising models rising

**[0:47](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=47s)** hardware but also a lot more optimizations the community nows to make influence more efficient and yeah all of that is growing exponentially or super linearly however you want to see it and the question is okay how can VLM keep up for example so we have more models more hardware to serve for performance run to take on journey to how to achieve performance portability for lm kels backgrounds performance portability for those who are not in the field then I give you an overview only attention back before hand over to my colleue who take

**[1:35](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=95s)** you on deep dive minutes con performance solutions and of course minor go to get excited about attention back in VLM. So I mention performance portability already a lot by look up the definition about the ability of program to operate efficiently across different platforms. not easy obviously and Triton can help

**[2:23](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=143s)** here because Triton programming model allows you to the right level of abstraction so it allows you to express optimizations but optimizations in a way that are still compatible multiple hardwares so how does this work if we look at how to express block may to large 200 matrix need to be broken down to smaller tiles for GPU one we could maybe do two larger subtiles for GPU other GPU we may need to have more like vector like shapes however triton this for you so the program need to take care of it and

**[3:14](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=194s)** still we can express very complex optimizations programming model and hyper parameters here also called configurations and they could be also tuned autotun one more example here it's not only about for performance portability not for portability between vendors so amvidia intel and so on also within generations of one vendor One of the examp to show in me a little bit old but when Vlm came out it was first on A1 and they had reshap and cash kernel which is kernel that populates page KV cash so it's not very short run time so 10 minisec but it is essential and here you see kuda versus Tritan and you see okay for

**[4:04](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=244s)** H1 the best performance is for both the same but if then switch to H1 performance numer micro microsecs trit was able to leverage gap between tr able to leverage new architecture and that's because tron could adjust not because we use anything like waration just because we were able to adjust the block sizes better and that is adjust in time compilation autotuning helps you a lot So building on that we created VLM Tritan backend and with V I mean IBM research and Redhead mainly it runs on all three GPUs available today. It contains multiple kernels for

**[4:52](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=292s)** different scenarios and yeah I'm sorry backend is a little bit overloaded term in the mean it was not our fault VLM decided to have backend and that's how they encapsulate complex attention computations other layers. So that's what it is. So we have Triton only attention back in VLM. Only Triton only attention back in VLM always there. So there no further dependency if you cannot compile flash inf old GPU not supported by any other existing attention backend or some very special requirements like attention SS or special alab all supported by Triton. me a lot of other colleues community contributed thank you a lot for this and

**[5:43](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=343s)** now Jan will take you on a deep dive into attention math deep dive for what's obviously possible sorry deep dive for what's possible in eh in 10 minutes. So ehm in the following slides I try to give you an idea about the ehm the way we designed the trit and attention kernel and I start with the original ehm does work ja attention formulation shown here and we can if we take a very simple focus on an example where we have only one token one head and call mask

**[6:38](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=398s)** projection of single token we in this example which multiply key projections of all the previous tokens in the current sequence we get then the attention scores which represent sort of how relevant those previous tokens are to the current token. ination max convert information in set of probabilities nou is die softmax is often calculated in this way in a more numerically stable fashion because quite sensitive eh and basically what happens you take the maximum score and subtract it from each

**[7:27](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=447s)** individual score And then je you je apply computation. Nou die attention score tensor can be relatively large especially if a long context. So in order to do the computation efficiently most approaches ehm apply a tiled eh or do partitioning into multiple tiles also known as online softmx where we split the row into tiles and process these incrementally. And while doing that, we have to keep track of the maximum and the sum of the exponentials. If the maximum changes across you have to do rescaling and you do the division at the end. So that that's in short the start ehm basically of ja of of of of the description of

**[8:19](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=499s)** what we have to implement in our trut and attention kernel. Nou, it's not only the tiling of the soft max it's typically fused with the tiled matrix multiplication between the query and the en the key key projections and also with the subsequent multiplication with the values and that's one of the core optimizations that flesh attention brought us. Oké. So having described die die computation that we have to perform how can we then implement that ehm in VLM? as a tren attention. Nou Vlamb applies continuous batching. It supports strill and this is an illustration of resulting scheduled batch where VLM has multiple combines multiple prefill

**[9:07](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=547s)** tokens and decode tokens together. Nou in green you see ehm multiple query tokens that belong to the same previl the same prompt same applies to the yellow solid boxes and remaining five with hatched colors are single query token decodes and all of those prefills and decodes belong to different sequences having their own separate KV context. Nou, in order to handle such a badge and do all the competities for all those prefills and decodes, we could do something very naive, meaning that we launch a truit kernel where we have multiple program instances, truit program instances such that each program

**[9:56](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=596s)** instance handles one combination of a query token and query head and attend basically for that combination against context that relates to the corresponding sequence very simple to implement the only thing is that you have a lot of redundancy so eh there will be multiple of those program instances will attend to exactly the same KV context namely the ones that process query tokens from the same prompt prefill but also in case of grouped query attention if that's supported then you have multiple query heads that are mapped on the same KV head and in that case the same multiple program instances will also read again the same KV data out of the KV cash and

**[10:47](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=647s)** that's a very bad utilization of your memory bandwidth so what we did we call it block where basically we try to group all the say previous smaller program instances together in one bigger which all ehm do combine query tokens and query heads together in single program instance that all attend to the same kv as you can see here typically die prefill the de prompt size is not limited can be large i mean for computational efficiency of course you want to have a fix size block In practice for prefill you need

**[11:35](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=695s)** multiple of those queue blocks for decode because there's only one query token involved you have exactly one of those que blocks and you got much better reuse of the KV data. Nou, another example of how search Q block looks like or how we implemented it, we made sure that die ehm the number of elements except in the dimension of the head size in the Q block is is equal to block M and that's comprised of block Q query tokens and block M divided by block query heads so to get to to that block M en onderuit je zie die die K and the V tiles that are processed against that block as described on the previous

**[12:23](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=743s)** slides. Oké, the interesting thing this Q block works very efficiently as we will see in a moment but as I already indicated for decodes you have a single block and in case we have a badge that's small and only consist of of decodes and that that can happen especially if we have very long documents to process then the number of blocks can be less than the number of streaming multiprocessors or compute units. in AMD terminology in GPU meaning that don't use all underutilization and we don't want that. paralyze softm across multiple program

**[13:13](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=793s)** instances yet another key optimization in flash attention specifically in flash decoding and just an example imagine that our whole computation for one particular block and en kv is split into 32 tiles instead processing sequentially we could partition in blocks of eight and then have processed computed basically by four program instances in parallel giving a speed up of factor 4 nou in order to do that because this stuff runs in different program instances we need immediate intermediate buffers to store the results and we need to also launch

**[14:02](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=842s)** subsequently reduction con described we have two types of corals first 2D which is the Q block optimization where we have a launch grid of Q block times KV heads launch grid for the for the triting kernel and that works in the general case quite well and then in case there is not dimension number of 3D kernel that explism and what we implemented is a juristic based selection at runt time between the two kernels which also supports eh

**[14:52](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=892s)** kudographs. A small but important feature what we also implemented in our design is that the tail size that we use is decoppled from the vlm block size en the block size is the granularity at which vlm implements access to the KV cash basically the page size. And that allows more efficient tuning eh options and in addition also we we can a much better support hybrid and states based tend to have larger block sizes. Last but not least compared to previous implementation we had we also developed a persistent 3D kernel implementation where we move back actually from this 3D

**[15:42](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=942s)** launch grid to a 2D and this 2D number of eh streaming multiprocessors per KV head times the KV number of KV heads ehm means that we kind of launch the same number roughly eh as of Triton program instance G in persistent launch instead of not persequence on per base we do work distribution over those streaming multiprocessor we get a very even distribution ehm also the nice thing is in this case only sequences that cross you could say are processed reduction

**[16:42](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1002s)** I don't intermediate structures buffer structures are very small nou how does this work out eh before Burghard show some more endto-end results eh I did some simple experiments with die eh standard VLM eh latency benchmark both on een eh hopper H100 en on een AMD to the right MI300. I basically kept all the parameters at default except for as you can see maybe small in the in the title of the gearf eh the bad size is 128 which forces areic to select the 3D kernel or sorry 2D kernel in this case to start with eh I

**[17:32](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1052s)** used an input length of 500 tokens dat is de prompt and I varied as you can see on the horizontal axis die output length vertical axis normaled latency normaled largest value that was observed and of course in this case lower is better the blue curve is the performance for this benchmark for if we would implement or which we actually did otherwise could shown here this naive approach and green is the 2D kernel where we have the blocks. See it quite substantially improves or reduces the latency and it brings them closer to the red curve

**[18:20](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1100s)** which is sort of our reference which is the flash tension V3. Ehm some time ago we were I think on par or even slightly below for longer outputs eh in the meantime film and also the kernels have progressed. So we have as you can see the green curve at the end is slightly above the red one. But this is also some some something we hope to close again soon also with this persistent eh launch grid. Nou, we also added a curve for flex attention. I cloned the eh the main branch from Vlm two weeks ago. So I that must be flex attention with the Triton eh templates. Ehm yesterday there was a presentation

**[19:11](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1151s)** where flex attention works with the flash attention V4. That's probably faster than this one. But this one doesn't perform very well with this benchmark. Nou on the right we see a similar eh curve actually on the MI300 except that die naive approach is much worse. And the last slide here in this eh sequence is same thing for the 3D kernel. I took bat size one in order to force the euristic to select the 3D kernel. Nou the blue curve is the 2D. Ehm in this case we just have a ja single sec badge with with only a with a long decode. And as you can see the

**[20:01](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1201s)** green curve so the 3D kernel performs much better. The gap is even much better here than previously between the na and the 2D and we close also again to flash attention. There is a small gap basically the whole same story appears applies here as well and we see a similar result for the MI300. So with this I hand over to Borkart again for some further eh end to end eh results. Ja thank you Jan. So Jan presented you offline results so where you could really see the effects of different kernel improvements across that we did. However we also interested in online results. So if we use famous share GPT benchmark and throw it vlm and look at

**[20:49](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1249s)** the TTFT TP and latency and token throughput. So that is on B200 quen 32 billion. uses vlm ben bf attention version flash inf and tr back here in purple fx attention baseline as you see for all latencies we are within% range for the total throughput we are very close to flash attention version 4 and i guess 10% behind for flash inf however our tran code is roughly 800 lines of cod more close similar result and here

**[21:41](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1301s)** roughly times faster flex attention but the same 800 lines of code not only run on Nvidia GPU also run on AMD GPU so here we have exact same benchmark on MI300 our tran backend again in purple and flex attention in orange spaceline library AMD contains mix of you see okay that is tons of lines of code versus our 800 on so hopefully we convinced you that achieves performance portability same code runs across five or six GPU platforms so in the past day yesterday also about helian of our attention

**[22:38](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1358s)** pageel in helion blog post about before read the bloged to show you ja so benchmark 100 again same share gpt benchmark you see okay latency sometimes heel faster and really apply any helian specific optimizations really use also a lot of autotuning for even unoptimized case we already quite close you can look at the code in VLM of course and that I hope I convinced you that performance portability convinc that performance portability is possible demonstrated that Intel Nidare

**[23:34](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1414s)** new models new demonstrated community contribute backel of big thanks to the team that wasn't done by and myself alone if you want to know more we wrote a paper very detailed about how we did it so you can check recording in slow motion in me blog post explaining some of the details and finally we look forward to your contributions collaboration on that and now for now we look forward for your questions I guess we have one minute left okay I guess if are no immediate questions you can find us on the conference all day

**[24:22](https://www.youtube.com/watch?v=dwRWL0SOMX4&t=1462s)** come to us talk to was ehm
