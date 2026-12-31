---
id: ucPvGPlqKjU
title: "Build a Task-Specific RLM with SIE | Daniel Svonava | SGLang Summit 2026"
slug: build-a-task-specific-rlm-with-sie-daniel-svonava-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Daniel Svonava"]
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-09T18:32:21Z
video_id: ucPvGPlqKjU
url: https://www.youtube.com/watch?v=ucPvGPlqKjU
youtube_url: https://www.youtube.com/watch?v=ucPvGPlqKjU
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# Build a Task-Specific RLM with SIE | Daniel Svonava | SGLang Summit 2026

**Daniel Svonava**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=ucPvGPlqKjU) · [Conference site](https://www.lmsys.org/)

## Description

Which event caused an agent to fail hundreds of steps later? Daniel Svonava of Superlinked tests a recursive language model on LongRCA, a collection of failed agent traces with labeled causes. His system keeps the complete trace in a Python environment so the model can search it, inspect individual events, and call another model when needed.

He compares root-cause accuracy across approaches, measures how batching independent traces changes GPU cost, and shows how SIE serves the models locally or in Kubernetes.

Chapters
00:00 Finding the cause of a failed agent run
01:12 Inside a 343-event trace
02:44 Evaluating against LongRCA
04:32 Reading a trace in a persistent Python environment
06:02 Token budgets and output contracts
06:58 Following the evidence back to event 6
08:26 Batching traces and measuring GPU cost
09:58 Serving models with SIE

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,059 words · source: supa (en, exact timings)*

**[0:19](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=19s)** very much. Right. So I think yesterday was the last Saturday. Right. So I'm Daniel. Today we'll be speed running some description of recursive language models. Who here has played with this idea of RLMs? Hands up. Hands up. Okay. Okay. So this is somewhat new topic for you. That's great. So let's just dive right in. This is I think it's like 10 minute talk, so I'll I'll try to be quick. The picture over there are 400 trajectories of the recursive language model as it's solving a problem. And we'll basically in this talk talk about how to build these types of models, how to align the harness with the inference solution you have, so it works well

**[1:06](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=66s)** together, and what performance you can expect from from this type of agents or or harnesses. Okay. So the task we'll be using to the task we'll be using to experiment with the harness is a problem of analyzing long horizon agent traces. Okay. So you have an agent that's sitting there, coding agent would say, trying to solve a problem over hundreds and hundreds of turns. This this specific task we'll be working on is analyzing the logs of such agents and finding where things go wrong. Okay. So the agent eventually fails, but there is something several hundreds of turns earlier that is kind of the root cause of the problem. And so the task we'll be working on here is how do

**[1:54](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=114s)** you find that root cause. Okay. It's just an example problem that you might be building a task specific harness for, right? Um, just to give you an idea, this will be like hundreds of thousands of tokens. Um and here is an example of one such failure where, somewhere in the steps five, six, and seven, uh, the the agent is, uh, trying to find a regular expression to remove JavaScript from HTML files to kind of make them more secure. Uh, and then, uh, eventually there is a test for it that succeeds, but then in the end something slips through and the eventual judge agent judges it as a failure, and it's about tracing back to the initial edit of the regular expression. So this would be sort of the task that we'll be

**[2:43](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=163s)** building the agent to solve. Um, the data set we'll be using is called Long RCA. So this is a publicly available data set you can download and has human annotated long horizon traces, right? So this allows you to build your agent in a feedback loop, uh, with real human labels across five different tasks, planning trips, uh, developing software, and we'll constrain ourselves for the model that drives the agent that does the analysis for it to only have 32,000 token context window, okay? So this way we simulate for, let's say we are analyzing traces with 200,000 tokens, but the model we use only has a context window of 32,000, right? This way we simulate an environment where the

**[3:30](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=210s)** trace is much longer than what the model can eat all at once, right? Um, so there you have some distribution of the lengths of the traces in the data set and the size of the window of the model that we are using to solve the problem. So this means that the agent has to do work, right? Because it's a the the window of the model is so much shorter than the the whole trace we are we are looking at. Uh, we'll be comparing some different approaches. So we will uh, by the way the model we are using is self-hostable, so this whole thing can be deployed, you know, self-contained, uh, in your own cloud, and you don't have to send data to third parties. So we'll compare different strategies. We'll just throw the whole trace into the model with its full context window, which is 250,000 tokens. We'll have some non-recursive agent

**[4:18](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=258s)** solving the problem. We'll have a recursive language model-based agent solving the problem, and then we'll also just throw Claude code at the problem, right? So just Claude code with Opus 5.5. Hey, check out the trace, find the root cause. So that's that's the comparison. Now, when you build a recursive language model, the there's sort of like two ideas that are key to the design. One is that the the model itself never really reads all of the input that it's analyzing. So for this, we'll just have the whole trace as a variable in the scope that the agent can generate code against, right? And then we'll give it some tools for what it can sort of how it can poke at the trace in that variable and and some other, you know, tools that it can use. But basically, it never reads the full trace. It can only poke at the data that's stored in a Python variable. And

**[5:08](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=308s)** then it can, of course, call itself on parts of the data. It can generate code in a repl environment that then calls the agent again, and that makes it recursive, right? So those are the two ideas. It's recursive, and it can never fully read the input, so it has to use the tools to to process the data, basically. Just as a calibration or or when you build these things, you have to choose, let's say like a framework or you go from scratch, and then what is the sandbox for the generated code that is generated into this repl environment? We use DSPy and Deno for that. And you know, like if you take these traces and cut cut the first, let's say, 16k tokens, of course, you know, you'll solve like 10 out of 92 problems. But the RLM can get basically to the same quality as if, you know, you had a

**[5:57](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=357s)** much longer window model and threw the whole trace into it. Now, some challenges, you know, in developing LLMs, uh, that you should keep in mind. Um, first of all, I mean, we all are running this auto research loops, right? Hill climbing the the harness. Um, so just be careful about, um, how the tools that the agent is using to interact with the system are, um, giving the agent feedback on what's happening. So for example, one bug we had was that the tools were truncating the output and never actually added some kind of string that explained, hey, there was like this much more of the of the input. Uh, it also helps to turn on structure generation for the for the LLM itself

**[6:45](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=405s)** that drives the agent. Um, okay so in terms of, you know, this this couple of steps go through like one specific, uh, case, but I think I'll just jump very quickly through. That's the case where the regular expression written on step six, uh, was sadly incorrect and, uh, eventually led to a failure and the recursive language model uses the tools to drive all the way to that, uh, step six and discover this. So, um, by the way, the slides will be available online, so if you like actually want to look at the details, you'll be able to do that. Um, and there are other examples here where this of course spans across different domains, right? It can be planning of travel where somehow in very early step the original planner agent decided to

**[7:35](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=455s)** change the requirements suddenly to fit some objective and the LLM found out about it, um, and and you know, similar such examples here. Uh, okay, so for some results finally, um, basically this is the solutions in the original paper when the data set came out, where the LLM powered by the Quen 27B, which is the self-hostable single GPU model, basically matches the performance of the original paper's harness powered by the deep-six flash model, which is, you know, order of magnitude bigger model. Um, so this is pretty good. Um, for the size of the model as well. And uh here is an important idea where I want to make a point of co-optimizing um

**[8:21](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=501s)** the inference solution with the harness. So for example, because the RLM only has a model that has 32,000 tokens in the context window, it needs the the inference solution needs way less memory because the context window is much shorter, which means you can run those requests in parallel, right? So the RLM, let's say can run eight requests in parallel for the same compute as the full context window version of the model could, right? And this way, even though you are running many more requests with the RLM that's like calling itself, in the end the the cost per analyzed trace is is very competitive. And co-evolving these things makes makes all the difference basically. Um,

**[9:07](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=547s)** here is here is some comparison with modern tools. So let's say the the of course Cloud Code with Opus 5.5 is better. Just throwing everything into Opus is better, but as we have seen, you know, if you want to self-host and use open source models, the RLM competes with something that is powered with much bigger model. So here is kind of the and of course it's very cheap, right? So compared to the other frontier stuff is much cheaper. And then basically the the way we run the model is using our open source inference stack called Sai, which uses SGLang on the on the backend, but it it allows you to scale this up to like a full Kubernetes cluster and get all of those tiny requests parallelized across many machines. And you know, the quality of course goes down the longer the trace, so that we

**[9:56](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=596s)** show that here. And this is kind of the deployment that I mentioned. So we have this runtime that's compatible both with Apple Silicon and we have a Helm chart if you want to scale this up to the whole using the same API. So, we have a cookbook that allows you to replicate all of these and scale at the solution and then also co-locate in that cluster other types of models. So, you know, for your exercise at home, see if you can add other tools for the LLM like embeddings, rerankers, decision model maybe to score the different traces. And once you need a solution that is basically an inference cluster running all of those different models all in one pile, that's what we built Sci for as a as a kind of one unified cluster that just loads all of those

**[10:46](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=646s)** models onto as few GPUs as possible and allows you to do it and it's all open source and Apache 2.0 and free and built on SGLang. And the last thing I want to mention is that, you know, an offering of inference credits. So, if you go to our serverless product, we have $500 of credits that we give out for people who apply with their projects. We have, you know, DeepSeek Flash, GLM 53 Flash, Qwen models, and then also very like specialist models, you know, OCR models for parsing documents, embeddings, rerankers, about 50 different models. I think maybe six different decision models as well. You know, the B3 Ultra, the Perplexity decision models is all available on our serverless offering and for 500 bags you

**[11:34](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=694s)** can process, you know, many billions of tokens. Okay, I think that was 12 minutes, yeah? Is there like a Q&A or? >> No, we don't have Q&A >> No no Q&A, okay. Okay. >> two more minutes. >> So if if anybody here is building recursive language models and you are running evals and they are super slow and, you know, not quite working the way you would like, I shared the same experience. I really like the idea, but it's kind of hard to get it to work properly and efficiently. So if you are building these kinds of things, feel free to connect with me uh on on on Uh if you just basically go to superlink.com, you'll find the contact info and uh I'll also be hanging out here if you want to

**[12:21](https://www.youtube.com/watch?v=ucPvGPlqKjU&t=741s)** talk afterwards. All right, thank you very much. And uh have a good conference.
