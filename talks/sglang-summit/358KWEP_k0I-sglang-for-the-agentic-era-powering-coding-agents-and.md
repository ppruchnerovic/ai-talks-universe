---
id: 358KWEP_k0I
title: "SGLang for the Agentic Era: Powering Coding Agents and Automated Optimization | Emad Barsoum"
slug: sglang-for-the-agentic-era-powering-coding-agents-and
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Emad Barsoum"]
channel: "LMSYS Org Official"
duration_min: 27
published_at: 2026-12-08T00:51:53Z
video_id: 358KWEP_k0I
url: https://www.youtube.com/watch?v=358KWEP_k0I
youtube_url: https://www.youtube.com/watch?v=358KWEP_k0I
tags: []
topics: ["Agents & orchestration", "Coding assistants & agents", "Inference, serving & GPU infra"]
transcript: true
---

# SGLang for the Agentic Era: Powering Coding Agents and Automated Optimization | Emad Barsoum

**Emad Barsoum**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `27 min`

[Watch the recording](https://www.youtube.com/watch?v=358KWEP_k0I) · [Conference site](https://www.lmsys.org/)

## Description

Emad Barsoum looks at coding agents from both sides of the inference server. First he follows the persistent prefixes, tool calls and decode work of an agent session. Then he shows how AMD’s ROCm Hyperloom uses agents to profile, patch and benchmark SGLang itself, including the checks that determine which changes can ship.

Chapters
00:00 Coding agents as users and developers of SGLang
02:20 The shape of an agent session
06:02 Why the growing prefix dominates input
08:12 Scheduling around tool calls
11:46 Introducing ROCm Hyperloom
14:14 From profiling to a benchmarked patch
17:02 Performance results on MI355X
18:10 Why verification becomes the bottleneck
22:22 Delivering agent-written kernels through AITER

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*3,256 words · source: supa (en, exact timings)*

**[0:12](https://www.youtube.com/watch?v=358KWEP_k0I&t=12s)** Beep. >> Yeah. Hi everyone. Hi everyone. I'm happy to be here and get to see So so so welcome to the first summit My name is I lead the performance research team at and I'll talk about So this session I will focus on two things. Faster, which is important, but also the way around:

**[0:59](https://www.youtube.com/watch?v=358KWEP_k0I&t=59s)** using agent to improve, optimize the performance of. Use agent to optimize the performance of. So, pretty much, this is the: Faster, we have, Faster, optimize faster and as you and you have that. So, this is what we talked about. We'll look at high level about and how the difference and what optimization or future, where where you can improve such a workload. Second we'll talk about using agent to optimize the end-to-end stack and one of the things that I'll

**[1:47](https://www.youtube.com/watch?v=358KWEP_k0I&t=107s)** is from which is an end-to-end agent workflow to optimize any workload. This is kernel level optimization, fusion, mega kernel, including also schedule optimization parameter. And then we talk about what's the bottleneck and what how we can tackle them like the, and then of course goes about what's the. So, let's look a little deeper about agent workflow and what actually running and what actually affects the server. So if

**[2:36](https://www.youtube.com/watch?v=358KWEP_k0I&t=156s)** before agent workflow most of the work like like other, it just we send the prompt to get the result and that's it. Once we go to agent workflow the entire system have a location for the entire system not only on the GPU side. For example you have to ask a specific like for example write code test code or refactor code You have agent do code coding create sub task. You have also agent execute, and some of those code execute is pretty slow. For example, if you are building a large, a large that huge amount of time spent only on the CPU, and then you good is it bad, and you iterate, you try different idea, and of course there is a

**[3:24](https://www.youtube.com/watch?v=358KWEP_k0I&t=204s)** lot of you can defy, a lot of that you can avoid and like orchestration and other, but once it's finished, you have the PR ready to submit or you have the optimization ready. So this is different behavior than any other in the past. For example this is some of them from this some from the from the traces itself on agentic workflow so it can be above and beyond depends on how much the work what kind of workflow you are using and how many hours of day you are running the agent. But you are you are we are talking here about you have to think it session 43 to average 43 term.

**[4:10](https://www.youtube.com/watch?v=358KWEP_k0I&t=250s)** Agnostic work flow is input heavy because you are keep appending the input input to the ratio between input and output is very large and most of the input you try to cache it and prefix. So the performance bottleneck usually is the code but the input token is pretty much for this session is 321. The session also is not single agent. You have multi agent and session with agent and some of them different Those are branching from the KV cache or from the from the cache and each one and we need to be treated very careful so you don't reset or infect the cache and you everything again. Standard LLM just keep sending request get result and human in the loop. For agent the work autonomous you have

**[4:59](https://www.youtube.com/watch?v=358KWEP_k0I&t=299s)** pretty much huge number of request for a single task. In this case it was 340 requests per single session. This is another view also to see what the expectation and what the the token pretty much usage. For agnostic and pretty much I expect some of you might have hated when we are using agent. The token increase is pretty much you are not talking about 5X or 10X. It can reach even to 1,000X token increase usage because, pretty much, you are having the agent work, multiple agent work, autonomous for multiple hour or multiple day, and this is pretty much... First of all, of course, it's very costly. But second, there is a lot of what what you need to optimize and

**[5:48](https://www.youtube.com/watch?v=358KWEP_k0I&t=348s)** performance, and even if you want to also reduce the cost. Another thing for agent GPU of course important but GPU is the entire system end to end is becoming extremely important. So GPU only is not the single part that impacting my area. CPU IO caching strategy. For example, this is comparison with the with the two benchmark, one at 48 concurrency and one at 64 concurrency. The gray bar is doing heavy caching only on the GPU memory. The orange bar is doing heavy caching also on the host DRAM, which have more memory. We are now going also on SSD

**[6:36](https://www.youtube.com/watch?v=358KWEP_k0I&t=396s)** which is L3. So as the input coming longer and longer, you are trying to pretty much serialize and smart use smart algorithms to cache the data and cache the state so you don't need to recompute again. For example, at 64 concurrency, the impact of using the the host memory for caching, it's almost increase the performance by 2x. And some as as you have bigger model, longer sequence length, big longer time for the agent to to work, this is pretty much you also need the SSD storage. We see people now more and more as the model improving capability. They running offline. By that I mean they provide all the all the requirement, what tasks need to be passed and they keep running the

**[7:24](https://www.youtube.com/watch?v=358KWEP_k0I&t=444s)** model couple of day and then get the result. So and some of those blow up the cache, blow up the number of unless you so you don't go beyond them. Of course, this is pretty much the the sequence keep going by append. You get output, it get appended to the input and the input keep growing. However, if you do something that are especially depend on your hardness and how to use it, if you do for example summarization or reorder, you reset the and you pay huge penalty in performance. So how you do your hardness for it's not purely for quality of the output, it's also how much you want to keep everything from being evicted from the memory and how much the performance

**[8:11](https://www.youtube.com/watch?v=358KWEP_k0I&t=491s)** hike. Another interesting thing that also looking this is from a real traces worth time is and a lot of times that the GPU is by the way. And the biggest time and the culprit is tooling code. If you are calling compiler, profiler and other, you are now not having the GPU running idle. Imagine if you have 16 user you want to support 16 concurrent user. The naive or simple algorithm is to have all of them start at the same time. When you do that, all of them of course depend on which one request might be different, but all of them will be stuck on the tooling pool and leaving the GPU idle.

**[8:59](https://www.youtube.com/watch?v=358KWEP_k0I&t=539s)** If you if you make your schedule aware of the agentic workflow, might do something different. Like for example, even for 16 request, you don't map it as batch size of 16. You map it as smaller batch size and send it as smaller batch size. Here you increase the interactivity. So this is becoming a problem mapping mapping end client What's the open solution and what's the metric it depend on your scenario. If you are looking for support interactivity and other, but having the stack aware of the workflow and you have the right node, you might do a lot of smart optimization. Okay. So what we need for agentic workflow? We need to think about it at least for the KV cache

**[9:48](https://www.youtube.com/watch?v=358KWEP_k0I&t=588s)** not per request, not per model, but the entire session. And some of these session have a gap. For example, you can have a one minute calling a tool or more. Does that mean one minute idle without touching the cache, you reset the cache and effect, then you pay the price once So you need to have some flexibility aware about the how you do and size. fixed aware also how you deal with the resulting and you set the Speculative especially for become more and more important. Coding structure that are less variation than human natural language.

**[10:36](https://www.youtube.com/watch?v=358KWEP_k0I&t=636s)** So we should be able to create a much more powerful draft that have high acceptance rate than in natural language, and this has become essential to improve the performance; and also need to aware of main model model. You saw all the progress done in decision model, like is started with chief and a lot of other model following that. Do we have something for? Also, not all the model need to be model or other, so that we are able to switch the model and be able to that. That becoming more and more, if I get some that pretty much

**[11:25](https://www.youtube.com/watch?v=358KWEP_k0I&t=685s)** be able, aware of the scenario in terms of higher expose the right. So we have the and the end we optimize it for that much more investment than treated as stand alone. So, so this is the first part, talk about the workflow we have here and what how the workflow different than and and what you need to as the the. Now the other things, a lot of other company, we are going to look for optimization now and the goal here, how to scale, how to

**[12:14](https://www.youtube.com/watch?v=358KWEP_k0I&t=734s)** move fast, how to make it pretty much push of water. So we create a a product called Rock and Hyper Loop. We announced in So the Rock and Hyper Loop is end to end Asian optimization. It was not optimized only in kernel. It optimized the end to end workflow model including action and parameter. All parameter each parameter shapes had different kernel optimization and and it's open source so anyone can made performance optimization. In the past So we need make sure the pretty much

**[13:08](https://www.youtube.com/watch?v=358KWEP_k0I&t=788s)** is how a kernel generated from workflow. And this has become pretty much the fastest How to kernel that you can depend on it. So at the kernel level and and correctness and performance sandboxes so any kernel that crash We pretty much try to be able to have a set of of course The space is huge So using the profiler, using the

**[14:04](https://www.youtube.com/watch?v=358KWEP_k0I&t=844s)** from one method to another we try to introduce the search space. So for Hyper Loop we do we have a profile profile workload and some efficient to make it to make it to make it amenable Asian. Then we look at stage that when we try to understand the water in we need to use organic improvement. We also measured the flying about make sure the kernel. We support multiple kernel like Triton flight Also framework model optimization. We do a lot of benchmark as verification staff. So pretty much we have multiple candidates. We need to verify that are

**[14:52](https://www.youtube.com/watch?v=358KWEP_k0I&t=892s)** numeric accurate and then those candidates to read from them and generate more candidates. We can do micro benchmark, and then we do end-to-end test, and we do, of course, numeric. And this is pretty much an example about a single workload that take week to optimize it, and for hyper loop our advanced reaching to 455 a model that not optimize for 455 We run it at hyper loop and in 12 hour we get performance optimization. This whole run without So the profile analysis optimization validation and the loop continue. We also looking at multiple

**[15:42](https://www.youtube.com/watch?v=358KWEP_k0I&t=942s)** model algorithm. For example, can it have both multiple model collaborate with each other or critique each other? There are a lot of algorithm in which if you are if if you can afford multiple model at the same time like or any of that open model, you can actually have them challenge each other and you get even better performance and of course provide more insight. This is some of the performance we get from across various hardware. So this is pretty much the core loop and the optimization sync implements benchmark and workflow optimization provides a bridge plan which kernel to optimize and and keep working also can provide time limit that you have only

**[16:31](https://www.youtube.com/watch?v=358KWEP_k0I&t=991s)** one hour that is the best performance. This is some output here and this show that agent now are great agent performance engineering and can help pretty much even writing complex kernel. This is list of model that we optimize and that uplift of them end to end which is large some of them is more than 100% of course depend on the first line. This is if you are familiar with this from inference X this is the Pareto across X axis is Y axis is the per GPU. So this is what I like about the this Pareto it depends on your you need offline scenario you are here.

**[17:19](https://www.youtube.com/watch?v=358KWEP_k0I&t=1039s)** Do you need high scenario like chatting you are here. Do you need high interactivity you are here. So the white curve Pareto that was the best line. The orange curve that was optimized by end to end. If we look at here we also teach the agent to write mega kernel and mono kernel. This is very this is very important for the high interactivity because you hold the host overhead pretty much the entire code everything and that was done without human in the loop including decoding and mono kernel deployment This this is another example for 5.2 the same baseline and we improve it

**[18:09](https://www.youtube.com/watch?v=358KWEP_k0I&t=1089s)** by agent workflow. Okay. That's great so what the problem now we can easily optimize using agent. What's the problem the main problem okay once you optimize the patient How you will absolutely or or your own products And who is the accountable for that? Some of the stuff that you saw here it generate around more than 1,000 No way in human will refuse it. Especially the amount of PR and code change is pretty large. If you do it if you do it manually reviewing some then

**[18:58](https://www.youtube.com/watch?v=358KWEP_k0I&t=1138s)** then human in the room So the problem become here what you need back from the agent in your point of view to harness guard land or or fail over to give you the confidence that untrusted code generated by the you can use it in production. And this is pretty much what's the priority and what's the engineering problem. Of course that that is important. Performance need to be you should be agent over fitting performance. And if you change the parameter the performance will drop So how you We were hacking the agent are very good to get you the rewards that you specify and some actually add and what you

**[19:47](https://www.youtube.com/watch?v=358KWEP_k0I&t=1187s)** attend to. So you need to be very very careful and there is a lot of literature about that about how to make sure that how to make sure that the agent give you what you are So so pretty much you need to help the agent to make sure it's really accurate. Make sure the the performance is actually give you the right performance that is worth. Make sure that is that it's pretty much it's it's working in production and it's it's not trying to just over fitting the robot. >> So what what can go wrong? First, first agent, their goal is to achieve what you

**[20:35](https://www.youtube.com/watch?v=358KWEP_k0I&t=1235s)** specify. And if what you specify is not clear and ambiguous, sometimes what you specify to agent, you are treated as a human, which, which it shouldn't. You should be very careful what you specify and what, what, what you got. This why agent try to can use to check each other, but you can also some mark that the agent accumulate accumulation of error silent on its own. So all of these in some of the models that we need to more and stronger hardest to block them. So one of the things that we can set for

**[21:25](https://www.youtube.com/watch?v=358KWEP_k0I&t=1285s)** important the goal here is to scale optimization and end to end and be able to. So each or it cannot be just, it need to what's the benchmark what's the and this part someone can review and do that as a evidence for model to make sure what happened. We should be able to run and make sure that art can be merged job problem and be able to run and auto match of course and on it and we need to with the unit test. Agent also try to go for the So having of

**[22:20](https://www.youtube.com/watch?v=358KWEP_k0I&t=1340s)** Another to help us to be able to be faster and be able to upstream essential AI. We create the This is Asian So, we have a which is our high performance kernel library that written by external expert human. And this is the one that and most of our So, and this is already integrated to So, what we see as our stable and we add as and be able to and we have the ability

**[23:08](https://www.youtube.com/watch?v=358KWEP_k0I&t=1388s)** on the If if a faster will use it. That's the advantage of that that this is the library that So, we can make sure we are library 100% we test kernel in the library. We validate So, this enable us single library that we can make sure add the validation and So, too much at the high level.

**[24:03](https://www.youtube.com/watch?v=358KWEP_k0I&t=1443s)** The goal here is and us especially to serve the Asian and performance. Asian can be use it the kernel and performance. And this is to use specially for model and others that we can't Asian for Asian to generate my school and be able and use the Asian >> And for agent to generate code to my store and we able and use the agent to my is offline. However, you can also do that in production. You have agent in production understand the user scenario

**[24:53](https://www.youtube.com/watch?v=358KWEP_k0I&t=1493s)** that how many requests you are getting and optimize optimize your endpoint for the scenario that you are getting, and this is dynamic optimization. So agent now becoming a new They have different behavior and it's getting getting bigger and bigger. I see now running agent in the background for days even weeks. So and of course we scale it to multiple and use multiple tools. So that what the number that you saw here pretty much next month will be bigger or different set of number. Second some of the work that you are doing harness and so on can be need to be revisited and redone the stuff that you do with the that you

**[25:43](https://www.youtube.com/watch?v=358KWEP_k0I&t=1543s)** currently work with with the current model will be keep changing. So this field is moving very fast and we need to make sure to optimizing to keeping updating the guard rail and work as community to to see how we can have that as a part of the open source. I like it the talk today in the morning about the next version of focused on how to enable them at scale. So this is applying exactly for them. You are not running any more model you are running this entire session. So agent now becoming a very good at performance optimization even even getting the complex algorithm in the past. This will trying to scale and

**[26:32](https://www.youtube.com/watch?v=358KWEP_k0I&t=1592s)** expert focus on That's it. Thank you. [applause]
