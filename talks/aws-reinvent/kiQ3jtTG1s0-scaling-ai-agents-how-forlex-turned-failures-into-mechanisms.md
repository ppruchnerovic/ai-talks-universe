---
id: kiQ3jtTG1s0
title: "Scaling AI agents: How Forlex turned failures into mechanisms"
slug: scaling-ai-agents-how-forlex-turned-failures-into-mechanisms
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 22
published_at: 2026-12-14T12:50:52Z
video_id: kiQ3jtTG1s0
url: https://www.youtube.com/watch?v=kiQ3jtTG1s0
youtube_url: https://www.youtube.com/watch?v=kiQ3jtTG1s0
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "200 – intermediate", "artificial intelligence", "daniel bichuetti", "danilo muniz", "sup207"]
topics: ["Agents & orchestration", "Enterprise adoption & strategy"]
transcript: true
---

# Scaling AI agents: How Forlex turned failures into mechanisms

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `22 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#200 – intermediate` `#artificial intelligence` `#daniel bichuetti` `#danilo muniz` `#sup207`

[Watch the recording](https://www.youtube.com/watch?v=kiQ3jtTG1s0) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Forlex uses production failures to set boundaries for 150+ AI agents operating in regulated workflows. Silent regressions, runaway tail latency, and privilege creep emerged as Forlex scaled its agent fleet. This session covers how Forlex turned each failure into a durable mechanism, covering the guardrails, monitoring, and operational practices that let them scale agents safely in production.

## Transcript

*2,581 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=0s)** I'm Daniel, nice to meet you. I think everyone introduced me one to two times right now. At Fairlix right now, we have about 200,000 lawyers. Being honest, today, 268,000 lawyers and legal teams on top of them using us daily. We have a system called Hive, which is basically a multi-graph agent system that connects 150 agents together, operating in a coordinated way. Each one operates in a specific part of the pipeline on apps. Today, I will try to avoid legal terms. We

**[0:50](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=50s)** will focus on a small example. It's a vendor reveal, just to get an overview of the situation and get it easily understand. Usually, when you have to onboard a new software in your company or on your startup, you've got the vendor package. You need to coordinate this with the policies implemented inside your company. You have to go through legal tem. Sometimes you have to operate with the technical one, compliance, governance, parts of that. We have some specific agents that try to manage all this together. You just get the package, the policy, and the system tries to coordinate it. Basically, what it does, it operates in a way that it

**[1:43](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=103s)** tries to generate a basic overview with a brief, links, source, and a draft follow-up. right now we have a level four agent which doesn't stop in the draft it keeps iterating with the vendor autonomously this is what you called level hive level four it's in past we try to avoid this right now because of there is an understanding of myself that in the legal world we need to always favor reveal. And level four is, like I said, an experiment, a lab, where we try to improve our models. Usually, when you're talking

**[2:31](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=151s)** about reviewing a contract, Hive brings up a lot of agents in parallel, reading source files, company profiles. If you are connected with some ISO requirements, maybe 3701 or our security one SOC, it coordinates this and tries to generate a compound brief with that. This review brief, it already has a level of deepness that usually a common administrative collaborator isn't able to without contacting three four sectors as I mentioned and they start the reviewer just get this result and tries to iterate on top of that and the human

**[3:26](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=206s)** reviewer usually right now I think that the last time that we called with Natura it's a large cosmetic company in Brazil it's a Fortune 500, related to Avon. Basically the time to analyze this kind of work got reduced to less than an hour. Usually it took two days, at least when they had what they called a buffer for that. Basically it means that their legal team was able to handle immediately the requests. I got just a small example of this operation in what we call the assisted mode. It's a level three agent operating in a fast way. A fast way is

**[4:16](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=256s)** every time that it finds something that a legal team or lawyer should intervene, it pause. Right now we have uploaded the documents, onboarded. The system can be connected also with internal vaults that are expanded through whole pipeline. Whoa, that's fast. Right now, the agent in the level three assisted mode generated the brief. It started to find some connections that it needed to make it clear because there was retention periods that is connected with some needs like LGPD, GDPR, and it generated a possible follow-up email to send to the vendor, including attention about we need

**[5:11](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=311s)** to retain something to 30 days. This is legally connected to some compliance document. And after the generation, it basically generated the draft for it. It won't send, because as I mentioned, if you look over there, it's on assisted mode, level three. If it was set up as a level four agent, it would basically send it immediately to the vendor and keep waiting the reply for that. When we started developing this, it's just like a boring pipeline for common users. But there is a part on top of that that when we are operating with

**[6:02](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=362s)** agents, we get scale. We are talking about thousands of lawyers using it. There are companies with more than 8,000 internal users running this daily. Every time they request something, they expect an answer. they need it they need some results and we have implemented the agents what we call a graph each agent is equivalent to what usually you maybe you have read a tool so each agent in the graph operates like a tool connected to other agent, it's not just a simple direct graph, it's a multi -graph with many ads this is the main reason it's It's extremely complicated.

**[6:54](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=414s)** Sometimes we discover that we have some regressions, because the tool generated an output, but it didn't flow through the graph to the end. So to the user, it wasn't just a highly complex multi -graph result that failed to generate the final pipeline. It was a software failing basically to them. The user runs these results overall. They want the visible results, they want the touchable results on top of that. When this happened we started to look over all our pipeline and try to diagnose. We are talking in

**[7:45](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=465s)** about thousands of operations of thousands of users in hundreds of agents. We used CloudWatch to create a lot of alarms through many parts of the system. We created alarms when each of the 150 agents operating, specifically companies around that topics. Basically, it was a highly complex architecture, but CloudWatch made it easy for us, especially with the alarm features that we have set up. So we could react like in seconds to any issue with any client. There was a problem too that we face. There was, we use WebSockets. Everyone loves

**[8:36](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=516s)** WebSockets because it seems so real time. When you're trying to develop something, especially Me, I love when a tool, a software, returns me in almost real time. It feels so human, the interaction. But WebSocket has... In Brazil, our internet connection, it's not so good. Indeed, it's really bad in some areas, especially in northeast, north, which are not well -developed at southeast and center. And the connection started dropping and reconnecting, and the pipeline, the agent pipeline, in the part that it returned the results to the user, it failed. And this triggered the agent system with the alarms that we introduced to redo

**[9:29](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=569s)** the whole operation. So this basically started a pattern in our system that sometimes a single request couldn't fulfill in the time that we waited for. It started a new one, and this was cascading over and over again. There was a specific case that I monitored it personally, where 64 of 68 state loads failed sequentially. Actually, it was a huge case. It was connected to a famous case law in Brazil, and it failed almost all attempts to process it because it was like, when I was reading the results, more than 500 megabytes of data was being exchanged in WebSockets.

**[10:21](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=621s)** For the ones who know WebSockets, this is an absurd, and we can't expect a fast result With that, we introduced a simple method on top of that, because our platform could call our agent system directly. When I mentioned two, imagine this two being an agent there. We implemented some limits for each iteration. It was a simple solution for that. Basically, what we did, when you implementations, you have what you call two call limits and we introduced some two call limits and the hard part was that as this was a graph and not direct graph how do you limit this? It was tough to get it but we did it and we

**[11:16](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=676s)** refactored the whole pipeline, changed the delegation system for it and And at this moment, we discovered a bug that was never used. I would say, thanks to God for that, because there was an issue in the scope delegation that when we fixed it, the order, we discovered that when we were operating with a lot of companies internally, we signed the operations. We used basically some keys, a symmetric case for that. And at that time, we didn't use symmetric keys for that. And I discovered that someone, we are a small team, eight

**[12:05](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=725s)** people, just trying to be fast. We scaled from two years from our company with zero ARR to, right now, $56 million ARR. and still keep eight people in the team. So we are fast as ****. And this has a lot of issues that come too. Someone introduced a bug in the system that when the dedicated key wasn't present, the system fell back to a shared key that was stored in our test environment. And somehow it got published to the prod environment. So basically, any company could access, could force. There was a specific way to force in the web

**[12:58](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=778s)** interface the failure in the dedicated key because the company was allowed to introduce this key. And it was there. We fixed it on that day. basically changing how we implemented it. But I think that this one was one lesson that for me, as I'm really connected to the security space, I didn't know how I did, how this went through the process. It was a full mistake. Thanks to God nobody used it. But every time you try to scope delegate in your work in agent operations, specifically scale, be sure to

**[13:51](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=831s)** fully isolate the environments, not just try to use. I have seen this partner in a lot of open source projects, use workspace with folders as separations of scope. Folders, using folders with different key spaces. File systems weren't made to scope an agent operation. This is a basic architecture. It's really simple, the way that it was implemented. basically trying to show what we are using in AWS right now to operate the agents. In the browser it's connected to the load balancer that connects to our Fargate. We love Fargate because it can scale

**[14:42](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=882s)** really fast and as a small team we don't want to lead basically to handle infra in a so deep level so we use Fargate for the APIs and agents right now. The AKS and EC2 is where our GPUs operate. Basically, it's where our models that we train, our SLMs, but I speak a bit more in some moments, are running. We use Aurora as a state. I restore basically the state of the agents with PG vector on top of that. S3 is where we store the documents, files, huge files, because you shouldn't store huge binaries or huge tests in Aurora. Never do this, you won't be able to handle this in the scale.

**[15:35](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=935s)** CloudWatch is what we called our savior. Not only to logs, but with alarms, as I mentioned, release signals. We keep monitoring every part of our pipeline with CloudWatch. Even our CI CD has CloudWatch connected to it, so we can monitor and handle and document before we release our product new ways of that. I'd say that after we started to monitor those errors that I mentioned, And these were all three discovered in basically, I think that less than 24 hours. One went to another and to the other. And

**[16:25](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=985s)** basically, we started with two-day window monitoring on top of that. On the first day, after the first attempt to investigate it, we had 20 case occurring on that. After the fix in another 24 window, we had zero case of this happening. The results came through CloudWatch. The two calls, as I mentioned, which are basically what a... There are two calls here to try to make it simpler, but two calls here concern about agent delegation. It's an agent being delegated the work of another one. And we have limited it to one direct in that moment. And the two next were

**[17:16](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=1036s)** blocked during a specific window. So it would avoid basically what we call a storm of retries that are connected to those issues in the WebSocket propagation. The delegation feature that we made, basically it solved the problem it was a security issue in the platform that has been for like four months in the code and nobody ever notes it this helped us also implement a new pattern internally that right now we are using agents to review all our codes constantly daily, it's like each four hours we have agents going through our code base and running security investigations,

**[18:07](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=1087s)** not only on deployed code, but also on branch. Any branch in our repo is analyzed almost real time today. One of the main points that we got when we moved to AWS, this is connected to our case stud that we have published in the past, is that when we moved to AWS, we deployed our models in AKS EC2 using the P6 instance, Thanks to Alvaro, we have been one of the first startups in Latin to use the B200s, the BlackBowse. And we implemented a lot of optimizations in the PTX kernel, in the GPU and some others. This allowed us to reduce our time to first token in 67%. So, okay, when we got it, we reduced in 40% our

**[18:58](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=1138s)** operational cost, including any time our team used for it. Our answer, I think that this is really, really connected to our mojo, I would say. We have a really low hallucination rate. Right now, the model directly hallucinating two to eight percent, which can be compared with the artificial analysis in science table in the right, which hallucinates in similar cases from much higher values. After the Hive filter, in the Hive, we have some agents from that 150 ones that operate to minimize any hallucination case. There are almost 10 of them operating in a coordinated way, so we get to 0 .7%. This is our flagship number internally and the

**[19:50](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=1190s)** reason why we have one government using us today. I would say that every time we need to check something, release a new thing right now, Now, what we are doing is reading all the logs and trying to discover what's the expected output that it should come with. When we are analyzing everything, anything, when we are looking at our product, if you are looking into your startup product, try to get it what the user really expect in the end. Try to find signals to avoid storing the user data. We don't store it in the logs, but get these logs with the signals and try to, every time, keep a real-time cross -check of this data so you can auto-improve your system

**[20:42](https://www.youtube.com/watch?v=kiQ3jtTG1s0&t=1242s)** without reading all internal data from your users. I would say that this is a bear resume. What we try to do is we try to think as the user right now what the user expects, what the user wants as an answer, basically what's the output that it wants, the time that it wants for that output, what it expects for that. And we walk backwards. This is an AWS pattern. It's walking backwards. And we are trying to do this when you're focused on the product side right now. Sorry about being a bit late about the presentation. I started talking about some technical stuff that I shouldn't, but thank you.
