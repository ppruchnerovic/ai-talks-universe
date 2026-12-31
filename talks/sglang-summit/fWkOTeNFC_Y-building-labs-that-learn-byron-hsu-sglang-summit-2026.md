---
id: fWkOTeNFC_Y
title: "Building Labs That Learn | Byron Hsu | SGLang Summit 2026"
slug: building-labs-that-learn-byron-hsu-sglang-summit-2026
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Byron Hsu"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-08T17:38:41Z
video_id: fWkOTeNFC_Y
url: https://www.youtube.com/watch?v=fWkOTeNFC_Y
youtube_url: https://www.youtube.com/watch?v=fWkOTeNFC_Y
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Building Labs That Learn | Byron Hsu | SGLang Summit 2026

**Byron Hsu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=fWkOTeNFC_Y) · [Conference site](https://www.lmsys.org/)

## Description

At Periodic Labs, a model proposes a material and lab measurements tell the team what they actually made. Byron Hsu follows that loop through synthesis and X-ray diffraction, then explains how the team trains Neon on those results and runs long-context reinforcement learning workloads with SGLang.

Chapters
00:00 A lab that learns from experiments
03:22 What changes when RL moves into a physical lab
04:14 Proposing, making and identifying materials
06:50 Reading an unlabeled sample from diffraction data
07:44 Comparing models on the same lab data
08:46 Inference infrastructure and router replay
10:36 Low-precision rollouts and off-policy correction
12:18 The Lemonade training framework

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,153 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=7s)** [applause] Hey. Thank you so much. It's a great honor to be here. And yeah, I'm from Periodic and my name is Byron. So today I want to talk about something more special, probably very different from other people are talking about. So basically I'll talk about how we're building a physical labs that can keep learning. So just give a brief intro about our company. We're Periodic Labs and our main mission is to accelerate science. And we have a high throughput labs in Menlo Park running a whole day and we run also run a lot of physical simulation like DFT. So we have three pillars. One is machine learning, the other is simulation. The third one is a lab and we hook up everything together

**[0:56](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=56s)** to become a closed loop. And our initial goal is that we want to leverage AI to discover new materials just like newer superconductor or magnet. And AI is embedding everywhere into our equipment. Like we use AI a lot to find like field experiment and then to come up with new ideas. And I'll break down the topic today into three pieces. The first part I'll talk about how we teach AI to different physical experiments. So as we all know, now AI is very, very good at coding. So AI has basically learned to model the digital world very, very well. And next we truly believe that it can help us to build a physical world.

**[1:45](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=105s)** For comparison, in the digital world the model learned from the Internet and the reward is very verifiable like language, math, and code. And we believe the next exciting field will be physical world. So we learn from scientific process just like you learn from any like multi-step coding process. And the experience will grow very very large, so we believe we need to train our custom model instead of just using uh in-context learning. And this is the uh closed loop I just described it. So we have our own lab and yeah the thumbnail in the first slide is actually a a true picture of our lab. So we have our own lab and the lab produce some data and then we train our own model uh which we call

**[2:34](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=154s)** scientific AI and then the model propose new experiment and then we use the new experiment to feed into the lab and then it keep looping. Yeah so uh our initial focus is uh materials and here I'm talk about why do we think material is important. Uh we believe that everything now uh everything in AI now is bottleneck by materials. For example chip design and then fab like TSMC they are all very eager to find out new material. But most of the material industry are still very traditional like they usually don't use any AI do everything by hands and we believe that uh we're about to revolutionize it. So yeah here's a compare so we do a lot

**[3:22](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=202s)** of RL. Here's also one going to talk about in the last part how we build our RL infrastructure. So the RL in physical world and digital world are very different. So on the in the digital world you can easily spin up many many agents and the roll out finish very fast usually uh minutes or hours. But in the physical world each each experiment is very very long because you need to hook up with the uh physical experiment and the reward is often very hard to define. So we have we spend a a lot of effort to define uh good reward. So between different experiments we can learn from the data we already have. And yeah, so Neon is a model we train internally using our lab data.

**[4:13](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=253s)** And here's a scientific loop we do at periodic labs. There are three processes. The first one is what to make. Like we want to know what is the material we want to make. And then next we want to come up with the recipe to consistently reproduce it. And then the last one is when we have a materials, how do we characterize it? Mainly like look deeply into a material to understand what is the element inside. And every turn of the loop at the new experience and we feed into our model and then it will come up with better proposal. So what to make? Yeah, so this is like going back to the high school science

**[5:00](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=300s)** class. Basically materials are arrangement of different atoms and the arrangement defines the properties. And how to make it? So this is pretty much like training a model. So we need to have a consistent recipe to to reproduce it. And with the help of AI we find is very useful because AI can have a very large context lens and it can grab a lot of historical data and then come up with a pretty consistent recipe. And the last one is to see what was made after we actually produced the material. So yeah, this is actually pretty interesting. So we use an approach called X-ray diffraction. We call it

**[5:49](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=349s)** XRD. Basically you hit X-ray onto the material and then it will show you a plot and then based on the plot you can derive what is the actual elements inside. I'll show an example later. Yeah, so this is like uh every card is a experiment and then we accumulate so many cards. Uh this becomes our training data and this grows every day and when we feed into our training pipeline. So yeah. So this is the difference of today's model and periodic AI. So today's model mostly just train on some paper, some scientific paper or some like literature, but in our uh training approach we actually record all the

**[6:36](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=396s)** process of the experiment we did in the in the lab. So it's more aware of what every step is doing, what goes well, what goes wrong. Yes, so this is the XRD uh diffraction I just mentioned. Basically you hit the XRD uh you hit the X-ray onto the material and it produce a a plot and then you can use the plot to derive the material inside. And previously it requires scientists to spend like multiple days to actually characterize it, but we found it's super useful to use agentic AI to to help with it. So basically it's like you do some you do some sampling and then you call some uh simulation tool and then finally we'll

**[7:26](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=446s)** come up with the answer. So this is an an example of XRD rollout. So we uh we do some sampling and then some tool call and then it spend like two hours to come up with the actual elements. Yeah, so yeah, here I want to talk about why we want to train our model. Uh basically the main reason is that the scientific data are very large and very messy and usually they cannot easily fit into uh a model context length. So we believe that in order to truly let the model understand uh how science works, we need to feed all the experiments into the uh into the model weights. And this is actually true. So we did

**[8:14](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=494s)** some experiment and then we found that as the uh scientific data grow, the EVE score also grow accordingly. And [snorts] this is a uh a result from our blog post. Uh we trained our own uh model based on Kimi K 2.6 and the initial score was only 3% but after mid training our RL is surpassed uh GPT Extra. Yeah. So uh lastly because this is Ascend Summit, so I will talk about Ascend and our R infra. Uh the first part is inference. Uh so here we're using Ascend and we do a lot of collaboration with the Red XR people. So uh the first part we did is we do a

**[9:07](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=547s)** lot of optimization for router replay. Uh the first thing is that we found that uh under DP attention uh if one of the rank is exporting the routing expert, it will like interrupt the whole group. So the solution we came up is that we only return uh the new uh the new delta output and then we cache all the historical uh output from the uh on the client side. And we found that it improved the latency a lot. So it uh reduced the CPU CPU overhead from around 100 to around 2 millisecond. And recently we have onboarding to GB 300 and we found that uh router replay is quite sub optimal layer. For example,

**[9:56](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=596s)** GB 300 the CPU uh memory is very limited but the initial but original Ascend implementation is that it replicate the CPU host cache on every ranks uh which is a waste. So, we [snorts] forced it to only uh enable on the on the rank that actually needed. And it reduced the uh host cache a lot. And the main benefit is that we can use the CPU RAM for like hierarchical cache or other sandboxing thing. And also we found some communication bottleneck like it's doing some redundant work. So, we also fixed that and it improved the latency. And the next thing is the uh low precision rollout. Because um GB 300 is very essential for the large model to

**[10:44](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=644s)** use NVA P4. Uh but if you use NVA P4 like if you use like W4 A4 and the trainer has to use uh FP4 too, that means that the trainer will become quite unstable. So, the approach we have taken is that we use WA uh W4 A16 kernel from Human Zen uh from And then uh we use uh fake quantization on the training side. And we felt that it's much more stable than uh without doing uh QAT. And then it also give a lot more uh KV cache headroom compared to pure BF16 baseline. And the last slide is about how do we uh correct the off-policeness? Because as I

**[11:33](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=693s)** mentioned uh scientific rollout is very very long. So, it can introduce a lot of off-policeness. And the approach we have taken are uh three folds. The first one is that we contributed uh replace sampling mask like top P top K. Uh this is a joint work with model uh especially with Yeah, [snorts] and then the second piece is that we use the recently very famous paper score sampling. And then we also use uh mask importance sampling. Yeah, and basically uh if you look at the graph, it makes the training much more stable. And then I'll talk about training. So on the training side, our very strong training lead

**[12:23](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=743s)** write a new trainer from scratch. So we are not using Megatron. So we build our own in-house training framework recently. This is a joint work with NVIDIA. So basically the the design principle is that it's very Asian native, meaning that if you want to add a new model, you can do it very easily, mostly no human intervention. And it's broken down into three pieces. The first one is execution, like training step, optimizer update or checkpointing. And then the second piece is we define model files like architecture, recompute and precision. And then we also have a lot of shared blocks just like different layers, parallelism and optimizer and kernel.

**[13:11](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=791s)** And this is a performance on GB 300. There's no baseline, but believe it's pretty good. Yeah, and yeah, this is a real production run from our internal training. So we're doing K3 on GB 300 and and with QAT. And also we might open source the trainer soon. Yeah, and the last piece is sandbox. So for sandbox, we also build our own from scratch. Basically similar to everyone, similar to model, we're building on top of Gvisor. And the special thing is that we we made it closely integrate with CERN. So because our orchestrator is CERN for IO training, so we make it

**[14:01](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=841s)** embedded with CERN. For example, when we have IO job and then we will also spin up sandbox pod on Kubernetes. We're running CERN CERN on Kubernetes. So we also spin out the uh sandbox we call it P-box. P-box job on serve. And then it's completely isolated from the training or inference job. So we can avoid uh like training job hit uh OM because the agent writes some stupid OM code. Yeah. And we found that is the performance is very good mainly because uh we don't need to go through egress outside to the external provider. Everything just stay uh within our own network. So the throughput is pretty

**[14:50](https://www.youtube.com/watch?v=fWkOTeNFC_Y&t=890s)** high and the routing time is very short. Yeah, this is my presentation. Thank you so much. [applause]
