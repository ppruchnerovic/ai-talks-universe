---
id: H-FtX5-WXLM
title: "TorchNeuron: Native PyTorch RL on AWS Trainium - From Research to... - Yahav Biran & Alex Nails"
slug: torchneuron-native-pytorch-rl-on-aws-trainium-from-research
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yahav Biran", "Alex Nails"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:41:28Z
video_id: H-FtX5-WXLM
url: https://www.youtube.com/watch?v=H-FtX5-WXLM
youtube_url: https://www.youtube.com/watch?v=H-FtX5-WXLM
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# TorchNeuron: Native PyTorch RL on AWS Trainium - From Research to... - Yahav Biran & Alex Nails

**Yahav Biran, Alex Nails**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=H-FtX5-WXLM) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

TorchNeuron: Native PyTorch RL on AWS Trainium - From Research to Production Without Compromise - Yahav Biran & Alex Nails

TorchNeuron is an open-source native PyTorch backend for AWS Trainium preserving the complete PyTorch experience through PrivateUse1 — researchers run unmodified code by changing .to('cuda') to .to('neuron').

Attendees will learn how TorchNeuron delivers:
- Native distributed training and inference with FSDP, DDP, and custom TP+SP parallelism via standard torch.distributed
- Colocated TorchTitan integration — a TorchTitan learner trains eagerly and debuggably while SGLang serves a compiled engine on the same weights
- Heterogeneous disaggregated Miles integration — an SGLang TorchNeuron worker generates rollouts while a Miles trainer takes steps on NVIDIA
- Per-step weight sync — 29.5 GB HBM-to-HBM over EFA/RDMA each step, refit into a live engine without recompilation, and the trade-offs in each topology
- Custom NKI kernels — flash self-attention with on-chip memory management via Higher Order Primitives

We demonstrate GRPO post-training on the DAPO Math task for Qwen3, in both the colocated TorchTitan and disaggregated Miles configurations.

## Transcript

*1,741 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=0s)** My name is Yahav Biran and I'm from the Annapurna ML team over at Amazon and together with me I have Alex Nails who is from Radix Arc and today we're going to talk to you about cool things we are doing on Tranium on AWS Tranium instances. So a quick introduction. Tranium we are currently running on Tranium 3. This is the fifth um generation hardware but that's not just the hardware. We also introduced PyTorch native in this in this conference. So we are supporting we're globally supported

**[0:48](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=48s)** native so you can train, you can serve your models with uh uh on Tranium in a standard way and not as you we used to do in the past. So this is just a few dimensions on Tranium 2 and Tranium 3 to give you an idea of the out of a possibility. Uh on top of that we're also supporting all the standards that you heard here if you're a PyTorch practitioner, RDMA, supporting nickel and then other standard protocols. Next slide. And so what we are here to do here is to demonstrate this type of of of

**[1:37](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=97s)** scenarios. In this particular in this particular case we are showing Tranium training with Tranium instances. We use Tranium 3 and in this example we trained a model. We we basically thought on a a example where we take a a model 1 3 1 1 3 8 B and we taught it to play tic-tac-toe, right? We did we chose it because we wanted to to to demonstrate reinforcement learning and tic-tac-toe is an interactive fun interactive use case that converge pretty quickly so you don't have to

**[2:27](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=147s)** stare at at at the logs for too long time but but essentially we were able to demonstrate that that training the full end-to-end with GRPO on training 3 and the cool thing about what Alex is going to show you is how we can do it in more in more ways than not just using the the the standard VLLM approach that I used and and I'm going to hand it over to Alex. >> Hi everyone. I have an a loud voice, so I will try to be a little quiet. But today, as you have talked about is, we're we're going to talk about tic-tac-toe. And so, tic-tac-toe is actually a really interesting task in

**[3:14](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=194s)** that it's both multi-turn, but it's also something that models like, maybe you're kind of good at or not good at but there's there's a clear room for discrete improvement. And so in the two scenarios I'm going to talk about I'm going to talk about homogeneous RL and then heterogeneous RL and so homogeneous RL is what it sounds like it's it's the RL you know and love. You have a trainer, you have a rollout engine and they are both using the same hardware, the same compiler, all that good stuff. And so through a lot of Yuhav's good work, this is the general architecture that you would see for homogeneous RL. You have your trainer which has your monarch or file store, right? You have your sets of chips and then you have your rollouts which are the other sets of chips and you're effectively just communicating over the same fabric. And so the core of what this looks like

**[4:02](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=242s)** is very black and white. It's a it's a validation that we're we're doing the correct task and we're also making the correct choices. So, from the homogeneous RL results, which ran for 3,500 steps, the goal is we saw higher win rate, no mistakes, and well, no illegal moves to be clear. And then, effectively, we showed the model enough samples that it did its proper learning in a stable manner. And so, this these results themselves are quite interesting, right? But, in general, I think the most important thing for for Traefik is how well are you actually getting data in and off the device itself. And so, the the core of this that I actually want to talk about for

**[4:49](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=289s)** homogeneous was the first part of training and reloading. And so, originally, it took us about 30 seconds, then it took us 11 seconds, and I think this is not well documented on the slides, but we actually now almost have it down to 4 seconds. And so, the the core part of this is that when you have actually the same hardware, you are doing things that can optimize for the fabric right? And so, for this like many step actually learning run, we were able to see that we we saw the same illegal moves reduction, right? And we we saw this same really strong result. However, and I think the more interesting part is how does how does this work heterogeneously? And so, the the core problem statement here is like could we take this Tic-Tac-Toe task and also at

**[5:38](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=338s)** the same time maybe make things a bit more complicated. The original problem statement that we we came with was the Quen 3 dense model. You'll notice in the heterogeneous example, we're actually using the Quen 3 mixture of experts model. And this means something quite different, right? It means that you are introducing basically sparsity for your mixture of experts. And so, the kernel and compilers will have very different ways of actually optimizing for performance for this, right? And so, the the core thing here is that we we basically have two completely different pieces of compute that are operating in two completely different ways, and we are making choices that can optimize the scenario. And so, in this setup, we had an H200 trainer and a Trainium 3 rollout engine.

**[6:26](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=386s)** And so, the like kind of three problems which I've alluded to are there's no shared fabric, there's no there's there's no such thing as like nickel, right? Then at the same time, this is different kernel libraries, different implementations, and a lot of this was making sure that log probs were reproducible, what does like batch invariants look like, right? And then I think the last thing was for the initial experiment that I chosen to do for heterogeneous RL, I I chose a very large batch size. And this is because despite policy lag, I knew that the setup here required that we were completely saturating the Trainium engines to properly make sure that we could start like an async run if we were to scale this up. And so, going into the more specific architecture of this, like the the trainer itself, I don't think people actually care about too much because the

**[7:15](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=435s)** trainer is an H200 node. This is actually kind of like a known quantity. It's how do we get the communication between these two objects and the rollout engine performant. And so, the first step here was actually doing multi multi-deployment within the same ultra server. So, you'll you'll notice that there's like 16 little cubes in this diagram, but what what that corresponds like one cube to one engine. So, 16 engines on the same ultra server all being and all streaming updates and rollouts to the trainer. And the next part is that we need an efficient way to communicate weight updates for between the trainer and rollout engine. And so, this was done through a basically shared file system through S3. This is using like S3FS if some of you are familiar with it. And what this did is it took the the disk

**[8:03](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=483s)** delta from the weights, uploaded them to a shared S3, and then the rollout used a polar to then do weight updates from a trainer rollout sync. And uh this uh scales quite well. Uh I think the it's noted at like 1 GB takes around 7.8 seconds. This can actually be uh even faster. Uh in the pre-production server that we were using for Trainium 3, um the EFA was uh I think still actually actively going through optimizations that are translating to real customer wins. So, if you were to run this today, it would actually be even even faster. Uh and so, we we look at this overall problem setup, and we see like, "Okay, we we've scaled this out, but what are the actual results?" And so, between the two between the two hardwares, there was only 0.018 nats, or basically extremely low perplexity

**[8:52](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=532s)** for uh consecutive training steps. This uh training run ran for about uh 1,000 steps. And uh this this is very important because it means that as you look to see like, "What is valuable compute? What is like, what is worth the electricity in my data center, right?" Uh you're able to basically make the proposition that, "Oh, I can look at this from the perspective of why uh I I can scale up different parts of my compute to match my needs." Uh and so, uh also this shows that the plumbing works, and in general, uh given that we had done a multi uh multi-model deployment on different chips on the same ultra server, you can scale this up. Uh and maybe there's some more interesting stuff about that, like for what's next. Uh and so, in terms of what is next, uh

**[9:43](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=583s)** the rollout time for this run, I think was uh suboptimal, but it was very promising. Uh in the initial test run I had done, we had seen 5,000 tokens a second. And this was without a router or anything like that. Adding a router and doing a little bit of tuning took us to it doubled perf. It took us to 10,000 tokens a second. And the engine reload originally was 14 minutes because of the actual way that we were managing KV cache. Uh so uh as we uh did more and more performance optimization we got that down to 45 seconds. So all in all as you improve the the infrastructure that goes to these general pieces of serving you unlock heterogeneous RL and really valuable opportunities for your compute. And if any of this is really interesting to you

**[10:30](https://www.youtube.com/watch?v=H-FtX5-WXLM&t=630s)** there is an updates on the SG line training and plugin QR code and then we will also be giving more updates with AWS on some heterogeneous RL work at the SG line summit. So thank you. I appreciate your time.
