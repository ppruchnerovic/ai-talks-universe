---
id: ume05XxYxME
title: "Getting More from Local Hardware | Yannik Marek | SGLang Summit 2026"
slug: getting-more-from-local-hardware-yannik-marek-sglang-summit
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Yannik Marek"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-08T17:40:24Z
video_id: ume05XxYxME
url: https://www.youtube.com/watch?v=ume05XxYxME
youtube_url: https://www.youtube.com/watch?v=ume05XxYxME
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Getting More from Local Hardware | Yannik Marek | SGLang Summit 2026

**Yannik Marek**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=ume05XxYxME) · [Conference site](https://www.lmsys.org/)

## Description

Which change will help a local generation workflow most: caching a node, moving weights out of VRAM, or using lower-precision math? ComfyUI creator Yannik Marek walks through those decisions for image, video, and audio models. He shows how file-backed loading and weight streaming let a machine run models that exceed its GPU memory, then explains when quantization helps with memory, compute, or both.

Chapters
00:00 Running generative models on local hardware
03:00 Reusing work with graph caching
03:56 Loading and releasing weights with dynamic VRAM
06:16 File-backed loading and system memory
07:48 Streaming weights while the GPU computes
08:32 Quantizing weights and activations
11:56 Matching each bottleneck to an optimization

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,607 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=ume05XxYxME&t=7s)** So, yeah. Hello, everyone. So, I'm going to be talking about ComfyUI. So, first of all, how many people here know what ComfyUI is? Okay. [laughter] So, yeah, for those we who don't know ComfyUI well it's I feel we're a bit out of place in this conference because ComfyUI is mainly for diffusion models, which means video, image, and we're pretty much focused almost entirely on on the visual AI space, which is very different from the LLM space. And something which is also a bit different is that we focus we have

**[0:57](https://www.youtube.com/watch?v=ume05XxYxME&t=57s)** traditionally only focused on the local AI space. So, that means how like figuring out how to run all these models on low-end hardware, which is very different from the hardware they're trying to sell you in the back over there. So, this is Yeah, so I 'm going to be talking quickly about how we manage to run these models so effectively on local hardware. So, first of all, the main difference between a diffusion model and an LLM in terms of the optimizations is that they LLM is mainly memory-bound, while

**[1:46](https://www.youtube.com/watch?v=ume05XxYxME&t=106s)** diffusion models are usually compute-bound. So, that means that the bottleneck on your local hardware for these models is going to be the pure compute side. So, essentially all the optimizations we do is lower memory usage and increase compute utilization. So, let's see. Yeah. So, what so at ComfyUI we support NVIDIA, AMD, and yeah, we support both NVIDIA and AMD local GPUs very well. Intel a bit less. Apple we wish we would support more, but we will in the future. It works, but it's it's not great right now.

**[2:36](https://www.youtube.com/watch?v=ume05XxYxME&t=156s)** So, yeah. So, basically what ComfyUI is is you can run these super advanced audio video model pipelines on your local machine and our and cloud machines. So, yeah, it's basically a very powerful visual AI workflow engine. So, yeah. And the one of the things we do is we at the higher level work, which is the workflow level, we we cache results between the different So, let's say a diffusion model pipeline is usually different models working together. You have the the usually you have the text encoder, the diffusion

**[3:24](https://www.youtube.com/watch?v=ume05XxYxME&t=204s)** model, the VAE. So, one quick optimization is if you're used if you're generating multiple videos or images, for example, with the same prompt, then the text encoder will only run once and then the diffusion model so will run once per different generation with a different seed. So, yeah, so we we avoid repeating work as much as possible on the higher level. And yeah. The The thing we do for to work on local hardware is we adapt to the available memory. So we only load model weights when they are

**[4:15](https://www.youtube.com/watch?v=ume05XxYxME&t=255s)** actually needed. So we have this very advanced system where say we want to inference a diffusion model on your local GPU. Well, if the diffusion model doesn't fit entirely in the memory we're we're actually going to load asynchronously the the weights needed for the specific operation and if since we do it we do that so efficiently for most models there's actually no penalty to just loading weights on demand versus if the weights would actually fit on the GPU. So yeah, and then we basically it's a

**[5:03](https://www.youtube.com/watch?v=ume05XxYxME&t=303s)** system where we there's a new weight that's needed to to run a specific let's say a linear operation. You have your new the weight is stored in the RAM or on the disk. It will before the operation gets executed it will load it will free old weights and load the new one and assuming your hardware is good enough we do this efficiently enough where the where actually the the memory on the GPU doesn't actually matter anymore. So if you can load the weights fast enough there's like for example if you have a

**[5:53](https://www.youtube.com/watch?v=ume05XxYxME&t=353s)** a 20 gigabyte model and doing one iteration through it is takes five seconds then you can essentially load the entire thing from disk from a fast NVMe drive and not lose any performance, and that's that's what we're doing, which yeah. So yeah. And also since local hardware, especially now with RAM prices getting very high, like they have less and less memory so so what I like I talked about in the previous slide you we we are actually instead of the old way we were doing things is like is loading the entire model weight into the RAM and then streaming it from the RAM into the GPU

**[6:43](https://www.youtube.com/watch?v=ume05XxYxME&t=403s)** on demand, but but we actually realized that you can actually do that straight from disk if you do it efficiently enough for models that are for especially for big like video models, one iteration through a video video model is pretty slow. So that means you can actually load the weight straight from disk, which means you don't actually need any RAM to inference those models efficiently as long as you're So if you have a fast enough disk, you can saturate the compute on the GPU and you don't really need any VRAM or RAM. You still Well, the the bottleneck of

**[7:32](https://www.youtube.com/watch?v=ume05XxYxME&t=452s)** the RAM becomes the uh basically how big the image you can generate or how long of a video you can generate in one go since we're not offloading the activations. So yeah, that's how this works. But yeah. So Okay, yeah, that explains like bit what we do. We use the Well, if you do have RAM, we use pinned system memory to just speed up the transfer between uh like if you have a bunch of RAM come see why will use it. It's going to load, keep keep the models loaded in RAM and then used the pinned memory, especially on the Windows cuz Windows really Windows really likes putting your

**[8:23](https://www.youtube.com/watch?v=ume05XxYxME&t=503s)** the model weights into the page file for some reason. So the only way to avoid that is to pin the memory. And yeah. So another optimization which while the second major optimization which we do is int eight. For some reason int eight on NVIDIA consumer GPUs is extremely fast. So so since these diffusion models are compute bound, like the only way to optimize them more is to increase the compute. And one way we can do that is just by doing calculations in int eight since

**[9:10](https://www.youtube.com/watch?v=ume05XxYxME&t=550s)** least all the consumer GPUs right now have very fast int eight. So we have all these So basically we have our own quantization methods which Well, how we develop this is one of our developers asked his agent to come up with the best four bit and six bit quant that used the int eight as the int eight compute for the activations and iterated that a bit and we came up with W4A8W6A8. It's yeah. But the main optimize So that's to make the the weight smaller by trying to not lose too much quality. But the main

**[9:57](https://www.youtube.com/watch?v=ume05XxYxME&t=597s)** optimization is the int eight compute. So and how we how we make how we don't lose too much quality when doing int 8 compute is um optimization called It's uh that's how uh basically by uh yeah there's a it's a trick to not lose too much precision while doing int 8 compute. And with that we can like on a like on a 50 90 for example int 8 is four times faster than BF 16 or FP 16. So yeah that's

**[10:45](https://www.youtube.com/watch?v=ume05XxYxME&t=645s)** so with this you get a lot better yeah so that's yeah you get four times faster and for some reason two times faster than FP 8 which I don't understand I don't really understand why that is but you'll have to ask NVIDIA. But yeah and cuz for example on yeah on other GPUs int 8 is two times faster than the 16 bit which is what you would expect. But yeah that's why and int 8 works on like 20 series, 30 series, 40 series, 50 series where it gives similar gains so it's a it's a no brainer when we're

**[11:34](https://www.youtube.com/watch?v=ume05XxYxME&t=694s)** trying to just make things work well on all of these consumer GPUs. And it also it's also pretty fast on the like on the Blackwell server GPUs not the the only exception is the the B 300 but I mean we're not using any of these yet so it's fine. And yeah so yeah so to resume the like what we do is yeah so yeah if model weights are bigger than the VRAM, well, we just use our dynamic VRAM system to stream them from either from RAM or from disk with uh

**[12:25](https://www.youtube.com/watch?v=ume05XxYxME&t=745s)** almost no performance penalty. We have uh yeah. If you don't have any RAM, we just load the weight straight from disk, assuming you have a fast NVMe drive. So so if you want to make the cheapest computer that can run diffusion models, I you should invest in a a fast NVMe drive and a GPU with fast compute. And that's pretty much all you need. So cuz those are those are the two main bottlenecks. You can like you can get away with low amounts of system RAM, like yeah, like even if you're using a model that is like

**[13:14](https://www.youtube.com/watch?v=ume05XxYxME&t=794s)** 30 GB you if your system has 32 GB of RAM, you'll be fine with with all of our optimizations. So yeah, and yeah, that's uh I mean yeah, that's the ComfyUI uh and yeah, basically all the images on these slides were made with ComfyUI, of course. So that's uh yeah. And yeah.
