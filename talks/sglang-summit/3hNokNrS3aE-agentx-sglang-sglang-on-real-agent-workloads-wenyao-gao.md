---
id: 3hNokNrS3aE
title: "AgentX × SGLang: SGLang on Real Agent Workloads | Wenyao Gao | SGLang Summit 2026"
slug: agentx-sglang-sglang-on-real-agent-workloads-wenyao-gao
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Wenyao Gao"]
channel: "LMSYS Org Official"
duration_min: 18
published_at: 2026-12-08T00:00:04Z
video_id: 3hNokNrS3aE
url: https://www.youtube.com/watch?v=3hNokNrS3aE
youtube_url: https://www.youtube.com/watch?v=3hNokNrS3aE
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: true
---

# AgentX × SGLang: SGLang on Real Agent Workloads | Wenyao Gao | SGLang Summit 2026

**Wenyao Gao**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=3hNokNrS3aE) · [Conference site](https://www.lmsys.org/)

## Description

Wenyao Gao shows how SemiAnalysis replays real coding-agent sessions with AgentX to compare inference systems. He explains why sending the full conversation on every turn changes the importance of prefix reuse, then compares SGLang runs across accelerators, software revisions and model launches.

Chapters
00:00 Benchmarking SGLang on coding agents
02:28 Replaying real agent sessions
03:52 Why every turn resends the prefix
05:24 Running one harness across accelerators
06:36 DeepSeek across seven accelerators
08:12 Following a B300 result through six weeks of changes
10:18 Day-zero Kimi K3.1 Pro results
14:20 What HiCache changes on Blackwell
15:14 Running AgentX against your own server

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,211 words · source: supa (en, exact timings)*

**[0:10](https://www.youtube.com/watch?v=3hNokNrS3aE&t=10s)** Well, thank you there. Thanks for the intro. Hi everybody. My name is and I work at and mainly working on Inference X where we do all kinds of inference benchmarking from low-level acceleration to end-to-end runtime inference And over the past few months, we've seen that fix the sequence input output like towards more agentic workload. And now we just want to show you guys how we learn that agent can solve this problem and over the past few months, what we've been able to track the open source

**[0:58](https://www.youtube.com/watch?v=3hNokNrS3aE&t=58s)** inference engine like over time. A brief intro of that we are an independent open source inference platform where we track inference engine performance, and we're backed it by various hardware vendors. Like also, a collaboration with some of frontier models and a lot of open source project across the entire inference layer, which includes. And we've been working very closely with ever since we've released the Inference X benchmark.

**[1:46](https://www.youtube.com/watch?v=3hNokNrS3aE&t=106s)** Since the start of August till now, we have over 900 SLN results and we also have not only from standalone SLN results, also have the combination deployment uh with Dynamo, Ray, plus SL. Uh SL is on all the L1 our uh accelerator which is across uh Google TPU, Nvidia, AMD, and it's all the majority of our AgentX model um which is including some of the most capable and frontier open source model like K K 3, Deep Sleep B 4.1 Flash, etc etc. All right, so um I want to give a brief introduction of what AgentX is. Um for

**[2:37](https://www.youtube.com/watch?v=3hNokNrS3aE&t=157s)** those of you who don't are familiar with it, um it's essentially a benchmark and data set that we collected from internally in our semi-analysis workflow uh to mimic the real world agentic workflow for inference engines. And the idea here is that we collected all of our traces internally and replaced it some of the sensitive information like prompts and source code, uh images while preserving some of the important metrics such like input and output length, um the repeated context window, the repeated context, uh when does the sub-agent do the branch out, and how the um how the delay is between the request when there is a tool calling. Um

**[3:24](https://www.youtube.com/watch?v=3hNokNrS3aE&t=204s)** and we replay the entire trace through our agentic harness, um this is the fork that we pulled from Nvidia where we do the replay for our traces and analyze some of the important metrics such like throughput, um user token per second per output, and interactivity, etc etc. So to give a little bit more closer look on our how our data set can build, uh I want to showcase an example here. So if you can see on the left side of our slides, um you will see that um each of the terms there will be new context adding up.

**[4:12](https://www.youtube.com/watch?v=3hNokNrS3aE&t=252s)** And the majority of the context is actually from the history conversation. So this is actually how the engineering workflow looks like where um based on our data set roughly 97% of our request is actually can be reused and cached it and can be reused from the um uh prefix caching prefix caching Our data set is also very diverse on uh token input distribution. Um so the median token input is already 88K and we also have P99 percentile with 675K with some extreme cases that designed

**[5:00](https://www.youtube.com/watch?v=3hNokNrS3aE&t=300s)** for 1 million uh token input. And for our entire data sets we have um 393 uh sessions with over 40% of our sessions are used in uh sub agents to represent some of the complex and uh sub agent heavy branch off workflows. I also wanted briefly introduce of uh how many accelerator that we have on our platform. Uh we're actually a huge believer that AI will be genius so um we have probably the most diverse uh hardware hardware SKUs on our platform that uh includes from NVIDIA

**[5:47](https://www.youtube.com/watch?v=3hNokNrS3aE&t=347s)** from H100 up to and we have all the production chips from AMD sides and also we have collaboration with Google and we have collaboration with uh the benchmarking on the So if you see the yellow column, uh the the the yellow side, is that what we have the results on SGLA. Um and we're also going to have the Trillium 3 in our upcoming roadmap. So, if you're working on SGLA, please check on our website that we probably have already have some of the latest baseline and pre to work for you to reproduce and take it as a reference. Um all right, so this is an example of

**[6:40](https://www.youtube.com/watch?v=3hNokNrS3aE&t=400s)** what it looks like in the Inference X platform. It might be a little bit confusing when you first look at it, but you can see on the x-axis is actually the number of user interactivity, which stands for number of token output token per second per user. And on the y-axis it stands for the throughput of the token per chip. And there is a very interesting side when you look at the graph is that you can easily compare each of the hardware SKU between, let's say if you're comparing with GB 300 with B 300, you'll see how big the serving differences in any given arbitrary

**[7:30](https://www.youtube.com/watch?v=3hNokNrS3aE&t=450s)** interactivity. And it's also very comprehensive. For example, if you're focusing on high interactivity, you might just look at the right side of the curve, right? And if your customer are being served on the enterprise endpoint or open router, you might look at the interactivity range that worked the best for you. And for each of the dots is totally transparent and public on the GitHub. We have the GitHub, recipe PR, And have the log in every GitHub CI. So, here I want to highlight another feature that on our website is

**[8:19](https://www.youtube.com/watch?v=3hNokNrS3aE&t=499s)** uh the continuous benchmarking. Uh you know, now with agentic help climbing, you know, inference performance can be changed in nine days which is a few weeks. Uh the example here is that we showcase on B300 Uh which is six week. Um there is 3.6 times difference from the baseline uh predator curve with uh the latest curve. And the idea here is that we will merge and we will sweep um the predator curve once we realize that there is a major organization on the upstream inference engine repo. So, here you can see that on September 22, October 9, October 16, each of the configs contained one or two

**[9:08](https://www.youtube.com/watch?v=3hNokNrS3aE&t=548s)** major organization like DP attention, mega MoE, and high cache. And each of them can directly show how much throughput and how much token uh generated token increases uh directly on the dashboard for reference. And I think that continuous benchmarking is definitely one of the highlight in our website. And it's becoming more and more important because people if you if you only look at the September's results, it'll be really hard for you to actually realize that the predator curve can be, you know, improved quite a lot and can actually, you know, uh fit into our serving workload. And uh before inference techs, a lot of the um benchmark website only take a snapshot and update it once in a while.

**[9:58](https://www.youtube.com/watch?v=3hNokNrS3aE&t=598s)** Uh we don't think that's the solution for uh nowadays. And uh we've seen we've also seen a lot of the benchmark website uh begin to adopt this kind of continuous benchmarking methodology um across more SKUs and uh models. So the other thing I want to highlight here is that we also do collaboration with the various inference engine here uh to do the day zero support. So the example I showcase here is uh K MK 3.1 Pro which was just released it early this November. And with the help of XLA maintainers and we've been able to do day zero support on five accelerators on NVIDIA and AMD and showcase the initial

**[10:48](https://www.youtube.com/watch?v=3hNokNrS3aE&t=648s)** baseline of how the Pareto curve looks like uh in the first place. And you know that's fancy on the last side that uh it gets involved over time and we think it will be helpful for a user to just get the get a sense of how the day zero support looks like not just like waiting for weeks to see uh the actual results. So uh the last thing about the graph is that um we show a very diverse range on our accelerators. Uh it's probably the most diverse accelerator platform um in the field. So um the new smart openness an example we have accelerator across Google TPU, NVIDIA and AMD. Um

**[11:39](https://www.youtube.com/watch?v=3hNokNrS3aE&t=699s)** as I just mentioned before that we're a huge believer on uh AI and heterogeneous and we believe that you know with TPU and training become more customer will be able to choose their uh chips based on their uh intended workloads and it'll be really helpful to showcase uh the ML community and uh the user how different chips behaves across you know training MTPU and GPUs and NVIDIA and AMD. And we think um this is the only one that you can see in Inference X on on Google uh benchmark results. And we're expecting more uh results by Trion in the upcoming month.

**[12:35](https://www.youtube.com/watch?v=3hNokNrS3aE&t=755s)** So here is another interesting example. Um I said it's mentioned how the Agent X worked and how the brittle curves actually behave. I want to showcase that um not only that the ML community can find room for improvement, uh improve the inference performance, but also um we put a lot of that effort and good collaboration with the ML community to make more tool out of the box. Um so just a brief intro of the AWS EFA. Uh essentially when you're doing pre-fold decode disaggregation, uh the KV cache will transfer through pre-fold to decode worker. Um typically it will transfer through RDMA and on the AWS it's transferred through

**[13:24](https://www.youtube.com/watch?v=3hNokNrS3aE&t=804s)** uh EFA. So EFA is really high performance, but it's a kind of messy to actually use it from the very first place. That user will need to write, you know, custom set of scripts and it usually takes a lot of, you know, annoying bugs uh to get it actually worked. Uh we find this problem when we are doing benchmarking and we're collaborating with a variety of stream revolves like Cloud Fabric, Mooncake, and Estuary to make it out of the box. Um so you can see on the on the right side is actually the PR that we're trying to merge. Uh some of the major PR, of course there are more. Uh on on our on the right side you can see that, you know, now it's in the default Mooncake wall and you can just like install it through uh the official

**[14:13](https://www.youtube.com/watch?v=3hNokNrS3aE&t=853s)** Estuary image with just well on one one code. >> This is the other example where I want to showcase on our platform is that you can easily see some of the features um on different inference engine. And now uh this is an example of how you see uh high cache actually work as the concurrency goes up. Um we we we have a lot of work metrics uh other than this uh high cache. And um because we have massive uh sweep runs, we have massive the data uh and it enable us to build many more features that able to visualize for the users

**[15:00](https://www.youtube.com/watch?v=3hNokNrS3aE&t=900s)** and showcase them how each of the major authentication works in a very intuitive way. And speaking of how to use it, it's fairly uh easy that if you want to use NGINX on your own serving workload and test it out, um all you need to do is that tip install our agent harness. Uh we have uh uh entire data sets that uploaded in a hugging face repo. And you can you can download the entire data sets and run through it. We also provide uh 256K variant for people who are on unable to

**[15:50](https://www.youtube.com/watch?v=3hNokNrS3aE&t=950s)** run uh 1 million context window. And uh please let us know the feedback. Uh this is very important and we we believe that NGINX can not only uh run on our own platform but also can help many more user to you know test their own workload and find their room for improvement. And last but not the least that if you want to contribute on Inference X repo, here is the full process on how to do it. We have majority of our contributors are actually from NVIDIA and the and maintainers across Inference Engines,

**[16:38](https://www.youtube.com/watch?v=3hNokNrS3aE&t=998s)** but we're always looking for new collaboration opportunities with new chip vendors and new Inference Engine providers. And please collaborate with us. It will be really helpful to improve the ML community and educate the ML community. And last but not the least, I want to thanks again for all of the collaborator and partners that show support with us. It wouldn't be it wouldn't be possible that Inference X got adopted by the industry and we're really grateful for all of the support across all layer of the Inference Stack. And yeah, thanks for listening and

**[17:27](https://www.youtube.com/watch?v=3hNokNrS3aE&t=1047s)** thanks everyone. >> Thank you. [applause]
