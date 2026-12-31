---
id: iTGEJutcoJs
title: "RL Is Everything, Everywhere, All at Once | Zhanghao Wu | SGLang Summit 2026"
slug: rl-is-everything-everywhere-all-at-once-zhanghao-wu-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhanghao Wu"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-09T18:33:30Z
video_id: iTGEJutcoJs
url: https://www.youtube.com/watch?v=iTGEJutcoJs
youtube_url: https://www.youtube.com/watch?v=iTGEJutcoJs
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# RL Is Everything, Everywhere, All at Once | Zhanghao Wu | SGLang Summit 2026

**Zhanghao Wu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=iTGEJutcoJs) · [Conference site](https://www.lmsys.org/)

## Description

Zhanghao Wu opens with a simulation in which a small model learns to fly a car and land a kickflip. Training the model on the outcome is only one part of the problem. An RL run also needs rollout workers, trainers, and CPU sandboxes to be available together.

Wu shows how SkyPilot coordinates those resources across GPU pools, using a coding-agent run with slime and SGLang to illustrate gang scheduling, recovery, and the effects of fragmented capacity.

Chapters
00:00 Reinforcement learning on your own compute
02:10 Training a model to fly a car
02:56 Rewarding the outcome directly
04:30 The resources behind an RL run
05:44 Scheduling across GPU pools
06:44 Why all components need to start together
08:40 A coding-agent run with slime and SGLang
10:28 Recovering and managing fragmented GPU capacity

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,036 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=iTGEJutcoJs&t=8s)** Thanks. Hi everyone. I'm John Hao, one of the co-founders at SkyPilot. You may wonder what is SkyPilot? It's on my hat. We are the pilot for the cloud, for the sky. I'll get to you what actually SkyPilot is at the end. Yeah, but just a quick intro. I'm John Hao. Previously I was at Berkeley at the same lab as as G-Lan and also helped create the LMC's org. Great to be back at the G-Lan community and yeah, let's get started. So today we're going to talk about a few interesting applications we see and challenges we see for people who are running RL and how we help people run RL and scale them up. So this talk will be more an 101

**[0:58](https://www.youtube.com/watch?v=iTGEJutcoJs&t=58s)** introduction of like what's the problems we are seeing in RL and what's the like things people run into. And the title actually comes from a blog we recently push out called and also named after one of my favorite movie. RL is everything everywhere all at once. So let me start with a car question actually. Please show me your hands if you have seen the Tesla Roadster's demo last month. Oh, actually a lot of people have seen that. That's great. So yeah, last month Elon like lead that demo for Tesla Roadster which actually drive off the ramp and flies. And his own post says it turns out the future does have the flying car.

**[1:48](https://www.youtube.com/watch?v=iTGEJutcoJs&t=108s)** I believe it comes with a lot of technologies from SpaceX to control the car in the in the air. But as an AI researcher, the natural question we have is is possible the with the capabilities of the LLMs nowadays, can people actually put LLMs to those cars and fly the cars without much help? So we build a physical simulation for that flying car and put LLM as on the pilot seat. And we have four thrusters for that car and every 0.2 seconds we are asked the LLM to make a decision whether to go up or down or rotate the car. And this is the result of the 4 billion parameter Qwen model we RL post-trained

**[2:40](https://www.youtube.com/watch?v=iTGEJutcoJs&t=160s)** in that in that simulation. And both the left and right are the scenarios people see from the Tesla Roadster demo. And one question we have here is how does it compare with those other LLMs like the Frontier LLM models? So here's the result we run for like the simulation for all those open models and also proprietary ones to see how it compares for those Frontier models versus this RL post-trained model. And we can see that all those models like they fail to perform well when it's real time because the car needs the decision every 0.2 seconds, but all those large models needs 1 to 6 seconds to make one decision. And even if we give those models a

**[3:29](https://www.youtube.com/watch?v=iTGEJutcoJs&t=209s)** unlimited time to think, for example GPT-6 Extra, we pause the simulation for every decision and wait for the decision to come back from the model, it still performs worse than the RL post-trained model. So that's explains why post-training is so popular everywhere. Like people are talking about RL post-training all the time because people found that when you have a very specific task you want to resolve, RL post-training is post probably the most effective way to get you a model that's both fast and accurate compared to like prompting those big models. Um that said, getting RL working is not that easy. There's a lot of problems and those problems actually come from the

**[4:17](https://www.youtube.com/watch?v=iTGEJutcoJs&t=257s)** three correct uh properties we mentioned in the title. That is the RL is everything everywhere all at once. So I'll go through them one by one. So in our RL uh in our flying car example, there's trainer uh inference server and also evals. But for Frontier Agentic Rounds, there for example Kimi K 3 uh Cognition's Suite 1.7 or Cursor's Composer, there's another component that's Sandbox. So follow this animation. One agent loop actually prompts the inference engine for some uh open and of course and get the tokens back. And the agent then send those uh generated code to a Sandbox to run them

**[5:05](https://www.youtube.com/watch?v=iTGEJutcoJs&t=305s)** and also reward get the reward from it. For example, whether the task uh passed or not. And then those trajectories will be sent to the uh trainer to optimize the model weights and update the models. Once the model weights are updated, the new model weights will be sent to the inference engine to update model there and continue the loop. So the loop has to be stayed together for weeks if you're running some large-scale RL training. And the Mouse team actually put it very well. It is a distributed system problem. And also um another part of RL is it can be everywhere. Um this is an example NVIDIA robotics team, the Foundation Robotics team uh put out earlier this

**[5:54](https://www.youtube.com/watch?v=iTGEJutcoJs&t=354s)** week called Groot 2. They foundation uh they trained the Foundation model for robotics using Keto Genius GPUs they have, including GB 300s for training, RTX 6000s, L40, etc. And in their paper, they actually mentioned that there are workloads run across heterogeneous GPUs, H100, GB300 for training, L40 for simulation, because no single accelerator could satisfy every stage. And that means like you have to deal with all those different accelerators, and most of the time those accelerators can be spent across different clusters, regions, or clouds, and you need some infrastructure to handle them.

**[6:45](https://www.youtube.com/watch?v=iTGEJutcoJs&t=405s)** The third property I mentioned is all at once. It's also commonly known as gang scheduling. An RL step only starts if every component of it starts. Like there's trainer, there's inference, there's sandboxes, etc. And on the left side hand side, that's something that without a gang scheduling. And we can see that if you have a cluster with eight GPU nodes and you have two rounds of the RL rounds, run A and run B, both of them has trainer and inference. Now let's say if the run A and run B got scheduled at the same time and both of the trainers get admitted and start running on the cluster, neither of the inference engine of those runs can be scheduled because there's no GPU left.

**[7:34](https://www.youtube.com/watch?v=iTGEJutcoJs&t=454s)** And the situation becomes quite tricky now because both of the run are holding GPUs, but none of them can start because the inference has not be scheduled. That's why gang scheduling becomes so important for RL runs, especially when there's a lot of components. On the right hand side with gang scheduling, the run A actually got gang scheduled to the eight GPU node cluster and start running. And after run A finish, the run B gets started without like waiting for without like holding the GPUs waiting. So, for all those properties we just mentioned like those recent AI workloads they have a lot of specific requirements and that's why we

**[8:22](https://www.youtube.com/watch?v=iTGEJutcoJs&t=502s)** they need some modern AI infrastructure to handle this orchestration, scheduling and placement. That's what we build SkyPilot for to we build SkyPilot as a platform that understand those requirements and also connect with the underlying infrastructure. So here is a real example like how you define and run the IO workloads and in this example we use Slime and SkyPilot and we are post training IO and model for agentic coding with data from bugs of real GitHub repos. And here here we have a trainer that uses Megatron to optimize this model weights with four H100. There's external SGLang engines for inference and also there's sandboxes for evaluating and running those tasks and also there's a

**[9:12](https://www.youtube.com/watch?v=iTGEJutcoJs&t=552s)** shared volume to sync the weights between the trainer and inference. So all of them can be actually included in one SkyPilot drop group and here's how we construct it. So SkyPilot gives you a simple YAML interface where you can define the drop group in that YAML. The header says those there there are a few tasks that you want to run in parallel and also there's a inference service that you want to run as the one of the tasks for the rollout. You can specify I want one to three replicas because you want your training to get started as soon as there's one replica is ready but you can still scale up to three replicas to make your run faster. Also on the trainer side you can specify

**[10:01](https://www.youtube.com/watch?v=iTGEJutcoJs&t=601s)** in the YAML and you can point the external rollout URL to the inference service using SkyPilot service discovery the URL generated by that service discovery. And to get it started, the only thing you want to do is Sky Jobs launch and everything gets started at the same time. So that's the easy part. Like you get the RL training started now. The big problem now is when you have a RL training that at scale, you may encounter a lot of issues with for example GPUs failing. There's also the heterogeneity of GPUs if you're running on the latest generation of GPUs. For example, the Nvidia's NVL 72 systems actually

**[10:49](https://www.youtube.com/watch?v=iTGEJutcoJs&t=649s)** they split those GPUs into every 18 nodes you have a rack and in each rack you have high performance network, but if it's across the rack you will get much lower network bandwidth. So you probably want to place your workloads on the same rack, but when there's GPU failures coming all the time it becomes tricky. For example, this is three racks we may have. There's rack A, rack B, rack C. Rack A is running the RL training run we have. There's 12 nodes running the trainer and there's four nodes running the inference. And we have rack B which is almost free, but there's some scattered jobs across that rack from different teammates for example. And there's rack C that's almost full, but there's some spare

**[11:38](https://www.youtube.com/watch?v=iTGEJutcoJs&t=698s)** GPUs. Now let's take a look. If there's a GPU failed on the inference engine, we can SkyPilot can detect that failure and move that inference engine to a healthy node for the job to continue. The same thing can happen to the trainer nodes as well. For example, if there's a trainer node failed, SkyPilot will swap it out with the healthy node. But the problem becomes more tricky now because you don't have spare nodes on the rack A. If there's one more node failed, what should we do? Right? And infrastructure has to be smart enough in this case because actually you can move the workloads on rack B to rack C to bin pack them and

**[12:26](https://www.youtube.com/watch?v=iTGEJutcoJs&t=746s)** squeeze in the training run on rack B instead. So what SkyPilot do is it detects the fragmentation on rack B and move all those like fragmented jobs to rack C and have the RL training run to continue on rack B. So in all these cases it needs some kind of scheduler that oversees the workloads itself and understand what's needed under the hoods. Cool. So yeah, everything I showed here today runs on SkyPilot. It's a platform for people to manage their GPUs and also help you orchestrate and run your AI workloads across your GPU clusters. And we're normally seeing people, teams

**[13:16](https://www.youtube.com/watch?v=iTGEJutcoJs&t=796s)** getting 15 to 35 fleet utilization boost because of the advanced orchestration and also productivity boost because of the ease of use. Just to quickly sum up here, SkyPilot is open source. It started at Berkeley Sky Computing Lab, the same lab as Spark Ray, as Gelan. So this community is pretty close to home for us. And it runs in production for more than hundreds of organizations from Nvidia to Unconventional AI, Apply Compute, Abbreviate, etc. And there's also There's also one quote from our user at at H Company. They're saying SkyPilot is their standard infrastructure layer and it let them scale their online RL to

**[14:04](https://www.youtube.com/watch?v=iTGEJutcoJs&t=844s)** more than 2,000 GPUs on their Kubernetes. So if you're running RL or AI workloads on your own compute, feel free to check it out. It's on at skypilot.ai or whenever you attend conferences look for this hat. [applause]
