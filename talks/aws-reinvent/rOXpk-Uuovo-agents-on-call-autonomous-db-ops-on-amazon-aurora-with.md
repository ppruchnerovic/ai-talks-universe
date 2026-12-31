---
id: rOXpk-Uuovo
title: "Agents on call: Autonomous DB ops on Amazon Aurora with Expedia Group"
slug: agents-on-call-autonomous-db-ops-on-amazon-aurora-with
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 19
published_at: 2026-12-14T10:55:20Z
video_id: rOXpk-Uuovo
url: https://www.youtube.com/watch?v=rOXpk-Uuovo
youtube_url: https://www.youtube.com/watch?v=rOXpk-Uuovo
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "amazon aurora", "amazon devops guru", "amazon ec2", "artificial intelligence", "clara haskovec", "customer enablement", "dat316", "databases", "devops", "devops engineer", "hao nguyen", "it professional", "re:invent 2026", "solution / systems architect"]
topics: ["Agents & orchestration"]
transcript: true
---

# Agents on call: Autonomous DB ops on Amazon Aurora with Expedia Group

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `19 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#amazon aurora` `#amazon devops guru` `#amazon ec2` `#artificial intelligence` `#clara haskovec` `#customer enablement` `#dat316` `#databases` `#devops` `#devops engineer` `#hao nguyen` `#it professional` `#re:invent 2026` `#solution / systems architect`

[Watch the recording](https://www.youtube.com/watch?v=rOXpk-Uuovo) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Expedia Group manages thousands of database instances across hundreds of AWS accounts. When incidents strike at this scale, every second counts. In this session, learn how a customer-driven vision for agentic AI evolved into a joint design partnership for autonomous database operations on Amazon Aurora. Discover how agents diagnose incidents across fleet-scale telemetry and deliver actionable recommendations to engineers. This joint initiative demonstrates how AI agents reduce incident response time and serves as a blueprint for teams seeking to automate database operations at scale. Learn how AWS is building the underlying capabilities to make autonomous operations real.

## Transcript

*2,231 words · source: supa (en, exact timings)*

**[0:02](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=2s)** Well welcome everyone to DAT 316, Agents on Call. Thank you so much for being here this morning. My name is Clara Haskovec, and I am a Strategic Accounts Data Specialist with AWS. I've been working with a lot of customers over the past year who have been exploring how to bring agents into their database operations. Today, I'm joined by Expedia Group, who has been just an amazing partner for us. I'm very excited for you to hear from them today. And so Expedia has been, their operations, they run at a scale that's very large. So they manage thousands of databases and hundreds of AWS accounts. In today's sessions, you're going to learn about

**[0:55](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=55s)** how Expedia built agents to manage and operate databases and how that has changed the game for them. So I am so excited to welcome Hao Nguyen, Senior Director of Storage and Streaming at Expedia Group. With that, please, Hao, over to you. Thank you. Thank you, Clara. Hello, everyone. How are y'all doing? Good. Good. All right. My name is Han Nguyen, and I lead the storage and stream platform at Xperia Group. What we come up with today, first, we talk about the problem at 3 a.m. and what we do to solve it, to answer it. And then, the handoff to the AWS DevOps agent that we designed, and some of the lessons we learned along the way. And finally, the plan that we ship, one harness with swappable agent

**[1:46](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=106s)** that earn autonomy one run at a time. But first, allow me to introduce you to Expedia Group. Our mission is to power global travel for everyone, everywhere. That's Expedia, Hotels.com, and Verbos, the main brands for our travelers, our B2B, and advertising businesses for our partners. More than 3.5 million places to stay, over 200,000 unique activities in more than 70 countries. Underneath all of that are databases. Our team run them to an internal managed database platform, Cerebro. There are a couple of blog posts and case studies on AWS website about Cerebro, so if you want to learn more about it.

**[2:34](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=154s)** Through Cerebro, an engineering team can provision a database cluster in a click, single click, get monitoring, automated backups, 24-7 support, and more, all on AWS. Today, that's about 13,000 database instances across a few hundred accounts on 12 engines from Aurora MySQL, ProgreSQL, DynamoDB to MongoDB, and like the search. One on-call team covers all of it. That's where the story begins. Raise your hand if you have been waking up at 3 a .m., 2 a.m. a page. See, a lot of you. I had two, right? So, we wake up at 3 a.m., oh my God, we got a page. What's now, right? So, again,

**[3:24](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=204s)** for us, one on-call rotation over the whole fleet. It's filled about 500 pages a week. 80% of them are noises, and we are working to reduce the noises. But, when a real page fire, the first 15 minutes other detectives work. Same every time. Every page. That's the work we want an agent to do. Okay? So let's take a look. Let's look deeper into those 15 minutes. We wake up at 3 a .m., right? Sleepy. Minute zero. Which cluster page? Which account? And again, considering our scale, We have to search

**[4:12](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=252s)** across 1,000 instances, hundreds of accounts. Then around minutes 5, now we have to figure out what changed in the last hour or even further, right? So code change, config change, traffic pattern change. We have to correlate by hands across 12 engines and have different, you know, tools as well, right? And then we have to log into different systems to look at the logs. I said the logs, right? Splunk, data log, whatever. Or read telemetry. So it isn't really until minute 15 that's when the real work starts. Diagnostic and fixed. And those minutes are free.

**[5:01](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=301s)** For us, every minute, the database is degraded. So that's a minute with booking loss for us, for our partners, and a bad experience for our travelers, which they will remember next time when you read the book again. So it isn't really about getting a faster fix. It's also about cutting down the time it takes to know what's wrong, the MTGK. right most of that first stress isn't judgment it's about gathering context right and it's the same everything so what we built to solve it oops sorry we go back

**[5:54](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=354s)** So we build our own first responder, right? For a known page, it runs a deterministic fix. So this could be simple. Restart a node. Trigger a failed backup. Clean up this. Right? And then, before close our page, make sure to run a full complete handship health check. For an unknown page, well, now I've got interesting, right? An LLM, an analysis agent, would investigate and post the finding back to the page. On-call engineer, obviously, have access to the page, read the finding, can also chat with the agent, same session, same tool.

**[6:42](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=402s)** It worked. But we also learned a few things. and those things that drive the rest of the talk. First, should a database team manage an agent platform? Debatable right? Nowadays with AI, you can do, right? Debatable. Two, we decided six specialist agents. But in practice, one agent, the other work. So should we just start with one? Three, every new fix is a new code deploy. that's not scalable, right? So remediation has to be data. So before I show you our design,

**[7:31](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=451s)** let's have a quick review of the AWS Depth of Agent. It's a frontier agent that investigates incidents, finds the root cause, and suggests remediation. four of its building blocks matter to us third agent space topology skills memories investigative journal topology critical because again considering our last hit now when agent start an investigation, a new investigation, already knowing which cluster it's based on, which account it lives in,

**[8:23](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=503s)** and dependency. It fit into our, it let us bring our own tool and custom MCP providers with read-only allow list. It fit into our existing workflow. But last but not least it reads native Aurora telemetry directly. Performing inside database inside the RDS event. That's the piece that we designed our hand ops around. Working together with AWS, we designed a full hand ops and two to several version iteration of the design,

**[9:17](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=557s)** for principle that remain two. Fix known problems first, before investigate. Fix what we know, right? Why investigate? Say some token too, right? Right, so agent read only, analyze. Remain agent again, it's data. So new fix should be new role in the registry. Conflict change, we don't have to deploy. Last but not least, again, very important, fail loudly. Agent gets stuck, agent fails, escalates immediately to a human. All right, let's look at how it all works. Data page fires,

**[10:08](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=608s)** go to our first responder, we got three out. known problem we run to our cerebral playbook again this is only path the right path that can change production database for everything else we send it to our harness it's on our standard stack it will pick exactly one agent per page and return the fighting back to the first responder, so it can post or escalate as needed. For now, AV engine except Aurora, we will send our internal agent. For Aurora, we send to AWS DevOps agent.

**[11:01](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=661s)** Both agents can access our internal tools to MCP Gateway. DevOps agent can also read our database or rule our databases to a read-only IAM role, okay? Both agents return the same finding contract, very, very important, and I can talk more about it later. The same finding contract back, okay? Every run, every step will be tracked, recorded, evaluated. it, okay? A finding can only become memory so the agent can be used next time once all on-call engineers raise its usefulness. And we'll talk more about it, too. All the callers that engineer agent can

**[11:52](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=712s)** also access or harness to an analysis API. A to A SDK, different way to do that, right? So that's really, that's a flow of how it works, okay? But what makes this swappable? It's swappable because of what we own, and we intentionally, deliberately make it small. One thin harness on our stack. MCP gateway is that this is the only door to our tools. with read only allow list and the separate agent identity so that we know exactly what

**[12:42](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=762s)** each agent touch and one finding contract. So it doesn't matter which agent, right? Our own agent, a devoper agent or any agent, same finding contract so that AVRCA would be sanitized, it, pose it, evaluate it in the same consistent way. But underneath all of that, one safety rule, again, agent only reads. The verified playbook, it's only the right path. Let's talk about autonomy, memory. So it's like a short but verified model, right? So no agent get autonomy by default. None.

**[13:34](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=814s)** Its incident type will climb the ladder one run at a time and only on the numbers. If we start out in shadow mode, let it run for two three weeks, investigate, both nothing. Next, advice, right? Now it can put labeled as a comment on the page. Then our on-call engineer read, evaluate, raise the finding, right? And it only goes to the next step once 90% of it's useful and no wrong escalation. Next step, recommend. Now it can fix, it can

**[14:25](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=865s)** recommend a fix of a verb, a playbook, and then human-approved in Slack or whatever tool you use. Again, once again, only go to the next step when 90 % of the suggestions are accepted. Still, completely human in the loop. Next, run three, auto run. now it can auto trigger again a verified playbook right and for now it just stay there okay why the next step would be pick your own fix right to be honest you we as of right now we don't want agent to improvise its own fix and roll it out of production at 2 3 in the morning we don't want that right so so So,

**[15:20](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=920s)** one rule really holds it all together, memories it earned, right? A fighting only becomes something the agent can be used again, right? Once on-cause rates are useful, or the outcomes confirm the fighting, right? And no agent, agent cannot write their own memory. Cannot. We have to have evaluation, right? That's the whole evaluation there. They cannot write their own memory. So where does it go next? We are working together with the team, AWS team, to, you know, as more agents get added to

**[16:10](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=970s)** the agent, We will evaluate in the same way. We evaluate the same way, same concept. Today, Aurora, tomorrow could be DynamoDB. So, the same concept, right? So, we will move more engine, more engine, rather, over to the level of engine, right? And again, it should be one config chain in the registry, one row. We also tried to work with the team to close the gap on some of the engine hosted on EC2. We opened up our internal harness. out to other, to internal adoption. Five things to take home. Again, I don't want to repeat myself, but determine the thing first. Okay. Yep. Don't need to investigate if you only know the problem.

**[16:57](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=1017s)** Okay. agent read, agent analyze, that's it, route where its agent is stronger. In this case, after evaluation, again, after evaluation and Aurora on the depth of agent is stronger, we route to that and we evaluate, let's say next week DynamoDB come out, we still have to evaluate, don't route that yet, go through the same process. Own the harness, not the platform. Like I said earlier, should the database team own the agent platform? We don't have to, right? Once we roll everything over to the app of agent, we don't have to. We own the harness. Last but not least, again, measure trust and then clamp.

**[17:46](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=1066s)** Trust but verify it. That's a model that we just go to the ladder. So what changed for us? Well before a page fire, and the first 15 minutes go into fighting the problem. Right? Like I say, spend a lot of time digging around along to a different system. Now, the page arrives with the analysis attached already. It's there. On-con engineer, open up, read. They make the call. save a lot I mean that MTTK very important and also because it's also make the suggestion right on the illumination so it's all together get a rolling faster fix out getting faster fix as well according to MTTK

**[18:38](https://www.youtube.com/watch?v=rOXpk-Uuovo&t=1118s)** so both MTTK and MTTR can reduce significantly so we rolling it out right now with AWS in stage one incident type at a time you know then we advise it on right into shadow mode and to go up the step. And right now, we almost finished the shadow mode at this point. I mean, we have done some advanced POC before, but right now, that's in production at this point. So, that's our journey so far. Determinants take first, agent only read, and church that we own on real page. Okay? Thank you, and please complete the session survey in the app. That's it. Thank you.
