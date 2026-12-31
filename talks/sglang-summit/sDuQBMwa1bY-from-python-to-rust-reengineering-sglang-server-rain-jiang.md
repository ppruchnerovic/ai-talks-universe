---
id: sDuQBMwa1bY
title: "From Python to Rust: Reengineering SGLang Server | Rain Jiang | SGLang Summit 2026"
slug: from-python-to-rust-reengineering-sglang-server-rain-jiang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Rain Jiang"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-10T22:31:03Z
video_id: sDuQBMwa1bY
url: https://www.youtube.com/watch?v=sDuQBMwa1bY
youtube_url: https://www.youtube.com/watch?v=sDuQBMwa1bY
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# From Python to Rust: Reengineering SGLang Server | Rain Jiang | SGLang Summit 2026

**Rain Jiang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=sDuQBMwa1bY) · [Conference site](https://www.lmsys.org/)

## Description

Rain Jiang traces the boundary between SGLang’s Rust request-processing frontend and its Python scheduler and GPU workers. Short requests expose overhead that kernel benchmarks can miss. Jiang then follows traffic through the global router and shows how router placement and batch size affect a rack-scale GLM serving benchmark.

Chapters
00:00 Reengineering SGLang’s serving frontend
02:14 What moves to Rust and what stays in Python
02:52 Embedding the Rust server in the scheduler process
05:14 Load balancing across data-parallel ranks
06:48 How concurrency exposes frontend overhead
09:12 Routing text at the gateway and tokens inside the pool
10:28 Rack-scale benchmarks on GB300 NVL72
11:56 Placing routers near decode workers

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,086 words · source: supa (en, exact timings)*

**[0:10](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=10s)** Okay. So, today I'm going to talk about the from Python to ROS which I'm [clears throat] of the epsilon Python to ROS server migration. Currently, we already support like the deployment on the ROS server with epsilon if you like it. And then we are probably going to launch it like end of this month if it's possible or like end of this year. So, yeah. So, let me talk about this let let me talk about this more about the the and then how do we why we like what problem we're trying to solve and then what are kind of you know architecture we are what different compared to the Python and you know the ROS, right? And then why we need to do this. So,

**[0:57](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=57s)** this is like mostly like a we what we're going to cover in this talk. Um so, so the the problem is actually not from on the the model you can you can see the like from model is kind of extremely efficient especially in the YEP right? 72 and then especially with the agent workload the like is extremely high than the decoder part you know you can can get like way higher concurrency, right? And then, in this part, like the engine itself you know, the engine is the... the scheduler. Everything behind the scheduler is so super, super efficient,

**[1:45](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=105s)** but then the CPU kind of become a block blocker, especially when you run with YEP, the, you know, the DPP part, and then the DP controller in Python server is after the server. So, you see if you have uh 64 um DP rank and then you have just a single uh HTTP server then that DP park like a uh DP final process it kind of pay for for the uh Python server. So the boundary for the um Rust server and then the the Python right now is uh the uh we are going to have Rust server in front of Python scheduler for existing uh architecture. But then the scheduler we are also trying to migrate to Rust that's from

**[2:33](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=153s)** uh the engine. So yeah. So the the Rust server is most focused on the HTTP and you know streaming and then tokenization tokenization whatever and then the Python will be focused around the scheduling model runner and then the kernel launch stuff. Yeah. So um in this slides we are trying to um dive deep to the architecture of this uh you know of the Rust server. So you can see the Rust server will have couple of components API server this is already in the code API server which is will handle all the you know gRPC HTTP stuff and then we also have the team ingress which is right now called to scheduler. Uh it's a like a uh single

**[3:21](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=201s)** single thread and then we have a tokenizer pool and then we have the like a to scheduler like channel and then there's a Rust to Python deal boundary which is you know the the the data transfer between the Rust to Python. And from the egress from the egress parts the Python scheduler will generate SSE from the you know like it will generate the the output tokens and then pull it to the channel back to the egress which is from scheduler and then to the the tokenizer short tokenizer is like a is like a final so you can see it's more like a speaker, like traditional speaker model. So for example, Tim ingress probably is one thread, but

**[4:10](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=250s)** then the tokenizer you can have multiple thread, right? And then the same thing for the API server can model thread. So for API server and tokenizer, the tokenizer is kind of we more recommend is like a end-to-end and then everything else is probably just one thread and then we can pin the CPU cores and then this is for the you know, the how they how how we embed the raw server to the Python scheduler. So so before like a just recap before before the migration, the Python server will have multiprocess, right? The Python server will launch its own server and if you enable the multi tokenizer, then each tokenizer is a process and then the scheduler is a process, this

**[4:58](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=298s)** detokenizer is a process. So with the Python server like they have you know, a bunch of process, but here you just have one process for you know, which is a scheduler process. And for this architecture change, the DP attention also changed. Just just remind you the very beginning I'm trying to explain how the DP works with the Python server. Right now the DP attention is like each GPU rank will have a scheduler and will embed raw server. It will have the API server which is gRPC or HTTP endpoints, right? And then the DP rank will be replica. For example, the DP rank zero is is probably we can

**[5:46](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=346s)** say 30,000 point port and then the DP DP rank one would be 30,001, something like that, right? So how the DP attention works, it's like we were put SGO router in front of the you know, the who are inference engine. So it will have the client load balancing for the for the DPU tension, right? In this way we can we can we can avoid the Python server which is like a the during the DB DP DP controller load balancing with the Python server which is a single Python server. Let's say for MLO 72 you might have 18 racks, right? You have like 36 CPUs. You know, the ARM CPU is not that

**[6:36](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=396s)** efficient, but with the Python server you can only run on one CPU and probably one core for the process. That's that's the pain, right? If you have one AP, right? So [snorts] Okay, so this is pretty nice diagram. We can like face the data. Data is the [snorts] So you can see there's a couple of dash line and a couple of you know, the like solid line. The dash line is more like about a small model. So for this two diagram we are trying to compare the the Python server and then the raw server. The Python server is like a the the green dash line and the green you know, the solid line, right? So the dash line is a small model that they are like a the solid line is a larger model,

**[7:25](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=445s)** right? So you can see with the small model and then with the high concurrency raw server it will show like S curve, right? S curve means something is bound, right? Something bound. Like for example like the GPU computing or HBM through like a bandwidth is bound, right? The Python server is showing something like not a a perfect S curve because it's kind of training down, right? So this data will also show you when we have the real data with about the AP. So this is because you know, from data concurrency Python server it's kind of a panic, right? So this this will include the tokenization, which because with Python server, you still can spend a tokenizer with a

**[8:13](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=493s)** different pool which you know, consume different unsafe resource. So the tokenizer tokenizer itself may be a blocker for the CPU resource, right? So yeah. With this diagram, it will show the same model, same pattern, but you can see the doesn't have the tokenization, which means skip tokenization. You need like that means the tokenization is is handled outside of the inference, right? Inference service. And then in this part, you can see the Python server is panic extremely earlier. Right. So it kind of rumbling, but the Rust server is still showing the S curve right? So you know, the the rumbling is because right before the tokenization, it's a it's a a blocker. But now you remove the

**[9:02](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=542s)** tokenization as a blocker, then the you know, the server itself become blocked. So yeah. So this is not finalized yet, but this is we launch on production, which is like a I'm trying to sell idea or propose idea with the community, which put the pre-field code or whatever kind of like to a sale like inference pool or inference sale, whatever you call. We have a sale router to route the cache aware and routing and PD routing to different you know, workers. And outside of the sale, you will have the global router which is doing tokenization, model running, model routing, and you know,

**[9:50](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=590s)** multi-modality pre-processing, right? So the global router we are trying to design as you know, you can you can route to different sale or you can route to external data center if you like. So you know, everything in front of the global router is taxi text out. Everything um like like a like a behind the global router. It's like a you know text like token in, token out. Before it's text in, text out like author is token in, token out. That's the difference. So so okay, that's the good part which is the we test on GM 5.3 on the G GB 300 and then the concurrency we test on different EPs

**[10:38](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=638s)** uh from EP 4 to EP 16. So the cap per rank is the uh you know the concurrency, right? [snorts] So um the you can see from EP 4 to EP 16 16 the concurrency is not a nearly increase like increase because EP 4 the concurrency is capped by the HBM volume and the EP 16 uh the concurrency is capped by the you know CUDA graph, you know something like that. Let's let let's say if we have more uh EP doesn't means uh you act you you um uh get up the over concurrency, right? Because the uh K V cache is battling with the CUDA graph capture, right? So this is for decode, so yeah. So um for the um the EP 14 and uh you

**[11:30](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=690s)** know like you can see the Python and Rust you will show you different you know like T F D, right? So this is we talked about before, right? So this is uh when you have a small model with single uh like GPU or single rank you can mimic the larger model with a wider EP, right? So that's that's part of what we did before so. So [snorts] uh with this test we also optimize how it uh uh how we deployed it. So we [snorts] I just shared how do we uh find all the DP rank and how do we make the router to come to come to connect to different profile and decode something like that. And then, you know, it's client load balancing for the, you know, for the YP.

**[12:18](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=738s)** So, this is what we test actively before with the YP on the GM 5.3. And then this graph is about like a the throughput change. Now this is a proof we mimic like a 99.99% of the hit rate, which means like we only profile like a very small amount of tokens. And then you can see from this will answer whether the EP is wider is better or not. For this model, apparently like a after everything like a, you know, EP 32 the even is kind of wrongly. So we need to, you know, to further optimize it. So this is a kind of EP size depends on the you know, the

**[13:08](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=788s)** the concurrency. So yeah, we just push the decode like a lot of concurrency as possible. So like for this kind of talk or this kind of migration, what are we trying to unblock? So [snorts] and then what kind of issue we we solve, right? So so the we are trying to unblock whether the the EP is wider is better. And then we unblock a lot of issues. For example, the DNS cache issue, the EP size issue, and then kind of other issues like, you know, all of these issues we solved like to just to remove the CPU blockers. So yeah, and then since Lemmy and Cam to like like help me on this project and

**[13:58](https://www.youtube.com/watch?v=sDuQBMwa1bY&t=838s)** then hopefully we can like successfully deliver at the end of this month and or before the end of the year. So yeah. [snorts]
