---
id: 3YLVgd4Gsbw
title: "The State of RL Environments and Data | Parth A. Patel | SGLang Summit 2026"
slug: the-state-of-rl-environments-and-data-parth-a-patel-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Parth A. Patel"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-03T21:14:41Z
video_id: 3YLVgd4Gsbw
url: https://www.youtube.com/watch?v=3YLVgd4Gsbw
youtube_url: https://www.youtube.com/watch?v=3YLVgd4Gsbw
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# The State of RL Environments and Data | Parth A. Patel | SGLang Summit 2026

**Parth A. Patel**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=3YLVgd4Gsbw) · [Conference site](https://www.lmsys.org/)

## Description

HUD co-founder Parth A. Patel examines the market for reinforcement learning environments and training data, from rising quality standards to tasks that reflect real work. He explains how broken tests, reward hacking and misaligned rubrics can undermine training, and how automated checks and expert review help assess task quality.

Examples include Toptal’s ExpertCrowd-SWE benchmark, ML research tasks and the domains covered by GDPx. He closes with his view of how synthetic task recipes are changing what labs buy and increasing demand for raw data.

Chapters
00:00 HUD and the growing AI data market
01:45 From RLHF data to real-world RL tasks
03:20 The higher bar for new data vendors
05:33 Task quality, reward hacking and QA checks
07:00 Three approaches to building a data business
07:56 Toptal and specialized research data teams
10:15 GDPx and tasks with economic value
11:40 Synthetic task recipes and raw data acquisition

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,158 words · source: supa (en, exact timings)*

**[0:13](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=13s)** Hello there. So today I'm going to talk about the state of RL environments and the general data economy. So I'm the co-founder of HUD. We have two products. One is hud.ai, which is the tooling and infrastructure to make post-training data and agentic evaluations. And we have datavendor.ai, which is the marketplace to sell that data. We work with pretty much all of the top frontier labs and over 1,000 data vendors that are either making frontier-grade RL tasks or licensing proprietary company data. So when we started this company, our contrarian thesis was that this was about two years ago, and at that time

**[1:01](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=61s)** there were basically the three big labs that were buying data in bulk and about five to 10 large data vendors. To us it was very clear looking at timelines and scaling laws that there would be, you know, 50 buyers in two years and roughly over 1,000 data vendors. And two years later that is correct. So what we had set out to do We actually started with the tooling and the infrastructure first to enable new data vendors to make high-quality frontier-grade data. And you know, low and behold, today there are over 1,000 data vendors and new ones popping up every single day. About two years ago, a lot of the data that was bought was RLHF and

**[1:50](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=110s)** pre-training and there were a few buyers. You know, with GRPO and advancements in RL, it moved to uh RL environments. At that it was actually just called private Evals where a lab would commission one of these data vendors to build private uh Evals that they would hill climb on and eventually this got standardized into RL environments with um you know frameworks like uh Alex's Harbor framework and different uh industry-wide standards that were adopted. Today uh and over the last two years the Frontier Labs have bought pretty much all kinds of data uh and all kinds of tasks doing GDP relevant work, right? Knowledge work that can accelerate um the effectiveness of these models in real world um

**[2:39](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=159s)** tasks. Up next actually is not just uh more tasks well so coding is like one of the most easily verifiable domains. Uh so it started with coding, finance, uh computer use, these kinds of task modalities, but now uh we can see that there's um tasks in other GDP relevant domains like the sciences, in autonomous research, in um you know uh legal medicine and um you know on the horizon is like new domains like robotics and raw data. Two years ago uh when there were only five to 10 uh data vendors they actually controlled a significant amount of uh

**[3:29](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=209s)** research direction. The labs were actually uh beholden to sort of the data and the data standards that they had, the quality and the domains that they could service. Um so about two years ago when RL environments really started to be a uh category in the data economy labs are actually very open to coaching new vendors. They they would uh talk to you, they would review your samples, they would hand hold you and tell you exactly what they wanted. Now two years later as the uh ecosystem has matured, uh labs are not as open to new data vendors. And there are the standard to enter the industry is much higher. There is no hand holding, you know. If you have weak samples, you're effectively written off. And when

**[4:17](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=257s)** you enter a conversation, you have to have at least, you know, over a million dollars of like off-the-shelf data that's available, you know, passing a fair fairly high bar of QA and QC. And you'd be surprised at how hard it is for folks to make good RL tasks. I mean, the numbers are fascinating. You can We've seen tasks sold for $20,000 per task. Obviously, these are very premium tasks calibrated to frontier models in extremely relevant domains like cybersecurity or autonomous research or ML research, RSI. But even the most basic checks will filter out most RL vendors' tasks.

**[5:08](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=308s)** And so what we do on hud.ai is offer QA QC checks, which actually many labs are also starting to accept as a first-pass filter to separate, you know, the the bronze from the silver. Of course, to separate the silver from the gold, you'll still need a researcher's eye or a domain expert's eye to validate that this is good data. Yeah. So a lot of these data vendors are starting to enter the market and they don't really understand what task quality looks like. You know, it's non-trivial to make this like $10,000 task that the frontier labs are very eager to buy and train on because obviously if you do not have the verifiers and the actual environment setup correctly, when

**[5:55](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=355s)** optimization pressure comes from an RL training run, you are going to learn all kinds of weird behavior, right? There is a high sensitivity to uh having tasks that are not reward hackable. There isn't false positives or false negatives. The rubrics and the prompts are aligned with each other, you know? And so um a lot of what we do is help import data vendors' tasks onto our platform, run them against a whole suite of automated QA QC checks. And you know, there's like almost 18 different dimensions that you can check on like task quality and why uh something is not like worth training on or worth buying, you know? And then uh you know, we'll have agents that review every trace. And the the end product of this is that all of that QA QC data comes onto our

**[6:44](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=404s)** marketplace and labs and researchers and you know, uh Neo Labs, enterprises, they can feel confident that the data that they're buying and that they're going to train their model on and spend hundreds of thousands of dollars on compute is actually relevant to the domains that they want to hill climb on. It's very interesting. So um I think in data there's like three archetypes which are uh which can win. Uh one is that you are an uh an operations like powerhouse, right? You can think of the large data labs. Uh when you spin up a 50,000 person human expert queue, that requires a lot of coordination that in in some degree is a moat of itself. Um then there's sourcing, right? Like there are data vendors that are very good at

**[7:32](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=452s)** indexing rare tokens across the world and you know, entering agreements and building pipelines of high quality data that the labs can then train on. And then finally there's like research heavy teams that are building uh synthetics and pipelines and um able to with a small number of people create uh a large amount of high quality data that pushes the needle forward on relevant domains. Um so we're actually seeing a lot of companies come to us uh who want to become data vendors. And there's a few different archetypes. One of them is that large workforces will become data companies. So, Toptal, which is one of the largest expert networks in the world, we entered a partnership with them to help them spin up their data motion. And so for the longest time, they were

**[8:18](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=498s)** actually allergic to touching data and making data, and they're like the number one ranked expert network or like a consultancy firm. And we worked with them to sort of explain how tasks work, like the task design philosophy, and you know, sort of co-created Expert Crowd Suite, which is a frontier-grade software engineering benchmark. And so you can see like these organizations that have eventually, as AI can do more and more relevant GDP-relevant work in the world, more and more companies will start becoming data companies where they're in the world acquiring some understanding of the

**[9:06](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=546s)** world that is better than what the labs can do themselves and then distilling that into actionable ways to hill climb in the world. On the other hand, there's these smaller shops that are research-heavy. You know, one of our partners, Extrapolate, is an a data lab that focuses on RSI. And actually, the CEO of Extrapolate was the first RSI researcher at XAI. And so he had seen firsthand like what high-quality data is required to push the needle on ML research internally for their workflows. And so you take these very competent and capable people who understand model training and you know, we partnered with them and we our our infra

**[9:54](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=594s)** sort of powers their recipe engine to make RSI tasks to improve the frontier models on machine learning research. And so you can see these small shops that are also able to push a lot of high-quality data. So it's um there's a range of of operations to experts to sourcing. So I really want to talk about like where are we today and you know where is it going tomorrow. So um SemiAnalysis recently dropped GDPX and Dylan's going up right after me. So I'll I'll I'll save uh diving into this too much, but there are real domains that um are on the critical path to models creating a a large dent in the global GDP and accelerating fields across not just

**[10:43](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=643s)** technology, but also finance, legal, and the sciences. And so uh GDPX actually covers chip design, cybersecurity, finance, legal, ML, RSI, uh trading, biology, and material sciences. These are like very different than the state of RL environments two years ago where you had a Slack clone and a and a Salesforce clone and you know you're making sure that the computer usage and can fill out the right form. This is very different. Now it's like can you make a can an agent make a trading recipe that a quant firm would have or like a formula or run a model that's actually uh generating profit, you know? These are the this is the level of sophistication that now the the data industry has entered.

**[11:30](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=690s)** And these tasks go anywhere from $400 to over $10,000 per task depending on which domain you're in. The last thing that I want to talk about is synthetic task recipes. So to me a recipe is just a pipeline of uh automated and uh non-automated uh approaches to make RL tasks where you can take raw data that is representative of real world work and turn that into uh an environment and a task that is hard for the frontier models to do, uh but uh easy enough that they can hill climb on it without reward hacking, without false positives, false negatives. Um, if

**[12:18](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=738s)** for a long time the incentive structures of this industry meant that the data vendors and the very large data houses actually had a head start on making synthetic task recipes, you know, and and part of that obviously included their large expert networks, but it did include um synthetic pipelines, right? Um, now labs also have very good recipes in specific domains internally, and especially the Frontier Labs have um cracked this in in multiple domains, whereas like the tier two, tier three, tier four labs uh have not. And so what does that mean? Well, it means that um task buying to some degree is um stabilizing, right? Because if the labs are able to build really good tasks that are additive and push the needle forward on the domains that they care about,

**[13:07](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=787s)** it's much more important to them to do raw data acquisition. So I'm sure that you guys have seen on Twitter and online about data brokering and, you know, all all of these companies, corpuses being licensed and acquired. Um, this is a very real um you know, domain in the data economy where the labs are focused on acquiring real-world data distributions uh and and fueling their synthetic pipelines. But the very interesting thing is that the largest data vendors and data labs are also now acquiring this. So the largest data labs also become data buyers. Um, and as like some some data vendors actually have best-in-class recipes for their specific domain. Uh, you know, for example, with

**[13:55](https://www.youtube.com/watch?v=3YLVgd4Gsbw&t=835s)** Verilog tasks, they're able to take uh real-world Verilog data and turn it into Frontier grade tasks. Labs have not cracked that, and so they do have some margin or some alpha there, but in general, in the limit, um more and more of these task categories will turn into recipes that either the data labs have or the Frontier Labs have, and raw data acquisition becomes a a primary focus of how models will improve. Cool. Um yeah, if you're interested in anything with data, buying, selling, QA, uh feel free to come talk to us. Uh hud.ai and data vendor.ai. >> Thank you. >> Great job. [music]
