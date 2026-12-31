---
id: yffk2BdVP0M
title: "The Gateway to the Agentic Enterprise | Amy Yuan, Yusuf Ozuysal | SGLang Summit 2026"
slug: the-gateway-to-the-agentic-enterprise-amy-yuan-yusuf
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Amy Yuan"]
channel: "LMSYS Org Official"
duration_min: 22
published_at: 2026-12-08T00:51:09Z
video_id: yffk2BdVP0M
url: https://www.youtube.com/watch?v=yffk2BdVP0M
youtube_url: https://www.youtube.com/watch?v=yffk2BdVP0M
tags: []
topics: ["Agents & orchestration", "Enterprise adoption & strategy", "Inference, serving & GPU infra"]
transcript: true
---

# The Gateway to the Agentic Enterprise | Amy Yuan, Yusuf Ozuysal | SGLang Summit 2026

**Amy Yuan**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=yffk2BdVP0M) · [Conference site](https://www.lmsys.org/)

## Description

Amy Yuan and Yusuf Ozuysal explain what Snowflake learned when its engineers adopted coding agents. They follow the change from individual experiments to a shared AI gateway, then show how agent traces can reveal what a tool call accomplished, what it cost and where a workflow went wrong.

Chapters
00:00 Snowflake’s experience with coding agents
00:36 What developer productivity measures
03:54 Letting teams experiment
04:48 Learning from early adopters
09:00 Standardizing access through an AI gateway
13:42 Bringing models to governed data
16:56 Treating agent traces as data
18:26 Connecting tool calls to business outcomes

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,956 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=yffk2BdVP0M&t=7s)** Hi, everybody. Welcome to our session. We are Snowflake. Snowflake is AI data and here today we are going to talk about how at Snowflake we build the AI data cloud and how we are building the for ourselves and how we build it for our customers. My name is Amy. I lead the engineering team. My job is how to make engineers at Snowflake productive. And you should introducing My name is his partner as well. Okay. So at Snowflake, how do we think about developer productivity and why that that matter? So developer productivity is really about how do we make our engineers productive. And when engineers are productive for Snowflake, we have 2,000 engineers. If we can make that 100% more productive, that's like hiring another

**[0:57](https://www.youtube.com/watch?v=yffk2BdVP0M&t=57s)** 2,000 engineers. And when engineers are productive, you will increase our as we have seen in the last year. And you will improve our product reliability and make your happier customers as well as happier engineers as well. So to understand how our engineers feel every day in that daily life, So we start this journey the chart that you see here the starting point is January 2024. And you can see in this journey in 18 months is a complete in developer sentiment. When we started, the was 3 to 1. And then 18 months later, from happy to

**[1:45](https://www.youtube.com/watch?v=yffk2BdVP0M&t=105s)** unhappy was 4 to 1. So what led to this drastic and complete transformation is a lot of the groundwork that made it possible. So basically it comes down to three things. One is the build system. We migrated our legacy build system for Java and C++ today. And this has turned out to be a foundation of for the next phase which is the AI transformation as well. So large companies on if they are not on if they are not on today, they are facing really suffering today. The second part is the development So when we started, engineers were using their with some VM for their development. And over time they become very So the transformation is to have a

**[2:36](https://www.youtube.com/watch?v=yffk2BdVP0M&t=156s)** that is And this also has been paving the road for the second phase, the AI transformation as well. Because this this allows us to standardize the When you get a new that's in All the things that you will need the modern is all pre-warmed, pre-cached, and pre-configured to what you needed to be as well. You basically get an environment that is ready to go in less than two minutes. And the third one is about scale CI. With this um with the going up like with everybody in the industry, we had to be So all of this basically made us ready for the next phase of that transformation, which is this. And that is the second

**[3:23](https://www.youtube.com/watch?v=yffk2BdVP0M&t=203s)** part that is the AI transformation. And then in building the AI transformation, we use the product that we built, and we also that inform the product we build for our customers as well. So you can see where we are now, right? 79% of the engineers, they are very productive, they feel very productive, and only um 7% that are still some friction points which we are still working through. So what made all of that possible? So we start with the which is getting So at the beginning of this transformation journey, which is about two years ago, the the starting point, the goal was very simple. We wanted to use AI to understand to write better code, to write more

**[4:10](https://www.youtube.com/watch?v=yffk2BdVP0M&t=250s)** code, and then to do And then at that time, there is no opinion about what is the best. So we really just allowed everyone to know what they want and also we procure all the So and Codex and then also Snowflake as as another And then as far as adoption goes, you know over over several ones, there's a lot of top-down as well as bottom-up. Bottom-up are basically engineers on the ground. They championed the tools um as well as the skills or things that they build themselves. So in in the course of you know, several months, then we got to saturation, which is 95%

**[4:58](https://www.youtube.com/watch?v=yffk2BdVP0M&t=298s)** of engineers and then the are all using AI coding agents. Um so is our job done? Everyone is using AI. So that took us to the second phase of the AI transformation, which is everyone is using AI, but uh have they mastered AI? So this was late last year to also to beginning of this year. This is especially important after OpenAI released because the capability who has took another view. So from looking at the engineers who have quote unquote mastered AI, you can see there is actually a pretty significant and then we distilled that into about 14 that really set them apart from average engineers

**[5:46](https://www.youtube.com/watch?v=yffk2BdVP0M&t=346s)** using AI. Because the difference could be AI is saving them, you know, hours or minutes in their day to actually when AI is doing 80% of their job. And then what we're really trying to get the entire engineering team, about 2,000 people to do is how do we turn all the apprentices into data masters? You know, what are the patterns that really made that possible? And how do we celebrate the champions and make sure everyone understands what they are doing and then codify what they built into standards that everyone can use. So in some of the patterns that we have codified again public speaking is really a goal for people to understand what those patterns are. So these are from earlier this year, um very old, you know, like

**[6:35](https://www.youtube.com/watch?v=yffk2BdVP0M&t=395s)** back in January and February. On the things that we find out, how do you build how do you generate high quality code, right? Write tests. And that help you really understand what it looks like. Other patterns we like, you have so many agents working in parallel and they were creating a big chaos just like you have a lot of So we need to have Again, we have we have the development. Those made it possible to do these things from the beginning. And then we have agent setup. What is the right agent for research, for writing code, for code review? What are the roles that we need to have in the agent team? And then how do we talk to each other? How do you

**[7:25](https://www.youtube.com/watch?v=yffk2BdVP0M&t=445s)** make sure the quality they generate is high and also the efficiency is high as well. And then going further, once you have one agent that's doing a, you know, good or okay job, how can you improve the quality of that output? Then then then that is when we ask people to start thinking about adversarial adversarial research to have or to have just like, you know, engineer a simple second opinion to improve the quality of what your agent will generate as well. But again, we want to sure everything is a golden path. The last two patterns that really makes

**[8:18](https://www.youtube.com/watch?v=yffk2BdVP0M&t=498s)** a difference is for the skill right. How do you make sure it won't be self-improving? It will keep getting better over time. And also the things that make your agent smart is memory. And most about what is happening right now in the last seven days. In the case of of DevOps, right? You want to know what is going on is actually transitive because this incident that's really active. So memory is really key to the agent having that right context. But memory also wants. So how do we build the right tooling and process to make sure the memory is quite accurate and self-improving and then durable as well. So then in the third phase of the AI transformation is when we

**[9:07](https://www.youtube.com/watch?v=yffk2BdVP0M&t=547s)** really think about then how do we rein in all that chaos? How do we go from everyone was trying everything to everyone goes on the golden path, but also we still have AI champions that will keep going forward. They are explorers. They will keep paving the new road ahead of everybody else as well. So one thing that we really try to do is to standardize and also optimize. Standardize means for the common workflows that everyone will do. So it could be writing code, it could be doing research, it could be doing code review, could be testing, it could be troubleshooting. What is that golden path we want everyone to do? Instead of everyone trying to create their own. You know, for example, in the early days

**[9:55](https://www.youtube.com/watch?v=yffk2BdVP0M&t=595s)** when everyone wants to figure out how to do code review, there will be a hundred on skills doing code review from different teams. And then some teams have the agent team set up, some teams want to do security review. But it was still for us to have that consistency, consistent is important to standardize, but also to allow customers, because that each team can also customize for what is relevant for their own team. For different reasons, right? Sometimes the team have different preferences. Sometimes it could be for cost efficiency as well, right? You don't want to have super deep code review for every single PR, especially when the volume has gone up so much over the course of this year. So standardize also allow us to optimize, because you standardize and optimize on one thing, instead of trying

**[10:44](https://www.youtube.com/watch?v=yffk2BdVP0M&t=644s)** to optimize on 100 different things. Because in the end, if we are seeing 10x output, we don't want the cost to be 10x as well. So we as an engineering team, as a central team trying to make our engineers productive, we are also patient zero for the products we build and we sell to our customers as well. Because in the end, our customers a lot of times have the same problems that we're trying to solve ourselves. So one problem that we face and that we build into the product for our customers is the AI gateway. So the AI gateway has the inference point that allows us to use any harness, any provider, and any model, including our self-hosted open weight models as well.

**[11:33](https://www.youtube.com/watch?v=yffk2BdVP0M&t=693s)** And also it has observability because that is super important for us to understand the user journey, to have the traces, to have input output, and also to understand spend, understand where we can optimize. Some of the things we have seen over time, for example in um context logs, um which skills are being used um and when, and how do we reduce how how do we improve our system prompt? And other things like cost governance, with PR going up, with everyone being so productive, having so many parallel workflows, how do we improve our cost efficiency? So that means we build something into the gateway that can have alert, that can borrow, can from caps, have model of that with really really expensive models as well as model

**[12:21](https://www.youtube.com/watch?v=yffk2BdVP0M&t=741s)** and then also have security as well. So in the end the result we see is we see some and some teams that are able to go 30 x faster than before. They are able to achieve an ambition that we that we considered impossible six months ago. And then with the right context and verifiers, we can make sure the agent can generate the right following your And some teams they have built AI teammates that's like the brain of the team, really centralized all the team's information and then be kind of the control tower for everything the team does from generating code to doing everything from uh critical releasing your code, monitoring in production and getting fixes and auto revert and auto fix as well.

**[13:10](https://www.youtube.com/watch?v=yffk2BdVP0M&t=790s)** So one thing we are still trying to figure out is what is the right balance for because all the different code, some are super critical, some are not as critical. Where should we spend time doing that That is something we are still trying to hit the right balance here. So next Yusuf will talk about AI gateway in more detail about the product we are trying to build. >> Thank you, Brooke. My name is Yusuf. I work at Snowflake Engineering. Maybe to get my bearings a little bit, who here has heard of Snowflake? How about Snowflake's project? So maybe I,

**[14:01](https://www.youtube.com/watch?v=yffk2BdVP0M&t=841s)** basically, is... I, I should take some time a little bit to some interaction for... So, Snowflake is essentially a single governed platform where your AI reasons or all your... So the... we are more known for our data and having access to large enterprise systems of like SAP, Salesforce, Workday. We are now adding more governed features on top of this like we have just acquired a company called to release a dedicated governed using their technology. But starting from three years ago, we have started building a new portfolio of

**[14:49](https://www.youtube.com/watch?v=yffk2BdVP0M&t=889s)** products that starts with an inference that gives access to every frontier and without any lock-in and no data movement. So essentially these enterprise, these models they include the frontier models, like they also include the newest frontier and these all run within the enterprise security, which becomes a big, big plus for all the larger enterprises using hosting their data. Another product that we have introduced is our Toku and Work products. Toku is short

**[15:37](https://www.youtube.com/watch?v=yffk2BdVP0M&t=937s)** for and CoWork is our product So you can think of this as our where essentially the agent workers you use to access And the topic of today's talk is which you can think of as the gateway that sits in between your agents and everything they do. So, by everything they do, again I mean both the tools but also the sources of truth, data coming your Jira GitHub and any other

**[16:23](https://www.youtube.com/watch?v=yffk2BdVP0M&t=983s)** software as a service products that you would Then the thing that Cortex brings together is as I mentioned there is an inference endpoint that where you can get access to the latest models. There is a where you can get governed access to many different and then there is a dedicated endpoint for landing your agent traces and I want to double click on what happens after you So the thing that I want to leave you with is now different than two years ago. Your agents are now your most valuable It used to be that we would think of

**[17:10](https://www.youtube.com/watch?v=yffk2BdVP0M&t=1030s)** agents as what accesses data interacts with data. But through the interaction with data now agents are actually acting as the connected tissue between many many different data sources that your company and Even a single trace a single trace could have two calls results that back to the right source of truth that can essentially enrich the value of the But right now all of this valuable data, your agent traces are scattered across harness logs, maybe different vendor dashboards, maybe you have a

**[17:59](https://www.youtube.com/watch?v=yffk2BdVP0M&t=1079s)** eval as a service they're sitting in somewhere there being evaluated by an Maybe you're using different inference providers and you have a bucket for each inference provider. So they are scattered Our thesis is basically we can be the single source of truth where you actually govern all of this valuable agent trace data and makes sense of it. To be able to do this, Snowflake is built from the ground up to be the system of record for many many services. The I guess what's relevant for this problem is your Jira, GitHub data moves into Snowflake and then enterprises will use But they also use Snowflake for service now data and

**[18:47](https://www.youtube.com/watch?v=yffk2BdVP0M&t=1127s)** On top of this, what Cortex AI Gateway provides is is a governed MCD endpoint and then a way to also target all your essentially point all your open telemetry traces through a dedicated endpoint. Once you have done this, the thesis becomes you can actually enrich all the agent traces, all the conversations your agents are having with this with this enterprise data that essentially informs what scores you you should attribute to each and every conversation that they are having. The analogy I would make here make there are two analogies. One is an analogy. Rather than using rubrics only, non-verified you acting like your agent

**[19:35](https://www.youtube.com/watch?v=yffk2BdVP0M&t=1175s)** traces is acting on unverified tasks, you can essentially join much more stronger signals with them and give them much denser score signal Another analogy here is rather than just looking at browser history for like an ads recommendation system, you can actually tie tabs opened, bookmarks opened or what is in in the users shopping cart for example to enrich it. The analogy here is exactly the same. Instead of just having your agent traces and going beyond LLM at the judge, you can essentially join it with much more richer enterprise We are essentially building three use cases on top of this. I'm going to

**[20:23](https://www.youtube.com/watch?v=yffk2BdVP0M&t=1223s)** quickly talk about. And the the first two are the use cases we have building cyber security that benefits to agent traces Here, what I would highlight is for a frontier model for example, the labs would have things that are starting from activation prompts and then going to COT. And then doing analytics on top of multiple multiple terms. And we would start with a system that does this for any any model essentially once we have access to the The second one is a pretty much a feature that allows you to look at

**[21:12](https://www.youtube.com/watch?v=yffk2BdVP0M&t=1272s)** your most different traces. And the last one I would mention is essentially again joining all your information across these traces and get a sense of how you can get return on investment from
