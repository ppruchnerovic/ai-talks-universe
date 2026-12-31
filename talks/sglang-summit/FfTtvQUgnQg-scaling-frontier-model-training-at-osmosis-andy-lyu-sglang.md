---
id: FfTtvQUgnQg
title: "Scaling Frontier Model Training at Osmosis | Andy Lyu | SGLang Summit 2026"
slug: scaling-frontier-model-training-at-osmosis-andy-lyu-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Andy Lyu"]
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-08T00:50:54Z
video_id: FfTtvQUgnQg
url: https://www.youtube.com/watch?v=FfTtvQUgnQg
youtube_url: https://www.youtube.com/watch?v=FfTtvQUgnQg
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Scaling Frontier Model Training at Osmosis | Andy Lyu | SGLang Summit 2026

**Andy Lyu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=FfTtvQUgnQg) · [Conference site](https://www.lmsys.org/)

## Description

Andy Lyu explains how Osmosis keeps GPUs busy during reinforcement learning when agent rollouts finish at different times. He traces an asynchronous training run, then walks through the infrastructure connecting rollout workers and training jobs on the Osmosis platform.

Chapters
00:00 The scaling problem in frontier-model training
00:50 Improving rollout throughput and GPU utilization
02:54 Reading an asynchronous RL execution trace
05:56 Inside the Osmosis platform
06:59 Training long-context models
08:45 Networking the training cluster
09:43 Recovering from worker and cluster failures
10:19 Following a training run end to end

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*1,824 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=7s)** And yeah, that's uh presentation. So in a nutshell what we do, we help companies train So this model can scale from or larger models like We primarily work with data companies and application companies to help push their model into the frontier of the data set or the use case that they're currently working with. So a couple examples is we have companies like Scale and and Search to help power their frontier model training. And this talk we'll talk about how we do this at scale, the recipes we use, and as well as a example of what we see when trying to debug So in a nutshell, the two things that are important for us is one, optimizing the

**[0:56](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=56s)** model structure, and also maximizing our utilization. So we on top of the and the model stack. And it's very important for us that our GPUs are being used as much as we can because this is a cost directly passed onto the customer. And obviously training frontier models are not cheap. But having very high utilization, so some things that we like to talk about in the rollout side because most of our training runs are this means that not only does the model need to run inference on its own input tokens, they also need to access a lot of sandboxes at once for our large batch sizes. And because I E a lot of the tasks actually have a

**[1:45](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=105s)** lot of and a lot of the tool responses are the tokens that the prefill stage of the model needs to process. We implemented to help with. In addition, we also use different data precisions, as we found using a lower position during training and a higher position during an actual training cluster, we're still able to maintain good performance for a long horizon And finally, other techniques like R3 or sports intervening can help us stabilize the training quality itself. The other part is maximizing utilization. So what I what I mean by that is a lot of times it it depends on how you tune different batch sizes, parallelism settings, and concurrency values. Sometimes in agentic runs, the environment we have a behavior with very

**[2:33](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=153s)** very long tail runs. Sometimes it could be only a few step or few shot runs. This dramatically changes the concurrency you can set your log servers to be. And this is something that we do in collaboration with now to help us automate the process of getting the most And the part again is we use the model's dashboard to help us profile and understand the our training So in this example, it's a lot of lot of graphs here, but something that immediately stand out is there's eight lanes of that we're seeing. Each lane represents a node of GPUs. So in this case, this training run is training on eight nodes of NVIDIA P200 GPUs. So in total, there's a 64 GPU run.

**[3:23](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=203s)** And the topology we have set is six nodes are being used for rollouts and two nodes are being used for training. What we found in is that the bottleneck usually comes from the rollout side, not from the training side. In this case, we will over over sorry over allocate GPUs to the rollout side and now only allocate two nodes to train. In the orange line, we can see how many requests each engine is serving. And then we can we can tune the concurrency levels based on the trend of those requests that are coming in. This is not a We see that in the training phase, a lot of whitespace or downtime or GPU nodes are not like doing anything. That becomes problematic even in the long term because that will influence

**[4:11](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=251s)** our overall utilization. Typically in on two level training runs in thousands of GPUs or thousands of GPU nodes, you can expect anywhere from 40% to 50% utilization and for us it's the same. So only seeing utilization is definitely not enough to really figure out what the bottleneck is. You can figure out some surface level details like oh my rollouts are being slow or oh my training is being slow and only change an allocation setting. The other part that's important is to take a look at the actual traces so I think in the age of AI a lot of a lot of what people ignore is really looking at the rollouts or what the agents are doing on the ground and that leads to popular benchmarks exhibiting cheating behaviors and a lot of

**[4:59](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=299s)** exhibiting unreliable features which oftentimes gets marketed to models going rogue but in our case we find that that's usually not what happens. So another part of our debugging session is that we can take a look at the actuals and or the actuals of direct training three of each individual rollout. And on that dashboard we can also see when the model is doing inference, when it's awaiting for a call and how long that actual trace takes over its lifetime. I think it's a little hard to see on here but so you can think of it as you can think of it as just a lot of calls and a lot of generation calls swapping in and out and if we see a single taking a long time that can also be an environment issue. So it goes through a lot of potential points of failure in a

**[5:47](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=347s)** training run. It's really important for us to access visibility into all aspects of the run itself. So this is what we see on the for our We're also experimenting in the closed beta with our customers where they are able to spin up these and I'll show you what looks like in some snapshots here. So some common things that users will see is so they can see that and because typically bottlenecked by generation process, not the training process. A user can see exactly what's happening And a user can also see that each individual batch how long does each and find out, oh, maybe some of my environments have an issue where the reward is too narrow or some of my

**[6:36](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=396s)** environments just don't get rewarded at all and they should be filtered out in the next level. So this is how we figure out whether or not it's an environment issue, a issue, an infrastructure issue, or just a I've already mentioned four but there's a lot more. So I'll talk about the general idea. So what our customers is they find that even though For our use case, it's generally just acceptable. It's a lot more compute efficient. That's why we're able to use just eight nodes to train our when realistically a run that's using 500 600k over 64 nodes

**[7:28](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=448s)** Another part is like how we have stable when all the are typically over 60k Right? We're dealing with a where most consumer training platforms do not support And it's very important for us to have training techniques on top of some optimizations that we've been doing to make sure the runs can can keep running and not collapse early on because once a run collapses, that's also a lot of So some of the work that we've done if you check out our is we've also made as well and help speed up that process. A lot of it is just a step time and as well as training speed. And a lot of to figure out what the optimal

**[8:17](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=497s)** for each model type and model So I can We also fully manage a sandbox infrastructure We built this We also use as our main Proper for It's a pretty popular framework developed by the to evaluate over long 005 is a little bit compressed but this part talks about GPU networking. A lot of times when doing Usually the network is also another Typically because we work with data centers that we don't directly Node-to-node communication can vary depending on Sometimes it's connected via

**[9:06](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=546s)** Sometimes it's connected via Data centers usually don't do a great job And this will yield to things like which creates a that becomes very challenging to because these are silent failures that are not represented today during So what this means is we need to have our own internal dashboard to quality check our data providers in real time to make sure that if we do see any packet loss or overheating or we can directly solve the data center so that they can be resolved. And this leads into having a The idea is your training run is proceeding for a week and suddenly it dies, you want to resume from the latest checkpoint. You

**[9:53](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=593s)** have to be tolerant of all failure scenarios from as small as a single GPU restarting because there's a to as large as the entire data center went down then we need to figure out a way to get the So So are all things that a user do not need to worry about because these are things that we designed on Osmosis to make sure our runs are fault tolerant, performant, and capable. I also really quickly go through a very simple diagram of how a run works on Osmosis. So typically there's no point We use like I said before, we use in conjunction with which is all built on top of the framework. All of our environments are in the

**[10:41](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=641s)** so whether it's data companies or application companies, they provide to us Sometimes we co-design with them what proper look like so we have enough data. And once the training run gets started, we use which is built on top of our JKE clusters where we can very quickly spin up up to thousands of sandboxes at any given time. So in this case, we can have multiple training runs each using two five two four 300 sandboxes each up to 2,000 to 4,000 sandboxes all running on So this makes it very easy for us to control what actually happens and it also makes makes us more confident training A lot of the work we're really

**[11:28](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=688s)** appreciative to the work that the in creating the training framework itself and we've been on the multi-node side in general. In addition, we have been contributing a lot with the on and more performance for which is just Finally, the standard writing results to make sure that anything wants to go wrong, we have immediate three-step backups so that we can resume training runs So overall, this system allows us to perform frontier training runs constantly and we were able to meet down the frontier on many many model classes

**[12:18](https://www.youtube.com/watch?v=FfTtvQUgnQg&t=738s)** from 27 to and yeah we couldn't have done it without the Australian team. So yeah thank you for coming to our talk.
