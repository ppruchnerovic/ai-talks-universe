---
id: cDAmgfEpj7s
title: "OpenRSI × SGLang-Omni: Scaling RSI for AI Infra | Chenyang Zhao, Zhuofeng Li | SGLang Summit 2026"
slug: openrsi-sglang-omni-scaling-rsi-for-ai-infra-chenyang-zhao
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Chenyang Zhao"]
channel: "LMSYS Org Official"
duration_min: 11
published_at: 2026-12-09T18:33:08Z
video_id: cDAmgfEpj7s
url: https://www.youtube.com/watch?v=cDAmgfEpj7s
youtube_url: https://www.youtube.com/watch?v=cDAmgfEpj7s
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# OpenRSI × SGLang-Omni: Scaling RSI for AI Infra | Chenyang Zhao, Zhuofeng Li | SGLang Summit 2026

**Chenyang Zhao**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=cDAmgfEpj7s) · [Conference site](https://www.lmsys.org/)

## Description

Chenyang Zhao and Zhuofeng Li describe how OpenRSI was used to improve model serving in SGLang-Omni. People specify a baseline and a test, an agent proposes changes, and a separate verifier checks whether each change earns its gain.

The speakers follow a proposal through review, reproduction, and an upstream pull request. They share results from fourteen merged changes across eight models, including streaming and non-streaming speech generation.

Chapters
00:00 OpenRSI and SGLang-Omni
03:20 Applying recursive self-improvement to inference
04:12 The agent loop and the hidden verifier
06:56 From a proposed change to merged code
08:48 Results across eight models

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,394 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=7s)** Yeah, and before this talk, today in the morning I feel in my reaching moment there's someone discussing a work body and open cloud. If you haven't if you if you haven't heard about this yeah, that's okay. They're discussing about like how how many tokens open cloud nowadays still consume. So that's why we today we want to discuss about or open or whatever you call it. Yeah, and so on our end, whether or not you believe in leads to a fundamental different mindset. If you do not believe in then we have to answer some hard questions. How much tokens need to be sold? How much more compute and how much B2B or B2C business it will take to

**[0:57](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=57s)** sustain such standard rate slice of today's AI industry like Nvidia like what sometimes five trillions of stock market, right? How can Nvidia matters that much? Okay, so these questions are all deserve serious consideration and whether or not you believe in is ultimately just a matter of perspective. It's not right or wrong. But on the other hand, if you believe in that you believe intelligence itself is evolving rapidly and in this kind of evolution it's iteratively on its own and then this evolution would one day break through some of humans' final limits in natural science, technology, engineering, or even longevity. Those

**[1:45](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=105s)** kinds of breakthroughs along just will justify how enormous current AI industry it is. So with this in mind, we have a few of researchers we believe in RSI and we hope that this kind of evolution would human limits. So we are today we feel honored to share the latest collaboration between two team of us, Open AI SI and and just a tiny just a leech bit of RSI as how we using RSI to evolving our AI infrastructure. So in the left parts Zhu Feng Li from GDM he will introduce the left parts to us and thanks everyone and this is my introduction. Yeah. [applause] >> Yeah, many thanks

**[2:37](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=157s)** Yeah. Today I like to share a very interesting How can we scale RSI for AI infrastructure? Yeah. Okay, thank you. Yeah. This is a fantastic collaboration between Open AI team and the Yeah. This is a very good collaboration. To begin with I just want to recap some basic knowledge about recursive self-improvement and then I will show how can we scale RSI on real world AI infrastructure. I think this is very very important for nowadays industrial. And third I will show our very promising and significant gains around models. Yeah, let's get started. Yeah, recursive self-improvement that AI that improves AI.

**[3:26](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=206s)** To more specific a frontier model will improve its own training and infra stack as well as its own infrastructure. So based on this for us we want to scale RSI on real world AI infrastructure. So we we begin with the This is a very good Omini model inference serving engine. Yeah, using our methods currently we have at least 14 merged PRs and we use this method on eight Omini models and for for the results we can see at least a certain to 344 percent super improvement. This is a very significant gain since you know, every improvement is based on the newest commit for the extra Naomi. Yeah. So let let me introduce the specific

**[4:16](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=256s)** methodology. Yeah. The first part is the RSI. It means that how can we drive coding agent to continue improve the this extra Naomi engine. It includes two very key part. The first part is the work environment and the verify environment. Please see the left figure. People will just I mean improve the a predefined environment including the maybe research question, the baseline and the evaluation. And in the inner loop, as you can see, our coding agents like maybe Claude code or Codex will work on this persistence workspace. Maybe it will just propose some hypothesis and running experience. And then maybe it can have some science discovery

**[5:04](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=304s)** and then it will submit its its discovery to our verifier through a submit tools. Afterward, our verifier environment will I mean evaluates its artifact and discovery and then it will return a feedback to our work agent. So this is a very very basic RSI loops. Yeah. And the second part is that as you can see, we can also have a outer loop since we need to drive our coding agent to to run maybe at least baseline to to continuous performance optimization. So based on this, we can use our RSI harness to do I mean baseline model performance optimization.

**[5:53](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=353s)** It's typically unlike nowadays, I mean human agent collaboration workflow which just our our engineer just maybe write the prompts and the the direction and just let the agent to run the experience. And then it will iterate again, again, again. Such workflow is very, very time consuming and and not so good for our community. Yeah. Yeah. And this harness is so cool, right? But another major challenge is that how can we, I mean, build the RSI task very scalably? Since as you can see, we have we should have predefined work environment and bioframe environment. If we just ask our human engineer to

**[6:41](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=401s)** write it, it's very time consuming and challenging since it will I mean handle many, many Docker file and handle many, many cluster. It's it's very hard to for us to scale our RSI harness across many models and many tasks and every scenarios. So based on this, we propose RSI agency. In fact, it's just RSI data pipeline. We just want the motivation for this event, we just want to reduce I mean community effort for RSI to the minimum. Yeah. To be more specific, start with the human will interact with our proposal agent to

**[7:27](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=447s)** to clarify some basic knowledge including research question and the baseline and the evaluation. And then it will generate a proposal. It's just just a natural language. Yeah. Afterwards, all the things will hand off to our agent. First, it will build the RSI RSI task. In fact, it's just compatible with our hardware task. It's as I mentioned before, it includes the work environment and the bioframe environment. And afterwards, this RSI task will send to our RSI harness. And this harness will runs We to run the this RSE task. Afterwards, we have the trajectory, right? We will have the actor agent to review this trajectory

**[8:15](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=495s)** and reproduce I mean the the games generated from the agents. And to to check if it does work for the newest commit for the Afterwards, our editor agent will pull request to the H Naomi and it will then ask the maintainer to review. Yeah, this is a very basic workflow for for it. As you can see, it's a very very automatically yeah, and very useful. Yeah, here's our results. It's very very significant results since overall improvement just based on the I mean the newest commit for the For example, for the means rate TTS,

**[9:06](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=546s)** on H H 100 non-streaming, it has the 300 and 26% improvement. And for for the most TTS on H 200, it has the around the 150% improvement. And and as you can see for this result, it I mean such pipeline generate generate very well across eight models and all of them can achieve a very good result. One more thing I want to mention is that we will just run the the R S just the 24 hours. If you have enough tokens and I mean enough GPUs, you can run maybe and this runs. So so this this improvement will increase

**[9:57](https://www.youtube.com/watch?v=cDAmgfEpj7s&t=597s)** very very incredibly yeah. Yeah and last thing that I want to mention is that this is a collaboration between Open RSi and S-Snail Omini. Uh and I I want to introduce our project. The first is the Open RSi Index. Uh Um it's a benchmark for the RSi. Uh uh the goal of it is that we want to collect the RSi task across many domains. Yeah. And the second is the S-Snail Omini. Uh I think this is a very good Omini serving agent. And the third is that if you want to know more details, please read our blog. Yeah. Thank you.
