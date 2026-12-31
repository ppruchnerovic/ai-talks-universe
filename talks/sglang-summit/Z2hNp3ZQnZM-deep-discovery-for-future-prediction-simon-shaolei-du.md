---
id: Z2hNp3ZQnZM
title: "Deep Discovery for Future Prediction | Simon Shaolei Du | SGLang Summit 2026"
slug: deep-discovery-for-future-prediction-simon-shaolei-du
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Simon Shaolei Du"]
channel: "LMSYS Org Official"
duration_min: 12
published_at: 2026-12-09T18:34:44Z
video_id: Z2hNp3ZQnZM
url: https://www.youtube.com/watch?v=Z2hNp3ZQnZM
youtube_url: https://www.youtube.com/watch?v=Z2hNp3ZQnZM
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Deep Discovery for Future Prediction | Simon Shaolei Du | SGLang Summit 2026

**Simon Shaolei Du**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=Z2hNp3ZQnZM) · [Conference site](https://www.lmsys.org/)

## Description

Simon Shaolei Du of Apodex and the University of Washington describes how teams of research agents make and evaluate forecasts. He explains how FutureX collects predictions before an event resolves and how a Brier score measures the probability assigned to the outcome.

A World Cup match between Germany and Curaçao illustrates why agreement among agents can be misleading. Du follows several lines of evidence and shows how asking agents to challenge a proposed answer can change the final forecast.

Chapters
00:00 Deep research at Apodex
02:08 Post-training the research model
02:52 Organizing a team of reasoning agents
04:34 Running independent teams
05:26 Testing live predictions with FutureX
06:40 Scoring probabilistic forecasts
07:32 Germany vs. Curaçao case study
10:32 How FutureFlow challenges an initial answer

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,564 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=8s)** All right. Thanks for the introduction. I'm Simon. I'm associate professor from University of Washington Computer Science. And now I'm the scientist at Apple Dex. We are building for deep So today I'm going to talk about our first step using the discovery for future prediction. So let me first introduce our company. So we are Apple Dex founded by Tian Qiao Chen. So Tian Qiao is a famous entrepreneur. He founded Shanda Group and co-founded Tian Qiao and Chris Chen's Institute. And he's a major supporter of green science and AI for science. And now we have research teams in the United States

**[0:59](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=59s)** and Singapore. So if you're interested, please talk to us afterwards. So our company's core vision is to help humanity make discovery could not make alone. And basically we want to do something that human alone cannot do and we company the human to make further progress on deep discovery problems. All right. So today I'm going to talk about our released model Apple Dex 1.0 and Apple Dex 1.1. And we are building our next generation model Apple Dex 2.0 which I'll briefly talk about in the end of this talk. So Apple Dex 1.0 is what we released in June. It is a SOTA model at deep research problem because we

**[1:47](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=107s)** believe deep research is the first general capability needed for deep discovery and those like really hard discovery problems. So our system together with our model together with our agentic system achieved SOTA performance at the time we released around June. So this is like the our backbone model. So here our model is post trained on Queen 3.5 series. We have two models. One is larger one 397B and we also have a smaller model 35B and there are even the small model they're pretty good at deep research related problems and it's open source as well so if you can try it out.

**[2:35](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=155s)** So here we post train on Queen 3.5 series and we basically keep original capability of 3.5 but we add significantly to deep research related problems raise the capabilities like search and synthesizing problems and verification those related problems. Okay, so here let me introduce our like agent team orchestration. So here at we believe that deep research or deep discovery really requires a whole system to make it crackling. So here we design a whole system or a team agent team to do this deep research and deep discovery problems. So for every query we have a main agent and based on

**[3:26](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=206s)** the query the main agent will assign different task to sub agents. For example here it creates sub agent like researchers, data analysts, developers and they can do different task. And then they will report back to the main agent and the main agent will further assign another team for verification. So here we really emphasize on verification because we believe you know every source of information need to be verified and that's really important for deep research and deep discovery especially for hard problems. Okay? For example, we'll have a like conflict reviewer, fact checkers, those kind of agent sub agents to check the resources or the sources information founded or

**[4:16](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=256s)** some even some research from the first team's sub agents. And finally, after verification, the main agent will generate a report which can also call a sub agent to generate this report. That's basically our whole agent team orchestration. Okay. And we further on top of our agent team, we have another layer of system we call teams of teams to further divide the task and to have more I would say more teams doing the same task to have a more complete view of the same problem. So for example, here we have three different teams and they will do the same task and later they will gather all the relevant information

**[5:05](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=305s)** together to build a graph. And lastly, there's a global verifier to look at this evidence graph to generate final answer for this deep research problem. Okay? And this is very effective. On some benchmark, it can significantly boost the performance. All right. So what I really want to talk about today is on future prediction. So we believe, you know, you know, our vision is to solve those problem that are, you know, unseen before. And future prediction is one such task. Okay? So here we consider a benchmark of future X. It was pretty popular during the summer of this year. So basically it gathered some problems from PolyMarket, from Cauchy,

**[5:53](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=353s)** like sports, like politics, those kind of problems. So there's no contamination at all because, you know, predicting something happened in the future. Okay? So during so for here you know like one example questions like will Apple DC 2016 keynote mention MCP or during summer is like workout is trying to predict how many total goals in certain games. So those are the example problems questions for future prediction tasks. So during summer we run one on this benchmark and during June out of five weeks we won we were number one on four weeks. So that's our first achievement and

**[6:41](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=401s)** secondly there's a more recent benchmark the profit arena. I would say it's a more practically or financially more relevant benchmark because it's not asking about whether you're predicting an event correct or not. It is why you need to output probability of a certain event. So the probability is more useful especially if you are doing say trading for future prediction task because you want to adjust your portfolio based on the probability you predict. Okay and the measurement for this probability is called where score basically it measures like the quadratic loss of the true event and what you predict. Okay and here again we rank one on this new more financially relevant

**[7:30](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=450s)** benchmark as well. Okay so lastly I'll just briefly mention give you an example of how our system can do this prediction task correctly. Okay for example this questions asking Germany versus Curacao total goals in this match 0 1 2 3 4 and 5 plus okay this result in June 15th. So so we assign eight different agent teams to do the same task okay. So it will do a lot of search and the majority of them will find this information that many platform will predict the score between Germany and Curacao is 3-0. So five out of eight trajectory or agent teams they will find

**[8:19](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=499s)** this kind of information and their prediction is that the total goal is three. However, there are also other agent team they'll find some other source. For example, they'll find this market over and under ladder. So 1.5 98% 1.5 94%. So this means like more than one goal is 89 98% more than two goal is 94%. So this is another source of information founded from online public resources. Okay? So it can also find other source. For example, the models and form like total goals is approximately 4.43 based on the past match between our past match from Germany and Curacao.

**[9:07](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=547s)** So based on the second form information actually is more refined information to predict the final number of goals for this game instead of just predicting the result of this match. So you can you know based on the second information here this market over and under this ladder. So you can calculate basically if you want to predict from this option 0 1 2 3 4 5 plus then actually 5 plus has the largest probability among all these options. Okay? Even though the majority of this traces or this trajectory found that the the prediction of this match is 3-0. So here this shows our verification system and our multi-agent system is very important because we gather a

**[9:56](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=596s)** diverse source of information. Some may be wrong or some can be can be reliable but it's not directly related to this target future prediction task we want to predict. The most relevant one is actually the ladder information for each number of goals. Okay? So, finally, even though the majority of this of this agent teams predict 3-0, our final agent will actually overturn the majority and choose this 5+ of our final prediction. And indeed, this score match is three is 7-1 where when Germany won. Okay. And here, lastly, let me also mention another system we built is called future prediction harness. So, on top of

**[10:43](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=643s)** all the harness we have built, we also add a self reflection-based verification to further looking for the counter evidence for the existing evidence to further have a more diverse source of information to make it correctly. So, all this together make our future prediction system and the model rank one on the benchmark we have. Okay. So, lastly, here is our our company information. You can welcome to check it out. And now we are building our next model. So, we believe AI training AI or recursive AI research self-improvement is very important and that's our company's next mission. We are using AI training AI to build our next generation goal, Apple

**[11:30](https://www.youtube.com/watch?v=Z2hNp3ZQnZM&t=690s)** Deck 2.0, and we will release soon. And this model actually trained from scratch. And we believe this will be a big surprise to the US open source community. Thank you.
