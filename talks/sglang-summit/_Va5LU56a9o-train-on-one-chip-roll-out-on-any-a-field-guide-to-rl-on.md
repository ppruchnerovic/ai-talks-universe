---
id: _Va5LU56a9o
title: "Train on One Chip, Roll Out on Any: A Field Guide to RL on Heterogeneous Hardware | Yağız Çalık"
slug: train-on-one-chip-roll-out-on-any-a-field-guide-to-rl-on
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 12
published_at: 2026-12-10T22:29:03Z
video_id: _Va5LU56a9o
url: https://www.youtube.com/watch?v=_Va5LU56a9o
youtube_url: https://www.youtube.com/watch?v=_Va5LU56a9o
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Train on One Chip, Roll Out on Any: A Field Guide to RL on Heterogeneous Hardware | Yağız Çalık

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=_Va5LU56a9o) · [Conference site](https://www.lmsys.org/)

## Description

Can NVIDIA and AMD GPUs generate rollouts for the same training run? Yağız Çalık tests this with Miles and SGLang. He separates the cost of synchronizing a LoRA adapter from the cost of producing enough trajectories to keep the trainer busy. The mixed-fleet results explain why sending equal numbers of requests to engines with unequal capacity can leave a queue running overnight.

Chapters
00:00 One trainer with different rollout hardware
02:48 The agreement between the trainer and rollout engine
04:16 What LoRA changes about weight transfers
05:38 Comparing network and hardware configurations
07:20 When one rollout node falls behind
08:02 A run across four chip types and two vendors
09:14 Routing by capacity across unequal engines
10:14 Next steps for speed-aware routing

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,021 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=_Va5LU56a9o&t=6s)** Hey everyone, I'm Gess. I'm working on and today I'm going to be talking about making on heterogeneous infrastructure, specifically NVIDIA plus AMD on Miles and Yeah. So to recap in the first like if you are going to know four things, here is the four things. First it works we are across four chips with two different vendors NVIDIA and AMD and the generations of the chips also matters like same as AMD as well it worked with 5.3 post training R = 16 so yeah. The second thing is thanks to

**[0:54](https://www.youtube.com/watch?v=_Va5LU56a9o&t=54s)** the wire matters. Compared to Infiniband, Infiniband saves under 2% of the step in this kind of experiments and it will be even less in longer agent rollouts which is the general frontier path right now. And the third is we can add rollout nodes until the trainer becomes the limit or closed it and right now in the frontier it's rollout one obviously so we can add nodes until the trainer becomes the limit or closed it. And the fourth thing in this kind of experiments because of the cross vendor stuff the hard part was the software not the silicon and in different kind of hardware we need to make the software good as well to be efficient. Okay I want to talk about the bad first. So the general bad is every inference

**[1:42](https://www.youtube.com/watch?v=_Va5LU56a9o&t=102s)** server is actually a rollout server waiting for its trainer. So normally training is on one tight island with good networking which is like obviously normally but rollouts kind of only need tokens per second from anywhere. This can be across data center, across different islands, different chips. And yeah, this is the main man. So this is for anyone like who's GPUs don't match, like who's accelerator doesn't match, a spare like a like a mixed plate or capacity rented across clouds or like different regions of clouds. Why now? Because generally in media is very scarce and new kind of computes are generally getting out. Like in we obviously know like AMD, TPU, AWS There's Edge, all of these kind of hardware are

**[2:30](https://www.youtube.com/watch?v=_Va5LU56a9o&t=150s)** getting out there to But these kind of hardware are generally made for inference. But luckily for us, most of the compute is also inference. So we can leverage this hardware to make it run on one So we treat the rollout engine as a contract to include it in our step. For example, the first and probably very important stuff is like numerics. Other people also talked about this. Between the cross vendors, the numerics is very important. So the engine's token probabilities shall match the trainer's re-scoring within the agreed This is very important especially across vendors and kind of hard to do in some situations. And the second cloud is like features.

**[3:17](https://www.youtube.com/watch?v=_Va5LU56a9o&t=197s)** So in normal stock or other kind of repos, it may not support all the features, but that's why we have Miles for example. The engine like for example shall return partial log probabilities, accept abortions, like accept new ways until the I mean while the requests are running. The third clause is like the engine shall accept a over HTTP with no shared collective because there's no nickel between Nvidia and AMD obviously or no no shared file system. So that's why we we built a transport protocol built on the Miles and it's now merged like a couple like a week ago or like a couple of days ago, so you can try it right now. The fourth is the vendor which is not the agreement which is the whole thing. So you ran across four different chips. Uh it has two vendors and the

**[4:05](https://www.youtube.com/watch?v=_Va5LU56a9o&t=245s)** generations between the vendors also matter. Uh it's B300, H200, MI355 and MI300. And yes. Uh I want to tell generally how this works. So this kind of works because of Laura. Uh in the previous talk from Thinking Machines like I am also a believer of Laura and with Laura it opens many possibilities like us for like this. For example, if you wanted to move the whole base of FBA, it's like 700 GB, right? So it's a lot. But if you want to do move the adapter, it's like 4 GB. In this case, it was 4 GB, but like generally in that range. So for example, on a standard Ethernet wire like 25 GB per second, it's like 4 GB is moving in a second, right? But if you wanted to move the whole 700 GB, it would have taken like 4 minutes, 5 minutes for

**[4:54](https://www.youtube.com/watch?v=_Va5LU56a9o&t=294s)** every engine, for every step. Like think of this is scaling, so this won't work. Uh there is also by the way other kind of protocols that start Delta disk for full dates, which is which is very cool features, but it's still a lot compared to Laura. Uh and let's also think a scenario across data centers as well. For example, assuming we have a 100 MB per second you know network, 4 GB moves in like 40 seconds. And in this experiment, for example, it was 40 seconds against 50 minutes. And like I said, in longer [clears throat] rollouts, this will be even more. So the Laura will even so the wire transfer will matter even less. If you had to move 700 GB the full weight, it would have taken 2 hours per sync, which is a lot. So we wanted to test how this affects the like how every piece affects the

**[5:42](https://www.youtube.com/watch?v=_Va5LU56a9o&t=342s)** training on RL. So generally there's five arms focused on four. The A minus arm is the 8K token baseline. And then we wanted to make it rollout bound. So we did a long math data set with 12K responses instead of eight and we compared across A, B, C, D. So A is by the way A, B, C and D is being fed by a B300 no trainer. So every arm here is a trainer is every trainer is like B300. The air the A arm it's roll out node is MI 355. The B is B300 so all NVIDIA but still connected through HTTP not IV. C is connected through Infiniband compared to B and D is adding one more MI 355 to test scaling compared to A.

**[6:33](https://www.youtube.com/watch?v=_Va5LU56a9o&t=393s)** This is also GLM 5.3 post training run. So I want to talk about the wire. So Infiniband syncs 6.5 times faster but this may sound a lot but it saved under like 2% of the step [laughter] which is the whole thing we are saying. Also in theory the links differ about like 250x but this thing only matter this thing only matter differed 6.5x. This is because not everything is about moving stuff. Engines have to unpack, pack, load and that kind of engine work made the theoretical 250x 6.5 and in Laura moving the policy costs like a minute. So generally take the next batch I mean costs most of the hour. That's why this works because of the Laura. To test the scaling we this is all train

**[7:23](https://www.youtube.com/watch?v=_Va5LU56a9o&t=443s)** the trainer node is also B300 in this runs as well. The roll out node the first is MI 355 and the second run is B300. They generally matched in terms of throughput. There's always a difference but they both made the trainer wait approximately 10 minutes. So we want to test scaling. We added one more MI 355 node next to the already existent MI 355 and now the trainer only waited 2 minutes like 1 2 minutes. So this way we can add roll out nodes until the trainer becomes the bottleneck or close to it. And like I said most frontier RL is still roll out one so we can we can keep adding. So we wanted to experiment across different kind of stuff. So we want to run a full a flagship run. So this is six nodes, 48 GPUs, four chips, two vendors and two

**[8:15](https://www.youtube.com/watch?v=_Va5LU56a9o&t=495s)** different kind of chip generations in each vendor as well. So this is a real run, 10 hours GLM 5.3 post training with the PRs we opened the merge and everything landed and it worked accordingly. So to explain there is a there is a two B300 node that's trainer with they're connected to Infiniband. So the trainer needs to be trainers happy on one tight island because the gradient needs to move fast and the connections between the trainer is important and needs to move fast. But in the rollout and the thing we are trying to say we don't need that and the rollout nodes are connected to HTTP as you can say as you can see. So the red dots means adapter here. So the adapter are being sent through the trainers to rollout servers

**[9:02](https://www.youtube.com/watch?v=_Va5LU56a9o&t=542s)** and they update their weights accordingly and they generate the tokens and send back to the trainer. Yes. Okay. We also encountered there routing kind of inefficiency. So in the normal stuff if we are doing a homogeneous for example our rollout nodes are like five B300 nodes, right? It's nearly same KV cache capacity which is normal. So we can load balance with request accordingly. But our KV cache method too much. For example look we have MI355 which is a huge KV cache but we also have H200 that we are feeding our trainer with. So the normal stuff to load balance according to like splitting into four didn't work very well. So we wanted to route across KV cache capacity. We can do this more

**[9:51](https://www.youtube.com/watch?v=_Va5LU56a9o&t=591s)** efficiently with marginal throughput routing which is a which will be more detailed in our blog post we will release tonight. [clears throat] But this way it was 25% faster batches with 10% more steady throughput compared to just normally balancing between four. Oh this is also open as a PR, but not merged right now. Uh so where we sale next that we where we are right now that we can train across different chips, different vendors with heterogeneous infrastructure and if you have a different chip that's other than NVIDIA and AMD, we just need to under a contract that can fed a trainer accordingly. So we want to do next is route by speed, marginal throughput rating like I said in the previous slide. We want to do thousands of engines. So we we ran our test with

**[10:41](https://www.youtube.com/watch?v=_Va5LU56a9o&t=641s)** smaller model it was QN 24 engines. It synced in 8 seconds and every additional engine cost it like 0.15 seconds, which is good efficiency. But when we do this across thousands of engines, we need to do it more efficiently. We can just send the adapter to thousands of engines, right? So in our PR as well, we have a path mode which allows you to upload to a shared storage or S3 style bucket so the engines, thousands of engines can can get the adapter through there instead instead of sending thousands to engine. And thirdly, every chip at full speed. We deliberately didn't you know tune the inference our inference service. So this wasn't like a demonstration. But for example, we could have done data parallel retention, we could have done [clears throat] decoding, we could have done

**[11:27](https://www.youtube.com/watch?v=_Va5LU56a9o&t=687s)** tired or that kind of stuff depending on your workload. So depending on your workload, you should tune your inference service accordingly. And four is we want to run this across like six different data centers, data centers, more engines, more heterogeneous hardware and yeah. So the the thing that's important is we need to make the software maturity well enough so that we we run our runs efficiently as well. So hardware diversity is coming and as you guys all seen solving the summit, it's very it's going very well. But we need to make the software very good accordingly as well. Yeah. Thank you for listening. I want to thank Yuming, Alex, Zihan and Banghua from Radix Art for conversations, working on the PR and you know designer waves. And thank you

**[12:17](https://www.youtube.com/watch?v=_Va5LU56a9o&t=737s)** for listening. [applause]
