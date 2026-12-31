---
id: 5Hy7qlWBQdY
title: "Workload Fungibility in the Agentic Era: Bringing Native PyTorch to Cloud TPUs Bill Jia Zongwei Zhou"
slug: workload-fungibility-in-the-agentic-era-bringing-native
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:40:18Z
video_id: 5Hy7qlWBQdY
url: https://www.youtube.com/watch?v=5Hy7qlWBQdY
youtube_url: https://www.youtube.com/watch?v=5Hy7qlWBQdY
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Workload Fungibility in the Agentic Era: Bringing Native PyTorch to Cloud TPUs Bill Jia Zongwei Zhou

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=5Hy7qlWBQdY) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Keynote:  Workload Fungibility in the Agentic Era: Bringing Native PyTorch to Cloud TPUs - Bill Jia & Zongwei Zhou

PyTorch is fundamentally designed to embrace hardware heterogeneity.
From the flexibility of eager mode to the extreme performance of torch.compile and TorchDynamo, the PyTorch stack empowers developers to build truly hardware-agnostic models. Coupled with advanced distributed APIs like FSDP2, extensive parallelism strategies, TorchTitan, inference engines such as vLLM and SGLang, and Helion, PyTorch provides the definitive ecosystem for scaling AI workloads across any silicon.
Today, we are thrilled to showcase this architectural vision in action with a deep dive and some real-world use cases of TorchTPU, now publicly available in OSS.
Co-developed in close partnership with PyTorch core maintainers, TorchTPU showcases PyTorch’s inherent workload fungibility and a production-ready lowering path. By seamlessly integrating with the core PyTorch ecosystem - from modeling in HuggingFace Transformers, training in TorchTitan, and serving in both vLLM and SGLang - TorchTPU allows teams to achieve out-of-the-box pretraining, fine-tuning, and serving performance using the PyTorch code they already know. It is already powering production workloads at top-tier AI labs globally.
To further accelerate PyTorch’s multi-hardware reality and leading position among AI practitioners, we are also introducing a new paradigm of agentic developer experiences. We will demonstrate how long-horizon agentic workflows can seamlessly migrate complex model workloads from GPUs to TPUs. Beyond migration, we’ll explore how you can leverage these agents for autonomous performance hill-climbing—tackling complex, low-level optimizations like quantization, custom kernel generation, and advanced sharding strategies to profile, debug, and extract maximum hardware utilization with minimal manual intervention.
Join us as we explore the frontier of PyTorch hardware heterogeneity, and discover how TorchTPU and agent-driven development can radically simplify your path to high-performance AI.

## Transcript

*1,539 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=0s)** I'm Bill Jia from Google. I'm joined by Zhongwei Zhou from Meta. And we're thrilled to tell you today PyTorch is native on TPU. [cheering] [applause] Come on. So, personally, I have a very deep feeling with PyTorch. I know when PyTorch was created and started back in 2016 and 2017 at Meta. It was built with one simple principle. To embrace many kinds of heterogeneous hardware. And since then PyTorch follows the principle very, very tightly. And as a result we're PyTorch native on TPU today.

**[0:48](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=48s)** It is called Torch TPU. Built right into the PyTorch stack. And codeveloped with Meta's PyTorch team. Open source. And fully available through GitHub today. And eager mode compile mode and fully sharded data parallelism and D tensor and all the stuff you know familiar the stack you already know about PyTorch. But in the backends it is TPU doing the real work. That means you can use TPU by leveraging the PyTorch native code you already have without rewriting the pipelines. And under the hood

**[1:37](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=97s)** we have implemented about 4 that about 450 tensor 810 tensors and ops. And we have validated more than 5,000 the most downloaded hugging face models out of box. Right street using PyTorch PyTorch TPU on TPU ML hardwares. And Torch TPU is already very actively powering large-scale pre-training and fine-tuning post-training and serving for large TPU customers. Okay, let's let's look look under the hood. Starting with the eager mode. And that's how PyTorch developers start to build and tune the AI models.

**[2:28](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=148s)** And unlike PyTorch XLA, there are just simply no lazy tensors anymore. Torch TPU plugs straight into the PyTorch dispatcher. And there are three eager modes that Torch TPU Torch TPU supports. The first one is called strict eager mode. It dispatches AT&T ops one by one asynchronously to give the developers the exact imperative execution experience. And porting starts by simply changing device to TPU. The second mode is full PyTorch semantics. It does line by line debugging and supports strided tensor views and in-place mutations and provides a

**[3:18](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=198s)** synchronized debug eager mode. Then, if you want more speed, you can simply turn on the defer and fuse mode. It fuses ops on the fly. And by doing so, you can get more than 50%faster velocity and while reducing the peak HBM memory consumption. Okay. Using eager mode, assuming you're done, you know how your model works and you have debugging everything. Now, you're very happy. You want to put everything to production for large-scale, let's say, pre-training or post-training inference. Cool. At this moment, you really want high-performance. No worries.

**[4:05](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=245s)** Turn compile mode on. And torch compile is your friend now. Torch TPU captures graph with standard torch dynamo and lowers eight straight into HLO and XLA. And if supposing if you need custom kernels, no problem as well. Wrap your own palace kernel or simple grab existing ones from Toku Max TPU kernel library. And you can call these kernels what PyTorch function interface. That's [snorts] it. Really simple. This exact pass torch compile paired with palace [snorts] or Toku Max kernels is what all the our product top production TPU customers use today for frontier

**[4:54](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=294s)** training or high-throughput serving. Now, everything works. You may wonder, is this really fast? And it can stay fast at scale. So, that Google internally TPU support Gemini. This model creation from research production 100%with no TPU can be fast. But, what about TPU runs torch TPU run on PyTorch? So, we tried optimize on the inference side. We try to optimize the open source model using torch TPU. We run the workload on TPU. And see for example on the right on the right hand side, we optimized the Q1 models 397B this model. And we get very very encouraging results. The throughput

**[5:43](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=343s)** for this for TPU, we got we got the top industry performance results. On the training side, and we run the Q1 38B training models. And we got as high as more than 50%and M MFU. Now, if you want to scale this up, we tried Q1 335B models using 256 chips we got almost 30%MFU and every single chip can produce 4,400 TPS per second. Now, we scale up to more than 1,000 to more than 4,000 to more than 8,000 and the entire tool chain we can we find the scaling efficiency is nearly perfect.

**[6:31](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=391s)** And as you can tell on the on the graph, when scale up the scale to more than 8,000 chips, the MFU almost have no drop. Every single TPU chip can produce almost exactly the same TPS per second as you can. So, scaling efficiency is really good. Okay, having said all this just one back end is not ecosystem. The rest of PyTorch ecosystem has to come along. And it does. Now, let's welcome Zhong Wei from Meta onto the stage to talk about PyTorch ecosystem on TPU. Welcome Zhong Wei. [applause and music] >> Good morning. Very excited. So, as Bill highlighted Meta and Google a partner

**[7:19](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=439s)** with the PyTorch ecosystem partner to integrate um Torch TPU into the ecosystem and realize the great performance and scalability. Because Torch TPU plug into the lower level and process group, the integration is smooth. So, Hugging Face models from the hub run through Transformer and PyTorch validated with Torch TPU out of the box. For inference, your beloved VOM, SG LAN now run natively on Torch TPU with the latest inference engine features. For training and IO Torch Titan with Torch TPU supports dense, MOE, diffusion models at scale with the latest PyTorch training features and tools you love. Ray and LMD

**[8:08](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=488s)** scales keep your workloads across hosts and fleets on Kubernetes. All of these is open source and available today, and it is just a beginning. We welcome all of you to try it out and contribute. So, connecting these back to Meta stories with PyTorch, as you know, Meta created PyTorch 10 years ago in 2016, and it is evolving to meet the needs of today's AI research community and Meta internal as well. To embrace the hardware heterogeneity, PyTorch team co-developed with Google to make TPU a first-class native PyTorch target. We make sure that it is built on top of the modern PyTorch stack, so existing workloads migrating to TPU with minimum code changes and scale to full pods.

**[8:58](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=538s)** Like many, many other AI organizations globally, Meta runs most of our production workloads on PyTorch as well. Now, with Torch TPU, we are very excited to migrate our larger-scale LM workloads to TPUs, battle-tested with the performance reliability maintainability, production needs. So, this attaches to Torch TPU building for the community and also building for production. Now, to help all of you to fully utilize the great performance of TPU, at the age of AI and agents, Bill we'll have another announcement today. Bill please. >> Thank you, Zowei. [applause] So, now you understand using Torch TPU, you can build your models.

**[9:48](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=588s)** You can try your models. You can debug your models. You run the model for research. You run the model for uh for production. You got reliability. You got all the performance. You can run the workload at scale. But just those just there's so many use cases where you run the AI workloads on TPUs. As I pre-training post-training inference agent workload. You may want to debug. You may want to monitor. You may want to fix fix all the reliability issues, improve performance. There are just so many different use cases. And I know that as a AI developer or AI engineer, I know your life is super hard, not easy at all. That's why

**[10:36](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=636s)** we built TPU Agent Suite. So whenever you have a questions, you don't have to ask your teammates. You don't have to ask engineer at Meta. You don't have to ask engineers at Google. You can leverage the suite to ask questions and solve your problems. It's a open source set of agents that onboard and tune and serve PyTorch models on TPU. And it installs into the code code coding agent you already use. Cloud Code and Google Anti-gravity at launch, and with more to follow. In this Agent Suite, we have very rich TPU knowledge base with every fact traced to its source. And also we have a number of specialized

**[11:24](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=684s)** agents to help to onboard and tune and train and serve your PyTorch model on TPU. And using Agent Suite, we want your ML journey to be as easy as possible. And again, we have already expanded more version of TPU Agent Suite, fully open sourced, and we want to build the Agent Suite with us together. Because eventually, it is you who use PyTorch TPU using these agents. Okay. Without more talking, I'm so excited to have you try PyTorch TPU. And you can scan this barcode to start building today. And we also invite you to join us for further deep dive sessions on PyTorch TPU.

**[12:12](https://www.youtube.com/watch?v=5Hy7qlWBQdY&t=732s)** And we have TPU Agent Suite sessions and also serving with VM and SG LAN and also training on Torch Titan. Thank you very much. Enjoy today. [applause]
