---
id: o6hi3-u0Jgg
title: "PyTorch Performance for Agents on Vera Rubin - Ujval Kapasi Keynote at PyTorch Conference NA"
slug: pytorch-performance-for-agents-on-vera-rubin-ujval-kapasi
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:40:18Z
video_id: o6hi3-u0Jgg
url: https://www.youtube.com/watch?v=o6hi3-u0Jgg
youtube_url: https://www.youtube.com/watch?v=o6hi3-u0Jgg
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# PyTorch Performance for Agents on Vera Rubin - Ujval Kapasi Keynote at PyTorch Conference NA

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=o6hi3-u0Jgg) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Keynote: PyTorch Performance for Agents on Vera Rubin - Ujval Kapasi

In this keynote, Ujval will explore what agentic workloads need from AI systems and how the PyTorch stack can address these needs.

Agentic systems introduce new bottlenecks and optimization opportunities. A single request can trigger long chains of reasoning, tool calls, code execution, data movement, and distributed inference.  Training and inference serving software needs to be optimized across CPUs, GPUs, memory, and networking. Using Vera Rubin as a case study, he will show how co-design across hardware and software can improve end-to-end performance, efficiency, and developer experience for agents at scale.

## Transcript

*1,677 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=0s)** Thanks for this opportunity to speak to the PyTorch community. I'm excited. Um, since the first release, uh, Nvidia has been, uh, working to help make GPU innovations available in the PyTorch stack along the sort of AI journey over the last 10 years and and even before with uh, some of us that remember Lutorch before torch even ran on Python. Um when pietorrch did launch on its first version along with Pascal it was like a boon for researchers that were working on a variety of problems including CNN's convolutional networks RNN's and um newly new on the block at that time transformer-based models with the volta generation Nvidia built Megatron LM which at the time was the

**[0:48](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=48s)** largest transformer-based LLM trained and really created the template for how to do model parallel training in PyTorch which is still in use today. And then we built FPA training through transformer engine and brought it to PyTorch which was helpful for building and training the larger new LLMs that were needed to make uh chat bots useful and capable. Then as people started more people started using chatbots they become became more useful. We needed to scale how we served, scale up how we served them and the models also got larger. We introduced F NVFP4 and NVLink72 with Blackwell to um make the serving of these models efficient in projects like VLM and SG lang. Um now that brings us

**[1:39](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=99s)** to today with Vier Rubin and we'll talk about how it's well designed uh through CPU GPU networking storage co-design for agentic workloads but I did want to mention that it's also been it's a two-way been a two-way relationship at NVIDIA we're big users of PyTorch you know I talked to Brian Kotzaro and Mingu and they say like the models that we're building Neimatron Cosmos applied ones like DS DLSS they wouldn't have been possible without PyTorch PyTorch ecosystem and and the community. So um the reason that GPUs um have been so useful throughout this AI journey is that CUDA makes them makes the platform versatile and hence and fungeible. uh and this is a great

**[2:27](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=147s)** fit for PyTorch which you know itself became really popular and gained popularity among researchers because it was able to handle any workload any model. Um together we've been able to you know accelerate training inference RL agentic um and the great thing is as the pietorch stack improves performance it improves performance it makes existing hardware even faster okay so let's look at agentic workloads um they are way more demanding than the previous workload we worked on which was chat and we thought chat was like the mother of all workloads Agentic is like 100x more demanding. Um why is this? So if you think about it, an agent will you know like a coding agent for instance

**[3:14](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=194s)** will read some code, edit it, run some tests on it, read the failures and do that over and over until it gets a result. And um so beyond the like obvious sort of loopdriven reasoning that is going to create more demand, there's a lot of other dimensions to consider. For instance, compute will have to grow to handle all the prefill from the tool call to turn through the prefill from tool call outputs. Um, the memory bandwidth will have to scale to handle and be optimized for handling new attention mechanisms and KV cache management. Uh, storage will be optimized for KV offloading. Scale up networking has to be able has to be optimized for handling the larger models with lots more experts that need to be load balanced. Scale out

**[4:03](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=243s)** networking needs to be optimized to handle for instance weight transfer for RL rollouts and CPUs last but not least will have to be optimized to handle tool calling and orchestration. Now while this might sound like a nightmare I think for like system developers like us it's actually a dream come true. Every one of those dimensions is a golden opportunity for optimization. And you know, if we're clever, we can even optimize across many of these dimensions at once to unlock even more performance with things like uh wide expert parallelism. And and that's kind of what we've been doing at NVIDIA, working with uh partners in open source projects to um optimize the entire PyChort stack from things like Dynamo to inference engines to kernel libraries, compilers, and PyTorch itself. And so what are some

**[4:54](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=294s)** of the results of that? So um this graph here shows a performance of DeepSec R1 running on the semi analysis inference X benchmark which is kind of uh a a example of like what a chat workload might look like and what you can on this chart sort of going up it's more total token throughput to the right is more faster delivery of tokens to each user and what you want to do is move that entire paro curve up and to the right Um, now what's interesting is like the baseline that you see here in gray, that was actually a pretty optimized baseline to begin with. Deepseek R1 had been out for about a year when we measured that in October of last year. GB200 had been out for a while. Um, but even with that, you know, we had our our human experts

**[5:43](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=343s)** at NVIDIA and with our open source partners, they reasoned about it. They optimized across the different software layers and were able to improve the performance 5x over the span of a year on the same hardware which is awesome. So now what about something more recent? So the second graph shows um a newer more modern model Deepseek V4 Pro which is larger it's more complicated has new tension mechanisms it's a new workload. It's the agent X benchmark which is more reflective of a gentic workload and it includes the results of using AI to assist engineers with producing code more efficiently. And here you see that we can improve performance by 2x within the span of only a month. And this is kind of a culmination of everything we've been talking about so far. the how

**[6:32](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=392s)** the fungeability of CUDA and PyTorch to run new workloads, improve performance on existing hardware and how the agentic workload is just ripe for optimizations. Okay, so looking forward, what should we expect? So um on this last graph, you see something that we've been working on internally at NVIDIA where we're using AI agents to orchestrate performance, not just assist engineers with coding, but actually drive the optimization process. And here you can see that within a week of work, we're able to optimize the Kimmy K3 model on Agent X by 1.5x uh just in a week. And I I do like to point out at this point, all of these results are with our PyTorch stack that customers use in production. This is not like some random branch of a benchmark

**[7:20](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=440s)** or something. It's important to note. Okay, so this brings us to Vera Rubin, which I'm really excited about. Now, uh, Reuben, you know, has a new generation GPU, next generation NV link, VR CPU, all perfect for handling the new Agentic workload. And what you can see here is starting with the DeepSc V4 model we looked at on the last slide. Um, with the optimized uh, line that we produced this month, you can see that Ver Rubin out of the box is already 3x faster and up to 20x faster depending where on the paro you look. Um and uh as you can imagine as more people get their hands on Ruben on Ver [clears throat] Rubin and we scale up our Agentic development you're going to see more

**[8:09](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=489s)** faster acceler acceleration of how quickly we can improve these workloads uh not just on this model but on many other models. Um so this is kind of just the start. Okay. Uh I' I'd like to wrap up the talk by going back to what we started with, which is how Nvidia is working with the PyTorch community. Um, with the Vera Rubin generation, this has been the fastest like the earliest in the life of the GPU architecture that we've been able to work with all of our friends to get support upstreamed and into the PyTorch open source uh branch and the open source repo as well as lots of other open source projects and compilers and inference engines. Um, and it's like after demonstrating sort

**[8:57](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=537s)** of a decade of commitment by Nvidia to the stack, um, improving, you know, the longevity of GPUs to run any workloads, it's it's no surprise that there's so much interest in getting this early support. And it's also reflective of, as we saw earlier, the out of the box better tokens per watt, for instance, with with Vera Rubin. And so the result is that as of a couple of weeks ago, several of our open source partners have shown publicly that they've got this their stacks running on Blackwell and are showing performance improvements over sorry on Vera Rubin and showing performance improvements over Blackwell. Um and I just want to point out this is just the starting point for Vera Rubin. These are early results and we should just see rapid improvement over the next weeks and months especially with the help of agents. So um at NVIDIA you know

**[9:48](https://www.youtube.com/watch?v=o6hi3-u0Jgg&t=588s)** our goal is we want to bring performance to the tools that you guys already use. We want um to make sure that there's great support for new open models on day zero. And um we spent nearly a decade working with this community. And now our next challenge is going to be the agentic workloads, but AI agents are also providing us some of the tools that we can use to tackle this problem together. Okay, thank you. I'm gonna leave before everyone tackles me for Ver Ruben.
