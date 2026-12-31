---
id: 4ycyqQcrfCI
title: "Fast Tokens, Slow Agents: Building Open Models for Real Agent Workloads | Lucas Atkins"
slug: fast-tokens-slow-agents-building-open-models-for-real-agent
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Fast Tokens", "Lucas Atkins"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-09T18:29:44Z
video_id: 4ycyqQcrfCI
url: https://www.youtube.com/watch?v=4ycyqQcrfCI
youtube_url: https://www.youtube.com/watch?v=4ycyqQcrfCI
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability"]
transcript: true
---

# Fast Tokens, Slow Agents: Building Open Models for Real Agent Workloads | Lucas Atkins

**Fast Tokens, Lucas Atkins**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=4ycyqQcrfCI) · [Conference site](https://www.lmsys.org/)

## Description

Faster decoding helps an agent hand a command to its next tool sooner. What happens while the tool runs? Lucas Atkins of Arcee AI follows a coding task through repository inspection, patch generation, process startup, and the return of the result. The time spent outside the model sets a limit on how much faster the whole task can get.

Atkins explains which parts of a sandbox can be reused safely and why deployment benchmarks need to include the harness, tool interfaces, and execution environment alongside the model.

Chapters
00:00 Token speed in an agent workload
02:22 Human reading versus machine execution
04:46 Waiting for a complete tool call
05:28 What limits end-to-end speedups?
07:20 Tracing a coding task
08:34 Dispatch, execution, and return
10:20 Reusing sandbox setup
11:44 Benchmarking the whole deployment

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,562 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=7s)** Thank you. everyone having a good weekend or week, I guess, Friday? Um I uh I always like to start these uh how many of you have been here since yesterday? How many people have seen more than five talks? Yeah, I uh you know, that's fantastic. Sometimes I think it can get a little um you know, uh it can be a lot. So I often like to start my talks with a photo of my dog uh to loosen it up. This is Charlie. Uh he's a little upset that my wife put out the uh the Christmas tree uh already, so uh I'll move on to the actual meat of the conversation by showing you another photo of my dog

**[0:54](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=54s)** Charlie. Uh that's him shopping for the Christmas decorations. Uh but no, really what I wanted to talk about was um kind of where uh the the the conversation around inference and and what that means uh from a deployment perspective is kind of going over the next year. Um for some context before I distract you with that, uh you know, at RC uh we make open weight language models. So we, we, for a long time, trained on top of other, other people's open models, um, for enterprises, you know, for, uh, customers and insurance and legal and finance and a lot of highly regulated industries. There'd be, uh, you know, a Llama model that came out; they would need something they

**[1:42](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=102s)** could run locally on their own hardware, uh, whether it was for cost or, often, compliance reasons, uh, and we would help them train, uh, a specialized model for that task. Now we've moved into pre-training ourselves because uh a a of people started to care a lot about where model came from. Uh and a year ago when we started doing that, it was primarily and still to to a to a large degree um uh a lot of those models were coming out of China. And while there's no inherent risk to that right now, compliance and legal teams at large Fortune 100 companies don't really care. Um just a little background about what we do. Uh but the the reason this talk is called fast tokens, slow agents is that we're getting to a point now where um if you look back even a year ago,

**[2:31](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=151s)** uh a large majority of the work being done with AI was um you know, human to model. Uh in a in a you know, think about early ChatGPT, but even again, just about a year ago, you were talking to a model, asking it to look up something, asking it to write something, asking it to write a piece of code or edit a piece of code that you were then going to copy and paste into your IDE. Um and when that happened, there was a a a physical limit to how quickly you could interpret that information. So you'd have stuff like Cerebras and Groq coming out with these insane demos doing like Llama 370B going 5,000 tokens per second. Uh but in reality, we can't move or you know, react fast enough to comprehend

**[3:20](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=200s)** that amount of speed. Um humans on average can really only handle a little over 150 tokens per second such that we can read it as it's happening in real time. Um with the advent of reasoning models, that only gets worse because they yap for a very long time. Um and so there tokens optimizing for TPS uh was important, but a lot of it was um how quickly you could get the the user into that next message, how quickly could they start writing. Well, that's no longer a barrier. That barrier kind of changed you know, early this year, I would say late last year, where a lot of that communication started being agents, maybe not too agent, um but agent with machine. Right? You're going to have an agent

**[4:08](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=248s)** interacting with tools. You're going to have an agent using a web browser, often in a sandbox in its own environment. Um and that allowed these really fast systems like Cerebras, like Rock, uh like Sabanova, where they're doing, you know, many hundreds of tokens per second, that became more realistic. That became more valuable because again, we're not waiting on human comprehension. We're we're waiting on how quickly it can get a task done. Um so a lot of these people who were kind of playing the long game saying, no, no, no, fast really low latency applications are going to be important in the future, they ended up being right. But uh a different problem happened. Um is uh well, I mean, my chain of thought and how I'm going to give this talk does not often line up with where on the slides. Uh so if if it

**[4:57](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=297s)** never makes a lot of sense, that's why. But basically, this is me illustrating what I just said, which was um you had a period of time where you could generate usable output from a model and it didn't really matter if it was fast or if it was slow because that tool execution and that time to first token, if they remained the same, as long as a human could comprehend it, it was a okay. And that was why like early models like GPT-4 or even GPT-4.5 um were entirely usable uh because they were done in a chat interface. Let's change a little bit. This is a bit. I asked uh I gave ChatGPT my talk and asked it to make an algorithm uh for my conversation, kind of like a E = mc squared + AI. Uh so it came up with um this garbage. Uh but basically what we're saying is the amount of time for

**[5:45](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=345s)** the infrastructure around your inference is just as important as the amount of inference you're doing every second. So um now that a lot of these systems, you every chat GPT conversation you're having, every Claude conversation you're having, every um literally almost every single agentic application you are using, even if it's, you know, local on your computer, is using a sandbox of some kind. And that is a computer of some kind. Um, and now your tokens per second and the amount of useful output you can get from a model is no longer measured just by how quickly those tokens can be generated, they're measured by how quickly those tokens can be put to use. So I can generate tokens at 1,500 tokens per second, but if it takes 30 seconds to get a response back from a grep tool, because I'm using a sandbox with low CPU

**[6:34](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=394s)** count, low amounts of RAM, it doesn't matter, right? My useful tokens per second is much lower. Um, so you'll see a lot of these these these systems, especially when you look at like through Open Router, when a lot of the the the marketing work around that can be how quickly can you generate tokens. Um, that doesn't tell the whole story for how quickly you are delivering a useful service, whether to yourself, whether you're automating something internally for your company or for the end user, if you're if if you're building some kind of agentic application for a customer. So, you know, every single kind of agentic application, whether it's coding, uh, I mean, this example certainly comes from a coding, but you are, you know, there are all of these

**[7:22](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=442s)** steps that kind of have to happen in a loop to a degree, um, that are unrelated to inference. All right, everything in orange is not inference. Um, and they are they take up just as much, if not more time than the parts that are. So inspect the repository, call these tools, read all these files, produce the packs, say you're doing like a sweep and a verified type evaluation, um, and then apply that patch. All right, three steps from a model that involves prefill, decode, and applying some kind of tool. But everything else from spinning up new sandboxes, from installing all of the dependencies, right, how quickly not only can it grab that information from the internet, but how quickly can it apply those, especially if it's having to create or install or compile some binary on the

**[8:10](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=490s)** machine. Um I just lived in creating our own internal eval tool where I realized a lot of our uh I was wondering why though our tokens were going very fast, our evals were going very slow. Uh we were doing a lot of uh at build time compilation of dependencies uh and that that is thus what spawned uh me wanting to talk about that this weekend. So um when you're kind of looking at, you know, modern day I wouldn't even say inference optimization because you could infer that inference is related specifically to the model. Sure. But we're really talking about deployment, right? We are deploying these AI systems into real world scenarios. Uh and you have to think of the whole system.

**[8:57](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=537s)** Um so not just your GPUs, not just how quickly you are serving those tokens, not just how quickly or how optimized your SG Lang deployment is, but how into your entire system. Um you know, you have again you every piece of this process uh is is is becoming Well, here's the way I like to describe it is that for a long time like AI was a very shiny, useful magical intelligence in the sky. Um and more and more you are seeing these systems become ordinary pieces of infrastructure. Um they are a piece of most every application that is created nowadays has some form of AI tooling involved. Now whether it's user facing or not doesn't really matter. Most every company is using some form of AI code review. Uh I would I would argue that that means

**[9:45](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=585s)** that you have AI involved in your application, arguably more so than if it was user facing. Um every piece of the stack is starting to utilize these tools. And the more that we start treating them as pieces of software and as a piece of a larger stack, uh I think the more uh pragmatic our approach uh to optimizing them will be. Whereas if we treat it, you know, like this magical uh piece of machine sand intelligence. Um, I think we're going to kind of lose a little bit of our scope as we look at deploying these tools. So, um, sandboxes and I would argue a sandbox could encompass a lot more than just your typical, you know, sandbox from, you know, Firecracker instance from a couple of

**[10:33](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=633s)** years ago. This I would consider sandbox to be your entire virtual machine setup. Um, all of these things need to happen basically in every single agentic application. This does not change. Um, the speed of the model you're using certainly does, but one of the other things that people like to point to, which is certainly a part of optimizing these systems, is like if you look at artificial intelligence, they'll have your speed index, which again a lot of people like to optimize for. You'll have your cost index, right? Which how how expensive each task was to do. Um, and if you take those two things, you can calculate which was the fastest to get something done. Uh, there are a lot of models that, um, although uh, they they are a lot more expensive, they are a lot bigger, and they might be

**[11:21](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=681s)** more slower per token, you know, from your average provider. Like even think of like something like Fable, it certainly is getting some tasks done a lot sooner than something like a Llama 3 8B from 3 years ago, uh, simply because it's not spending as many output tokens churning over the same stuff. So, um, the entire system becomes an optimization problem, not just how quickly your kernels can go. Uh, again, I am repeating the same thing over and over again with my slides, but I do think that when you look at everything that needs to be deployed nowadays, um, there's certainly the model, the decoding, the weights of the model itself, what precision you're serving at, how are you doing your hyperparameters, and how are you sampling at it? Are you using some kind of uh, speculative decoder?

**[12:08](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=728s)** But then you have the model itself, I Uh I the harness itself, like how big are your prompts? Uh how much are you passing through each and every step? How is your context? Uh I mean how is your uh uh pre-fill caching? Are you doing that at all? Are you doing KV aware routing? But then your tools, how much are you filling into that context window with tools? How are those tools being uh called? Um are they being done in uh in the box themselves? Is it calling out to an external API? It's often a mixture of the two. Uh what how are you um you know your permissions? And then the biggest one, this execution environment, this is the stickiest one, right? Is is how are these systems being uh turned on every single time? If you imagine that uh you are trying to serve a a million users a day with a you know each of them doing five

**[12:57](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=777s)** sessions a day, so you're trying to do five million sessions a day. You're doing at least five million sandboxes a day, probably more like five and a half because some of them are going to fail on the first time they spin up, you have to spin up another one. Um so how can you get the the deployment of that image, the installation of those dependencies in every you know the the filling of that file system, especially if it's cached and you're having to like restore uh a session? How do you get that time from even 50 seconds to restore an image down to 45 is going to save you a tremendous uh amount of processing speed and it's going to keep your users engaged. Um and then there's certainly uh you know all of your typical um infrastructure problems around uh you know state uh uh uh in in managing your overall

**[13:45](https://www.youtube.com/watch?v=4ycyqQcrfCI&t=825s)** system. So if I could leave you with one thing, uh it is models are just another piece of software now. Uh they will certainly get better. There will certainly be new ones that are incredibly powerful from Close Labs. There will be really good ones from RC soon that are a little bit smaller, a little bit cheaper, but really really fast that can be used in a lot of different applications. Um and that will continue as you look at new shapes like something like decision models from Jev, you will not uh that will not be the last paradigm changing uh model shape over the next couple of years. So, treat them as software, evaluate them like you would software. Uh and I think you're going to navigate the next couple of years really really well. So, thank you. [applause] [music]
