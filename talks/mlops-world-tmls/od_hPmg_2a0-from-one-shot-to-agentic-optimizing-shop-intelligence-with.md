---
id: od_hPmg_2a0
title: "From One-Shot to Agentic: Optimizing Shop Intelligence with DSPy"
slug: from-one-shot-to-agentic-optimizing-shop-intelligence-with
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 29
published_at: 2026-12-28T17:56:56Z
video_id: od_hPmg_2a0
url: https://www.youtube.com/watch?v=od_hPmg_2a0
youtube_url: https://www.youtube.com/watch?v=od_hPmg_2a0
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["Agents & orchestration", "Evals, observability & reliability", "Inference, serving & GPU infra", "Prompting & context engineering"]
transcript: true
---

# From One-Shot to Agentic: Optimizing Shop Intelligence with DSPy

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `29 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=od_hPmg_2a0) · [Conference site](https://mlopsworld.com/)

## Description

Kshetrajna Raghavan, Principal Engineer - Applied ML, Shopify
Mahtab Dhaliwal, Senior Machine Learning Engineer, Shopify

About the Speaker:
Kshetrajna Raghavan is a Principal ML Engineer at Shopify who builds AI systems from initial experiments through evaluation and deployment. His work spans multimodal product understanding, commerce intelligence, retrieval, and agents, with a focus on turning messy, unstructured information into useful products. He works across models, agent architectures, evaluation, and inference infrastructure to improve quality and reduce cost at scale.

Mahtab Dhaliwal is an ML Engineer at Shopify, building agentic pipelines for commerce intelligence and fraud detection. Her work spans prompt optimization, production infrastructure, and evaluation -- focusing on turning experimental AI flows into reliable, scalable systems that support real-world decisions. She is keen on learning the latest and applying it solve problems, building systems that anticipate tomorrow's needs.

Abstract:
Shopify merchants can customize almost every aspect of their storefronts. That flexibility makes even basic questions about a shop’s brands, shipping policies, or return terms difficult to answer consistently at scale. Our first approach sent selected pages to a frontier model in a single prompt. It worked initially, but missing evidence, competing objectives, and inference cost limited its quality and coverage.

This talk traces the redesign of Shop Lens from one-shot extraction to a DSPy ReAct agent, then to three specialized agents for shop profiling, fraud signals, and merchant category codes. I’ll explain how we scoped each agent’s context and tools, reused fetched pages through shared infrastructure, and optimized each agent independently with GEPA.
Because live storefronts change, we built ShopSnap to capture and replay stores at annotation time, enabling reproducible evaluation and separate optimization and held-out datasets. We also separated batch orchestration, CPU-based agent execution, and self-hosted OSS model inference across Flink, Kubernetes, and GPU infrastructure.

In the results shared in my earlier talk, the redesigned system achieved approximately 75× lower inference cost and close to 2× improvement on selected quality metrics compared with the original one-shot approach. Attendees will leave with concrete patterns for task decomposition, evidence access, replay-based evaluation, and model selection—and an understanding of how those architectural choices compound.

## Transcript

*1,763 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=od_hPmg_2a0&t=0s)** This is a tutorial on So, you guys can look at it and you can ask them why is that? The answer to that is Shopify doesn't want to believe. The reason for that is Shopify kind of lets us align that merchant to plan that

**[0:51](https://www.youtube.com/watch?v=od_hPmg_2a0&t=51s)** business. And we kind of get them what I usually call that flexibility. That's why we have that is like we have no opinions on how things should be structured. How Which means And so I remember back in 2021 when Shopify I came in and the very first problem I had to work on was essentially We have no idea what

**[1:57](https://www.youtube.com/watch?v=od_hPmg_2a0&t=117s)** >> So it feels like it feels like >> but that's not

**[5:17](https://www.youtube.com/watch?v=od_hPmg_2a0&t=317s)** quite right. >> I

**[6:05](https://www.youtube.com/watch?v=od_hPmg_2a0&t=365s)** have no idea >> Okay, so I want us to keep these three problems

**[6:59](https://www.youtube.com/watch?v=od_hPmg_2a0&t=419s)** kind of in mind. The first one being garbage in, garbage out.

**[7:49](https://www.youtube.com/watch?v=od_hPmg_2a0&t=469s)** So when we were looking at why this one chatbot was not working, we can trace it down and we can see that it was because we're hacking up the context window here. So we really were overtaxing it. So we were putting too much in, not getting what we wanted. So if we go here. So the first thing as we're kind of seeing how can we provide this, how can we get out of our problem right here. We look at what if we let the LLM pick the pages. And I want us to go back to something that Jason said earlier, is that we like agents make their shots the way they want to begin. So what makes Shopify much more powerful for merchants also makes it more hard for us to get this right from the

**[8:37](https://www.youtube.com/watch?v=od_hPmg_2a0&t=517s)** beginning. So that's where this comes into place. So what if we have an agent, and instead of us choosing, "Hey, go look at all of these pages," part of this agent is... So in these agentic loops here, something that became really powerful is for us here was not only giving the agent a starting point, which would be the home page of the shop, letting the agent decide which page to go next. And it can go back and say, do I have all the information I need to answer the request from me? Or do I need to go look at a few more pages? And it keeps doing that until it has all the information or it has exhausted its navigation budget. So that's where we solve the first problem for us, where we have gotten our agent right there. And now we have this single agent set. And that's what we're

**[9:25](https://www.youtube.com/watch?v=od_hPmg_2a0&t=565s)** going to call V2 here. V1 being our single shot one front GPT, here you go, talk all of this information. And V2 being this agentic loop here that's really doing all the hard work here of figuring out which pages to look at. So that also meant we have to equip it with some tools. So these tools are now not only figuring out which page to go look at, but also crawling tools, navigation tools, and sub tools specifically for the information gathering. So we see we saw some gains here in terms of this. So that kind of tells us we're in the right direction. We're getting ourselves correctly in this problem space. But if we we were feeling that there's something more to do with that, which leads to the second problem that we had in our slide earlier, which was that we were and we're too many things from the same person. So some of these that we've tried to optimize, we

**[10:14](https://www.youtube.com/watch?v=od_hPmg_2a0&t=614s)** see that what makes you really good for detecting one field kind of takes away from the other. So as we we kept running away from this problem in the beginning and hiding from it, but coming face to face, we decided to split that signal into optimal sub agents. Specifically at the time, we started with the risks of the internal process and the different categories of code. And what we found was that what makes you really good at detecting risk signals is something that you don't use for the profiles of the where your aim is to take a look at what the health needs to be. So now what we could do for each of these, we could not only to find them in a kind of, but we can also optimize them. So I could optimize the risk of it to be the suspicious character that's, you know, really looking at it for the red

**[11:02](https://www.youtube.com/watch?v=od_hPmg_2a0&t=662s)** flag because of suspicious character. Uh where it's a profile agent, I can refine it to what the short represents. And then at this point, we realize these are not the only sub agents we can have. So we really signed up the infrastructure to make it very easy for teams to add a new sub agent if they want. So we built this whole pipeline that this all keeps this and makes it easy for people to build. I'm going to come back to how do we know that we keep talking about It's a slightly different from our other ML models just because our target is a moving space here. So what would be here? Let's say you're looking at a

**[11:49](https://www.youtube.com/watch?v=od_hPmg_2a0&t=709s)** return policy and you collect the label and you look at the side yourself and you figure out the return policy. You put it through this pipeline and you see does it get the same return policy? And that's great. A few days later, maybe you make the change in the policy. So it's really A month from now, a year from now, two years from now, what the Right? The longer the time goes on between your acquisition time and when your >> also for some fields it can be a lot faster. So just going and looking at the stack charts, hopefully that always going to take some kind of So that's where we build this tool called stack chart, very creative name. And what we do here is we take stack

**[12:38](https://www.youtube.com/watch?v=od_hPmg_2a0&t=758s)** chart, but I want to be very clear that we do not take screenshots. And the reason for that is because we are looking at screenshots. I navigate through this and that's my pipeline that's to it. So if I only have screenshots, I can go that and I and I'm not going to work my So we actually take the stack chart off all the front end, all the assets, and then we build a second part of it where we can replay all the steps. Then what I can do is I can take my transcript line, point it to the replay version and see if it gets the same. And that just been So what this unlocks for us besides the evaluation is optimization. So we looked

**[13:27](https://www.youtube.com/watch?v=od_hPmg_2a0&t=807s)** into systematic, specifically we used, uh, this is a genetic I believe August 2025 and it's a non-abbreviated evaluation or optimization that instead it looks at. And what we found here, we had many main things experimenting with, you know, the normal micro to optimize for, custom micro to optimize for, adjusting the system prompts within the system. What we found is that now we could all of it to working towards optimizing to a So we have our sub agents, we have our stack chart setup, we invested in labeling some >> So, Adam, we have all of this framework

**[14:24](https://www.youtube.com/watch?v=od_hPmg_2a0&t=864s)** and these are the components inside. What's really interesting is that when we go from our V1 one one-cell approach to V2 the single agent, we do see some improvements and that's that's really constructive, but the best of things actually come from when we move into the small agent setup and we optimize the system. That brings me to what I call the caps on the future that check out as we move into the system here. So you can, you know, you can take your models and tune models, you can refine your tools, you can tune your prompts. All those things are things you should do and we could do them there, but what really helped us improve right here for us was the architecture itself. And the third thing that we didn't talk too much about were the three problems

**[15:11](https://www.youtube.com/watch?v=od_hPmg_2a0&t=911s)** that we've gone over two of, but the first one being garbage in, garbage out. That's so we move kind of a setup like the agents. The second thing here was asking too many things from a single bot. We addressed that by having multiple sub-agents. And the third thing was cost. There isn't too much to say, there was a lot to do to facilitate this, which was that we moved to a robot model that we moved to a multi-agent. Um, and this gives us a lot of power to, you know, do a lot of cool things in the future as well. Um, you know, experiment more, we don't have to worry about costs if you want to move to a small coverage. It's just a function of all several machines and we can control how often these agents are, you know, we can optimize throughput there, all those things there. So, overall, what we added with this assistant is 75% cheaper, near

**[16:01](https://www.youtube.com/watch?v=od_hPmg_2a0&t=961s)** complete coverage, and almost double the quality of our responses. And a very quick note on how we did this, and this is the what I call the the side of things, the more exciting, but this is what makes it possible. So we have a quick bot job scanning And we do some preprocessing before this >> So

**[20:23](https://www.youtube.com/watch?v=od_hPmg_2a0&t=1223s)** >> So which is imagine you walk into a store, let's say you walk

**[21:13](https://www.youtube.com/watch?v=od_hPmg_2a0&t=1273s)** in I could have the conversation with a real human. We wanted to provide that same experience to agents, right? That you have in your agent being able to talk to specific stores and getting specific responses. And obviously everything we just

**[22:11](https://www.youtube.com/watch?v=od_hPmg_2a0&t=1331s)** speaking about >> So uh just >> They also

**[25:22](https://www.youtube.com/watch?v=od_hPmg_2a0&t=1522s)** >> So, you mentioned that the goal of the

**[26:35](https://www.youtube.com/watch?v=od_hPmg_2a0&t=1595s)** >> This kind of together take the example of it. >> So, what are some of the things we did?

**[27:29](https://www.youtube.com/watch?v=od_hPmg_2a0&t=1649s)** One of the things we found, they talk about But that gave us the the really risky red flags or tracks that we see. And let's look at this very Some of the things that we >> this
