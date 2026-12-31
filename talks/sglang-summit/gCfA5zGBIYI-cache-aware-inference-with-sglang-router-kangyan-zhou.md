---
id: gCfA5zGBIYI
title: "Cache-Aware Inference with SGLang Router | Kangyan Zhou, RadixArk | SGLang Summit 2026"
slug: cache-aware-inference-with-sglang-router-kangyan-zhou
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Kangyan Zhou"]
channel: "LMSYS Org Official"
duration_min: 12
published_at: 2026-12-03T04:43:44Z
video_id: gCfA5zGBIYI
url: https://www.youtube.com/watch?v=gCfA5zGBIYI
youtube_url: https://www.youtube.com/watch?v=gCfA5zGBIYI
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Cache-Aware Inference with SGLang Router | Kangyan Zhou, RadixArk | SGLang Summit 2026

**Kangyan Zhou**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=gCfA5zGBIYI) · [Conference site](https://www.lmsys.org/)

## Description

An agent sends its conversation history with every turn. If the next turn lands on an engine that already has that history in its KV cache, the engine only needs to process the new tokens. But how long is it worth waiting for that engine when another one is idle? In this RadixAttention Room breakout session, RadixArk’s Kangyan Zhou explains how SGLang Router weighs prefix-cache hits against queue length.

Zhou traces a request through rendering, tokenization, cache lookup, and dispatch. He shows how a difference in the way the router and engine tokenize the same request can spoil a cache hit, and how a shared preprocessing library keeps them in sync. He closes with the roadmap for reinforcement learning rollouts in Miles, including how to handle engines that are updating their model weights.

Chapters
00:00 Introducing SGLang Router
00:48 How routing affects cache hits and time to first token
02:25 Tracing a request from chat template to engine
04:11 How engines report cached context to the router
05:43 When the router and engine produce different tokens
06:58 Inside the shared SGLang Renderer
08:01 What changes when routing RL rollouts?
09:10 The proposed Miles rollout and weight-sync loop
10:50 What ships today and what comes next

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,975 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=7s)** Hello everyone. I'm Kongye and today I'm I'm Kongye from Redexar. So today I'm going to talk about Echelon router. Yeah, so here's a quick agenda of today's talk. So why router actually matters and you know the second part is what what will the router will do? Like how to route the request to the how to route the request to the engine that has the best best cached rate. And then the next thing is the Echelon renderer. So how we make sure the the router render and tokenize the request exactly as Echelon does. And the last part is how the router works for reinforcement learning. Yeah so so in so first part is you know why the router actually why the router is

**[0:56](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=56s)** important. So in 2026 the agentic workflow has been has gained popularity and for agentic workflow one of the most important part is the pattern is you know for the each turn will will each turn will kind of send the entire conversation plus just a little bit more at the very end. For so for agentic requests we'll see the cached rate or the the repetition of the repetition of the each turn in the conversation will be you know more than 90% or even 95%s. So let's take the graph on the right hand side as an example. So in on the left part of the graph you'll see you know the the turn the the each turn will be sent to three

**[1:44](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=104s)** different three different engines and each engine so in this case it would not have hit any cache and then your your time to first token will just explode. But on the right hand side you know for the the request will send to the same engine and this case, the engine will only need to prefill just the new the new content at the very end of the conversation. In this case, you know, you'll be very happy you'll be very happy about your TTFT. And yes, so that's so in this case, router actually decides your, you know, cache rate and your time to first token by place the request to the most suitable engine engine instance. Yeah, so here's the, you know, the life the life cycle of the router. So the

**[2:31](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=151s)** router will actually do four things. So one thing is so you'll first render the request, you know, it will apply the chat template apply the two tools like set the reasoning effort, etc. And then it will try to tokenize the request, you know, convert all the requests to token IDs. And then it will try to match the tokens with the global index. In this case, the engine will try to send the the engine will send KV events back to the router where the KV events is, you know, what's the what's the KV indexes that the the engine possesses. And the router will try to, you know, match the this new request by the via the with its global index so that it knows, okay, what's the candidate engine

**[3:19](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=199s)** that the it will has the it will has the, you know, best prefix prefix cache hit. And then the last step is just it's just a dispatch. But in this case, there could be some, you know, override for this scheduling policy. For example, if the best cache hit rate if the engine with the best cache hit is already pretty hot, so it has a lot of queue requests, so you probably just want to send it to an idle engine so that it doesn't have to, you know, stay spend a lot of time in the queue. Also we, you know, we build this as a, you know, a standalone Rust binary, and we intentionally don't want to have a lot of dependencies so that, you know, and also we make sure it's it is highly available so that you can run two or three router instance and in Kubernetes and you all each and they

**[4:10](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=250s)** will make the same routing decision. Yeah, so I think we we made this we made this choice based on some industry precedents and in this case the engine is the source of truth of the KV events and which we believe it makes more sense because the engine knows what's the engine has more context on the know the what's what's what lives in the device memory, what lives in the host memory and you know when the KVs are actually evicted from the you know either host or device. Also we yeah also you know we try to make sure the router is a extremely you know lightweight process that won't add any overhead for the during the request processing. So in this case you know we try to shard the global index tree so that you know the

**[4:57](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=297s)** the request dispatching process will be pretty lightweight. Also we try to make sure the request will only be tokenized once at the router end so that it doesn't have to be token re tokenized another time at the engine so that you know you don't have to deal with all the random bug with all the Python library with Python or the you know the thread starving the like the starving on the Python etc. So which also give us a pretty good performance improvement and also we make sure you know it works well with all the features for example like for Eagle the KV events is slightly different has a slightly different format and all the page size for TCP and also DP DP DP routing DP ranks. Yeah. Okay so so let's move on to Scylla

**[5:46](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=346s)** renderer. So in the previous slides we discussed that you know we want to make sure the router and we only tokenized once at the router so we that we don't have to to have performance gain. But in this case we want to make sure you know the router and engine will actually actually have produce the same content after tokenization. So maybe let's take the picture here as an example. It's probably not the most It's probably not the most appropriate example, but it's probably the most illustrative one. So in this case, the engine had So engine and the router tokenized outcome is different on the effort level. So it will tokenize once at the router and tokenize another time at the engine. So the cache rate will be pretty will be very limited because you know the

**[6:35](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=395s)** difference for the KV indices actually differs around like you know one at the 1/3 of the entire request. But if you tokenize only once at the router, the tokenized outcome is actually different from what the engine would actually see. So in this case, we want to make sure there's a shared library for both the router and the engine so that they will produce the same result. So this is what we So this is what you know processor does. So we we built this from RFC and turned it into a standalone library so that you know it can work for both and the Rust server. Also yeah, so it has three components which which basically the same thing we just discussed. You know the renderer, tokenizer, and and the parser. And also we

**[7:26](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=446s)** Yeah, and we built this upon Dynamo's front end craze and thanks for the kudos for the Dynamo team. And we just made some little change to you know make sure the behavior aligns with you know Python's Python server as well as you know some just add some you know additional models. Yeah, and yeah, and while we are not yeah, and while we still have the Python server, we have a you know test picture to make sure this library actually works for has the same output of the S S Python server during the migration. Yeah, okay. So let's move on to the reinforcement learning. So what does it mean for what does the you know how does reinforced learning you know change the requirements for router?

**[8:14](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=494s)** So, I think first thing is you know like for the training for at training time you have a lot of engines. So, you actually always want to have a router to place in front of those engines so so that you have the router to help you decide which request which engine will post process the request. Also, you know the during training time the weights could change and you don't want to engine to process the stale weights and generate samples that could silently degrade your your training performance. Also, you there could be you know the engine the trade during training time you could generate a lot of samples on one trace and you want to make sure you know there's no like engine related there's no retraction on the engine. Also, on the some non-standard fields for open AI API requests for example like the

**[9:03](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=543s)** log probabilities and the like routed like which expert is routed for for MOE models. Yeah, so putting everything together here's the design. So, on the on the right part of the graph you'll see there are a couple of engines. So, your engine one and engine two are the heavy parts. You know engine three is trying to you know it's actually updating the weight version from V6 to V7. So, router knows it and it will just remove the engine from the remove the engine from you know the the fleet. And the engine four I think it's I think everyone probably know that GPUs is not that reliable. You always want to have some remind always have some you know engines new engine or new machine trying to join the fleet. And in this case the router also automatically discovers the engines this new engine

**[9:52](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=592s)** once it's ready. And yeah, we also yeah, we also have some well the router also take control of the machine. So, it will you know reserve the request token against the you know free KVs on the engine and also make sure you know have the some sort of session cap for the for different RL sessions. And also we'll make sure, you know, the router takes control of the uh have the staleness control and make sure you know it won't have the stale ways for the uh that could uh could degrade the training performance also and also router will return all the uh extra API API fields that is returned uh that is uh provided by the engine. Yeah so so yeah, so I think we've been spent most of time on the you know uh on to

**[10:41](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=641s)** make the router ready for inference and uh here's the next I think we we just discuss the next things that we want to work on for the uh reinforcement learning. Yeah, so take uh so a quick recap of the talk. So we Epsilon router is Epsilon native uh like router router well that can you know render and tokenize parts of request exactly as the Epsilon engine does. And then also you know make it's lightweight is like performant and also helps to make the right decision to place the request to the uh right engine. And the next step for us will be make sure the it's RL ready. And all the code are already available uh in Epsilon router on the uh in the Epsilon main repo. So if you use it and find any issues and uh find any bugs

**[11:30](https://www.youtube.com/watch?v=gCfA5zGBIYI&t=690s)** feel free to uh raise uh you know raise a issue or raise a PR request to us. Uh that's it. Thank you.
