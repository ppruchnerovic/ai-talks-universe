---
id: wTALpUXa_Es
title: "Same SGLang, New Neuron: Inference and RL Rollouts on Trainium with TorchNeuron"
slug: same-sglang-new-neuron-inference-and-rl-rollouts-on
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-08T00:41:30Z
video_id: wTALpUXa_Es
url: https://www.youtube.com/watch?v=wTALpUXa_Es
youtube_url: https://www.youtube.com/watch?v=wTALpUXa_Es
tags: []
topics: ["Enterprise adoption & strategy", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Same SGLang, New Neuron: Inference and RL Rollouts on Trainium with TorchNeuron

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=wTALpUXa_Es) · [Conference site](https://www.lmsys.org/)

## Description

Pinak Panigrahi and Alex Nails walk through the SGLang-Neuron plugin for AWS Trainium. They explain where TorchNeuron fits in the PyTorch stack, how the backend overlaps data movement and compute, and how it handles tiered KV caching, disaggregated serving and Miles rollouts.

Chapters
00:00 Serving and RL rollouts on Trainium
00:42 From a Trainium chip to an UltraCluster
02:36 TorchNeuron’s PyTorch backend
05:00 Inside the SGLang-Neuron plugin
07:54 Overlapping transfers and execution
08:50 Adding DRAM to the KV cache
11:02 Splitting prefill and decode
13:58 Running Miles on the same stack

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,128 words · source: supa (en, exact timings)*

**[0:19](https://www.youtube.com/watch?v=wTALpUXa_Es&t=19s)** So, so first we'll spend some time talking about what exactly talk about the chips, EC instances and the... and then introduce what the... and subsequently Alex will talk to you about some of the features, some of the models supported and give you a sneak peek on what exactly is. So, let's start at the bottom of the stack and then work our way up. So at the core of the compute unit is the neuron core. So every neuron core essentially has four different compute engines. Some of you might already be familiar with what but for those of you who are not these are some of the details. So you have a tensor engine which essentially is a compute engine that's responsible for matrix multiplication

**[1:09](https://www.youtube.com/watch?v=wTALpUXa_Es&t=69s)** and then there's a vector engine that's responsible for all computations in which the single output element depends on multiple output elements. Scalar engine is then responsible for computations where the output element is dependent on a single input element and then GPU simply is and with all of these compute engines you also need on-chip memory. There are two different kinds of on-chip memory, S buffer and P sum. P sum is the on-chip memory that actually stores the matrix multiplication results from the tensor engine and so on. If you're actually writing kernels on you won't actually pay attention to on-chip memory and ensure memory optimization and so on. And multiple neuron cores actually constitute a single chip.

**[1:57](https://www.youtube.com/watch?v=wTALpUXa_Es&t=117s)** As a single chip has multiple such cores and eight such cores and then chips from what you call an instance or server. And then multiple servers form an ultra server and multiple such ultra servers form an ultra So as these models grow in size, you have like prefill servers, decode servers and so on and you transmit that's over and that's when these ultra servers and ultra boosters picture So how does PyTorch work on That's the framework that most of you are already familiar with piece

**[2:45](https://www.youtube.com/watch?v=wTALpUXa_Es&t=165s)** support PyTorch essentially through a couple of different dispatch paths. One is the where neural latches onto the private dispatcher just like CUDA and CPU you are just another device for PyTorch and then the other path is Torch Compile. So in Torch Compile you have Dynamo that actually lowers into a graph and then the neural Dynamo backend actually hands that over to the neural compiler for compiling and generating the final that's executed on the hardware that's And then you also have on the top right there Nikki Kernels NKI here stands for Neural Kernel Interface. So certain operations that you want to optimize further you write your own

**[3:33](https://www.youtube.com/watch?v=wTALpUXa_Es&t=213s)** kernels and then plug it into the same program as a special custom op in your PyTorch code and the neural compiler generates the The neural runtime is essentially the glue that actually manages the dispatch and execution of all of the graphs So now since you have PyTorch running all of the frameworks that are actually written written in PyTorch also work on for training that would be Transformers and all associated and on inferences, transformers, diffusers, and today we'll be focusing on SG Lang Neuron and Miles, which is a post-taking library from Radix Art. And all of these frameworks again work either through eager mode or which

**[4:19](https://www.youtube.com/watch?v=wTALpUXa_Es&t=259s)** compile uh and which will facilitate Neuron, which is our So introducing SG Lang Neuron or SG Lang here, I think most of you are familiar with this. If you weren't, we wouldn't be here today. But so what exactly does bringing together Neuron SDK and SG Lang bring to you? That's SG Lang users now have access to a new hardware to run all of these large language models, any of these models and so on. And Neuron SDK users or training users have access to SG Lang, which is state-of-the-art serving framework. So Chainer is supported on SG Lang through a plugin which we call as the SG Lang

**[5:06](https://www.youtube.com/watch?v=wTALpUXa_Es&t=306s)** Neuron plugin. SG Lang core still continues to have all the API server logic that it's Radix cache, web aggregator serving protocol, and all of the other theater things. In the plugin, we specifically implement neuron-specific model implementations, different and different touch points in that and integrations with the model implementation where you have attention projections, and so on. And then all of the parallelism techniques are also implemented in the plugin itself. There's a parallelism, mixed parallelism, data parallelism, pipeline parallelism, and so on. And then you also have And we also have an extension of the graph runner, which is actually responsible for

**[5:55](https://www.youtube.com/watch?v=wTALpUXa_Es&t=355s)** compiling and dispatching the to the runtime, neuron runtime for execution. So all of this is written of course in PyTorch and is loaded through and then essentially the compiler and the neuron runtime handles the executables to for execution on the Yeah. Yes, but Neuron today is public. It's an open source repository and we support multiple different models here. GPT OSS, when three, when three point five, the dense model family and the model family. We all have day zero support for Kimi K three point one. We also support GLM five point two, five point three and DeepSeek as well. So

**[6:41](https://www.youtube.com/watch?v=wTALpUXa_Es&t=401s)** with this, I'll hand it over to Alex who will talk to you about some of the specific features that we have in the plugin and also give you a sneak peek on Hey folks. I'm Alex and so yeah, I'll I'll take it off where So I also want to quickly note that Kimi K three point one was the first day zero support for the training hardware. This was I think a very important goal that as we see what abstractions are left actually for inference engines, what does it actually mean to do day zero model support, right? I think when you look at the training platform, I think this can go pretty well on to our next slide. We we look at what does it mean to have

**[7:30](https://www.youtube.com/watch?v=wTALpUXa_Es&t=450s)** basically perform an execution of in this case a graph for this hardware. And and so in in a concrete example, we look at and the mechanisms are actually quite familiar, right? You have the same formula and the same kind of architecture as K three, but you basically take a hint from the GLM five two five three architecture and you take DeepSeek's sparse attention in the certain interleave ratio that basically creates K three one. And so all all of these different nuances are relative to the memory harness. But the the core of it is that each graph is to run the like the core mechanism is still you need async execution for large graphs.

**[8:18](https://www.youtube.com/watch?v=wTALpUXa_Es&t=498s)** And so this is a concept we we call device IO within the plug-in. And so what happens here is that for every graph that's being run we have a side stream that basically uploads the next graph and then a separate process that then executes that graph. And so this is actually slightly different than your normal async asynchronous execution, but this actually maps what you would expect out of a hardware aware engineer engineer is the way to do it if you're programming the training device is again through torch run, but it's also different than how you would do a GPU TPU because you're you're taking advantage of the hardware specific implementation details. And so the the final interesting point here is that the way that you actually serialize process queues or process processes to

**[9:05](https://www.youtube.com/watch?v=wTALpUXa_Es&t=545s)** be controlled and it allows you to basically pick your point on the like this this causes stalls if you if you have your queue too big, right? So this is another point of scaling that's important to understand. And and so as we go into points of scale let's talk about actually learning like premier feature of high cache or higher cache. And so this is the core idea that in your L two and L three regions of memory you you need to basically draw from HBM and like NVMe DRAM effectively. And and so going back to this idea of like how can you host efficient executed graphs the core of this is that you and and that this is actually a really neat trick is you declare buffers that exist in every single graph. And the actual graph itself then says, oh well I know I have this free buffer.

**[9:53](https://www.youtube.com/watch?v=wTALpUXa_Es&t=593s)** I know when we fill up something and you you basically fetch your your high cache with three reserved buffers. And and so I think this is the first interesting point. And the second interesting point is that as we have these different buffers, right, they they need to properly map to what is most efficient for the hardware. So one one interesting point and bringing up in hardware is the KV cache itself, right? And so the the KV cache format for Triton is actually different than it is for GPUs, right? You'll see that it's a the formula we use is two times layers pages of these clients. And this is actually different for every single hardware. And so when you look at the XLA serving runtime, this is actually a fundamental feature of XLA where it does not matter the hardware you're running,

**[10:40](https://www.youtube.com/watch?v=wTALpUXa_Es&t=640s)** you can as a black box define your KV cache in a way that's optimal for your hardware. And and so last but not least, we go back to this idea of like how many operations or how many streams can be within an asynchronous execution. And this is the last point of you are efficiently orchestrating your DMA on multi-host and single host and basically taking advantage of all the memory bandwidth here. And and so moving on the when we talk about like again, what is the most performant way to run these machine graphs? This is through pre-compiled code. So effectively you order your files for any given process to the the given server. So the pre-compiled servers are all the same pre-compiled and the servers are the same request. And while for GPUs this is not not as big of a deal, right, where the

**[11:28](https://www.youtube.com/watch?v=wTALpUXa_Es&t=688s)** characteristics are really just smoothed out, for Triton this means that you no longer risk like basically pulled files or anything like that and you're able to have different serving machines that are able to interact with one another. I think the other interesting point here is that your KV cache geometry has to play a major part in your and having the things like mix on other dates these seem very seamless. And this is also an integration you see with And so to close we we we separate the pre-compiled server into different profiles. You'll see like the pre-compiled server itself has its own responsibilities, the And you actually bring this out to sensor layer to the fabric And so I will

**[12:17](https://www.youtube.com/watch?v=wTALpUXa_Es&t=737s)** quickly go over like the So SGL schedule and segregation, right? These these are all fundamental items that belong to the SGL runtime and actually as long as you declare them within the hardware spec, it the whole runtime just needs to have an API to interact with them, right? And and so as a part of the multi-hardware, we've introduced this idea called And back is now adopted by NVIDIA. It's now adopted by NVIDIA training and And and so all of our high-performance plugin go through this path. So this is And so the the path to performance and

**[13:04](https://www.youtube.com/watch?v=wTALpUXa_Es&t=784s)** training is through this scenario with with And and so the like what's next or what we're working on now that we open sourced the to to like if you were to have the SGL project But effectively the next things are some refactors, some new spec and I think this is a core part of if it's really great about the And then lastly, I'm going to touch on And Miles is this that runs And so effectively as you are scaling your compute, right? The the the core And so you can training is a new accelerator that you

**[13:52](https://www.youtube.com/watch?v=wTALpUXa_Es&t=832s)** can use and leverage So you can have crazy different ideas like your NVIDIA as the Or you can even say I want with right? The the goal of of what this looks like is we are scaling in more than one dimension. And as a part of this milestone support just been announced today as well. And this has been validated on Overall, if you have any questions, I would gladly take them after and thank you so much for your time. I really appreciate it.
