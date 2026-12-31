---
id: oOt14Ka0Yuw
title: "Agents Need Safe Spaces Too | Chang She | SGLang Summit 2026"
slug: agents-need-safe-spaces-too-chang-she-sglang-summit-2026
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Chang She"]
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-08T00:21:32Z
video_id: oOt14Ka0Yuw
url: https://www.youtube.com/watch?v=oOt14Ka0Yuw
youtube_url: https://www.youtube.com/watch?v=oOt14Ka0Yuw
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: true
---

# Agents Need Safe Spaces Too | Chang She | SGLang Summit 2026

**Chang She**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=oOt14Ka0Yuw) · [Conference site](https://www.lmsys.org/)

## Description

Chang She asks what happens when dozens of research agents can change the same training dataset. Using a robot laundry-folding experiment, he shows how LanceDB gives each agent an isolated data branch and keeps an exact record of the data behind each run.

Chapters
00:00 What research agents can change
00:52 A sandbox for code experiments
02:38 Training a robot to fold a T-shirt
03:48 Thirty-eight agents change the training data
05:58 When agents share a dataset
09:20 Isolation, snapshots and reproducible runs
10:50 How LanceDB branches work

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*1,983 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=7s)** All right. Hi everyone. My name is CEO and co-founder of I've been tools for data scientists and machine learning folks for a long time. I was one of the co-authors of the Pandas library. And now at I'm making data tools for agents. In particular, research agents that are building the next generation of So, the next 15 minutes or so, I want to talk to you a little bit about your research agents, in particular, what they do when you're not looking. And why that why So, what the data layer has to do with it. Yeah. Looks like maybe IT needs safe spaces, too. Okay. So, how many of you remember the post from

**[0:56](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=56s)** Karpathy on Auto Research? This was like was like five, six months ago or something like that. This year feels like I'm living in dog years. So, even though this was six months ago, it it feels like this came out like five, 10 years ago, right? Things move really quickly. Now, if you remember the Auto Research, right? So, you've got he's got research agents in a sandbox. The agents will make some edit to the training process. That's a that's a good commit. And then it trains for 5 minutes, right? And then based on the validation scores, it decides to keep or revert that commit. And so, if you know, everything's like 5 minutes, overnight you can run like 100 experiments. And then everyone every one

**[1:45](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=105s)** of those is a new commit that you can revert. So, by the time you wake up in the morning, you get a log, you have a bunch of results. Some might be bad, some might be good. And it's super safe because everything uh is a git commit, so it's isolated and it's reversible. Now, um what allowed it to be super safe is actually there's a detail here that's worth looking at, which is the training data was read-only, right? The agents were not allowed to actually change the data. Uh so that's what made it really safe. Now, in reality uh if you How many of you actually train models in your work? Okay. Uh if you're training models,

**[2:33](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=153s)** you're not holding the data constant, right? Like your agents have to to change the data. So then what happens? So here's a little experiment that we ran, right? Um and uh so, it's basically we're try trying to train a uh model to for a robot to fold a t-shirt face. So, we had a data set with about 160,000 episodes total uh of like robots, you know, with uh robots holding t-shirts face down, face up, folding shorts, like tasks that have nothing to do with laundry, right? Out of that, there's like a demonstration set of about 140 clips, 30 of which we ended up holding out for uh for evaluation. Right? So for every agent, we held most of these things the same. So we used

**[3:21](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=201s)** small VLA, took 20,000 steps. Uh the same 30 held out as a test set. So the agents was only uh allowed to change the data that was selected. So like the the episodes, uh how it was weighted, which seconds, what clips, which cameras, blah blah blah. Right? So the question we asked was which other episodes help then and how much? Um so we ran this on a It's a small-scale experiment. So ran it on an eight GPU box, so we could run eight experiments at the same time. And that that basically allowed 38 different agent processes to run in parallel. So over about 48 hours that gave us 153 training runs. So the data that we

**[4:09](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=249s)** looked at essentially were about 286 million video frames and the agents were had 40 different concurrent writers writing to that data set. Now just to give you a preview of the results, right? Not changing the training process at all, just by changing changing the data we got pretty good improvements. So the best hand picked human hand picked set was just the 110 demonstration set of videos, right? And you can see the different seeds and like the mean error. And then the at the end of that process the the best agent recipe beat that by three 3.3% error. And so you can see the the winning recipe. Right? It was like take

**[4:57](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=297s)** the 110 target demonstrations, weighted 3x and then select 234 episodes based on the criteria you see there and then add a few add a few more things there. So what's interesting is that maybe like a a naive reaction is if you're training a model more data always means better quality data model. Actually it's counterintuitive result is that if you added the entire data set where you just added like tons and tons of of data to the 110 demonstration set you actually end up getting a worse result. So I think it's kind of hard to see in the captions but but like if you compare the agent result to just feeding it like 8,000 or 10,000 clips

**[5:46](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=346s)** randomly it it actually did worse. Right? So data curation really works and agents are really effective way to pick out the right data policies to improve your models. Now what is kind of the problem here? The problem here is that each agent has isolated code and can run in a sandbox environment for the compute. But in most instances, they're all sharing the same data set, right? They're sharing the same tables. So if you're not if you if you don't stop your agents from making changes to the data, the problem is that one of those agents can essentially create bad samples or bad policies then that can

**[6:34](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=394s)** then affect all other agents. So yeah, so actually we ran this experiment actually twice. First time because the first time we actually used used a shared table, we didn't have the the the data sandboxes turned on. And so the first 20 hours actually was just total waste cuz one of the agents end up ranking by training loss and then it basically had high correlation with the eval loss. So we were basically hill climbing, but we weren't actually getting a better result in the end. So, you know, this was fine small scale experiment. This was just like a test that was really easy to figure out and fix. But what happens in

**[7:22](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=442s)** production? So this is actually an example, anonymized example that a friend told me about at a at a much larger lab in production where these days most of their production like research code is written by agents, right? The researchers are spending like I don't know, like $100,000 a month or something like that on tokens on on their research agents. But their their agents make mistakes. And so one of their agents wrote a bad bad policy data, right? This so that join mistake is actually not the not the thing they told me. I can't tell you exactly the exact problem, but this is kind of the same flavor, right? So, agents can make a mistake like this. It

**[8:10](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=490s)** doesn't fail. It passes. You have roughly the same number of rows, and you The table just looks fine. Same The same schema uh row row count looks pretty plausible. So, you keep going. And then you do this curation work for like weeks. And then you start your pre-training run. And then all your stats go haywire. And you're like, what is happening to my training run? And now you're wasting a lot of GPU capacity just on hold trying to investigate this problem and then and then fixing it. Um when when you have when you're working by yourself, you're the only researcher in the company. This is like loss of days of velocity and uh loss of GPU cost. Uh but I think what's worse is that if you're working in a team and you have

**[8:56](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=536s)** these agents running amok uh changing shared data, you then you you essentially lose trust in shared data sets. Then you either have to go through expensive copies per researcher. But then all of the But a lot of the work has to then be merged at the end. Um and that becomes a big problem and big bottleneck for researching velocity. So, what does what does Lance uh what does Lance give you the ability to do is just like in uh for code sandboxes for your agents, we can give you uh data sandboxes in uh as a combination of branches in your table, tags, and versions. So, just like how code boxes isolate everything, uh you can do snapshot. It's cheap to create and throw

**[9:45](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=585s)** away. Um same thing with data sandboxes. Now, for a lot of the data tools that you see up up there, like you can achieve isolation, you can achieve um pinning a version. The key is actually making all of that really cheap because you don't want to copy data. So, if you're Especially if you're working in a production setting, uh especially if you have multimodal data, your training data sets are like in the tens of terabytes like tens of up to tens of petabytes. And you multiply that by the number of researcher and then by the number of agent experiments. You really do not want to copy data. So um what basically what Lance gives you the ability to do is instead of right? So like if you're copying data per agent, that's really wasteful. You get isolation,

**[10:33](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=633s)** but it's really slow. Um if you have one shared table, right? It's really cheap, but then it's very dangerous. So Lance gives you the ability to uh branch different tables per agent uh very cheaply. There's no copies. And then you can version on every read as well. So the way it works for Lance, if you store your data in Lance format, this is open source, right? You can essentially what what you can do is create uh these trees uh uh for your branches, right? So you have references that are branches. This is agent K forward. The version tags are created under this this metadata only. And if your agent is writing data to a branch, that's the only thing that gets written. All of the original data stays uh in in the original uh table.

**[11:24](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=684s)** Okay, so um and uh if you're thinking about how to use it, it's basically if you have a data set in Lance, it's the same thing as a normal workflow, but you would just add like branches. create and then you can use the branch name. And then you can create tags. And then you can delete old branches and so on and so forth. So everything becomes isolated, no copies, super safe, and fast for your agents. All right? And then um what Lance TV gives you the ability to do is to to do all of the data work for your agents in one system. So all of the data is in Lance TV tables. You can do curation. You can have your agents uh add additional feature columns, backfill it, and then you can directly train from that table. So then your agent also reduces the complexity it needs to navigate uh

**[12:13](https://www.youtube.com/watch?v=oOt14Ka0Yuw&t=733s)** through that workflow from curation all the way to tuning. Okay. Cool. So I think I'm out of time. So I don't know if sounds like we won't have time for questions, but anyways, I want to thank you for coming to my talk and you can send me an send me an email if you're interested in finding out more or if you're interested in building agentic data infrastructure for multimodal AI.
