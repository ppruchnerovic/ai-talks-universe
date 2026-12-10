---
id: U92J5mCDLMc
title: "40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition"
slug: 40x-more-merged-prs-with-2-7x-the-engineers-walden-yan-cpo
conference: ai-engineer
conference_name: "AI Engineer"
category: "Practitioner AI conferences"
edition: "AI Engineer"
year: 2026
speakers: ["Walden Yan"]
channel: "AI Engineer"
duration_min: 14
published_at: 2026-11-18T14:00:01Z
video_id: U92J5mCDLMc
url: https://www.youtube.com/watch?v=U92J5mCDLMc
youtube_url: https://www.youtube.com/watch?v=U92J5mCDLMc
tags: ["ai", "ai engineer", "ai engineering", "software development", "tech", "startups", "software architecture", "machine learning"]
topics: ["AI in the SDLC & engineering orgs", "Inference, serving & GPU infra"]
transcript: true
---

# 40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition

**Walden Yan**

`AI Engineer` · `AI Engineer` · `2026` · `14 min`

`#ai` `#ai engineer` `#ai engineering` `#software development` `#tech` `#startups` `#software architecture` `#machine learning`

[Watch the recording](https://www.youtube.com/watch?v=U92J5mCDLMc) · [Conference site](https://www.ai.engineer/)

## Description

Cognition's merged PRs grew 40x in a year while its engineering team grew 2.7x. Walden Yan explains what changed: self-driving PRs by default, small pods that own everything from bug reports to QA, and a workflow run almost entirely from Slack. He covers running every service locally so agents can test, VMs rebuilt every hour, and agents that optimize the factory itself. Then he shows the next step: giving agents jobs instead of tasks, from tuning inference on new GPUs to an Android app maintained by Devin over 44 days.

Speaker info:
- https://cognition.ai

Timestamps:
0:00 - 40x merged PRs in a year
1:42 - Self-driving by default
2:31 - Small pods with vertical ownership
3:16 - Working entirely from Slack
4:46 - Every service runs locally for agents
6:20 - iPads and cloud-only security
7:05 - Agents that improve the factory
7:50 - Give agents jobs, not tasks
9:24 - Measure everything, let agents optimize
10:09 - Tuning inference on new GPUs
10:54 - An Android app in 44 days
13:13 - Be ambitious

---

Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
Get tickets → https://ai.engineer/europe/2027

Read the transcript on the official AI Engineer talk page:

---

## Transcript

*2,672 words · source: supa (en, exact timings)*

**[0:12](https://www.youtube.com/watch?v=U92J5mCDLMc&t=12s)** Hello everyone. Um it's a pleasure to be here today. Quick introduction. I'm Walden. I'm one of the co-founders and chief product officer at Cognition. We build a AI product called Devin. I want to spend most of my time here today though kind of abstracting a bit away from that and and focusing on what are we doing internally as an engineering team to move way faster. And so the backdrop I would put for all this is this is what our merged PR throughput looks like at Cognition. The start of this is around 12 months ago. So you're looking at about a snapshot of a year. And over this last year, this blue chart here, this 40x is a 40x in the number of merged PRs we are producing on our engineering team. Now you might also notice there's a

**[0:59](https://www.youtube.com/watch?v=U92J5mCDLMc&t=59s)** small black line along the bottom there. It's easy to miss, but that 2.7x that is our engineering head count growth in the same period. So we have been hiring engineers, but each of our engineers is now more than 10x more productive than they were before. And I would dare to say that these PRs are just as high quality, if not higher quality than they were a year ago. And so really the crux of what I want to talk about today is what did we do to unlock this 40x engineering throughput? And there's a lot of things we did from both the code base to the way we structure engineering teams that I think are very practical steps you can take if you want to reproduce the same results. Many of you are probably familiar with the software factory. How many of you guys have heard of software factory? Let's see a raise of hands.

**[1:46](https://www.youtube.com/watch?v=U92J5mCDLMc&t=106s)** Cool. So I'll start with the basics and then I'll work my way up to the more advanced stuff. The basic idea of a software factory is yeah, by default everything should be self-driving. We have PRs that go from initial bug report to final merge and monitoring and maintenance without a single human involved. Often time, human judgment is needed, though, and that's where we have escalations. But by default, our entire development process is just run by Devon from end to end. One of the things this means is that the role of the software engineer has to change quite a bit. Around March of this year, we had this conversation with the engineering team and we said, look, if you are right now just picking off tickets off a linear board and then sending that to an agent and implementing it, you're not going to really be set up for success in the age

**[2:33](https://www.youtube.com/watch?v=U92J5mCDLMc&t=153s)** of AI cuz anything that is described and can be implemented will be able to send to Devon. So really, everyone has to change the way that they're developing. And the way we've enforced this is we've taken our larger teams and we've broken them up into smaller pods. And these smaller pods not only are given swarms of agents to do work for them, they are given more vertical responsibility. So instead, you might have only two or three engineers on a team at a time, but they're responsible for everything beyond the engineering as well. They're responsible for listening to customer bug reports. They're responsible for doing QA testing. They're responsible for doing the PMing and product management and basically every engineer manages their entire own linear board of things to do and they send that to an agent to implement for them. So it's really a fundamental change in the way that our

**[3:21](https://www.youtube.com/watch?v=U92J5mCDLMc&t=201s)** engineers do work. This has been one of the things that we've implemented over the last year and we've been helping a lot of large organizations implement for themselves as well. Another thing I'd really like to highlight is we work from Slack everywhere. So this is an example of what a customer bug report might look like. They send me a video on Slack and we just forward bug reports straight into our internal channel and we tag Devon and say, hey, please fix this. Devon immediately comes up, shows up a PR, but then also sends back a video with the fix and proof. And this makes our lives so much easier because I literally don't have to leave Slack for most of my We've abstracted away all the development to be based on evidence, videos, and just send the proof that the fix is ready right back to the customer

**[4:11](https://www.youtube.com/watch?v=U92J5mCDLMc&t=251s)** without having to open an IDE or even GitHub most of the time. So this is kind of the end goal you want to reach, which is a point where you can do your entire development lifecycle without opening up an IDE or without opening up a single coding agent. But to get to this point, there was a lot of infrastructure we had to change underneath. And so this is the hard part that really every engineering team has to do if they want to get to that point. It's not just you purchase a coding agent, you got to go change the way you build. So before when we tested our applications, we'd be testing them against cloud deployments. We'd have a staging environment, connect to a staging database, connect to live servers, and then we'd have our engineers manually go click through and verify that the flows work end to end. We did a big migration to move every service to be able to run locally with Docker Compose. We've made

**[5:00](https://www.youtube.com/watch?v=U92J5mCDLMc&t=300s)** it so every third-party service we have mocked versions to be able to run locally. And these could all run inside a single virtual machine that every dev in has access to. And every coding agent in our company now does not need to touch any live services at all to test their changes. They In fact, these VMs, we rebuild them every hour at the company. Every hour we pull the latest version of the code, we rebuild the entire codebase from scratch to be able to run very quickly and easily from scratch. Um and if these builds ever fail because your codebase is rapidly changing, uh we also have dev in be the first response there. And they're always immediately fixing these VM snapshots. So every time we spin up an agent from Slack, it goes to a fresh machine on a fresh version of the codebase with the latest updates. Um and by the way, these agents

**[5:49](https://www.youtube.com/watch?v=U92J5mCDLMc&t=349s)** you need to teach them how to test your codebase as well. But the benefit of using cloud coding agents is that they can self-maintain their training loops. So that last section there on testing, dev in will write its own skills for how to test our codebase. The codebase will change over time, so the way you test it will change, but Devon can keep on updating these skills so that test it over and over again. So the end result of this is literally people do not need to open their laptops anymore to test any code changes. In fact, several engineers at Cognition have already moved to using iPads for their development process. By the way, iPads are also more secure. You know, a lot of you see a lot of these hacks recently, a lot of it is because of DevOps and and people leaking keys. Who knows what's on your developer machine? You might have secrets all over the place. Uh when everything is in the cloud with in these controlled VMs, you're actually in a much more secure spot.

**[6:37](https://www.youtube.com/watch?v=U92J5mCDLMc&t=397s)** Um I've shown some basic versions of things you can test. We've also tested advanced multiplayer setups, which is really cool. We've often times when we were developing Devon's ability to join voice and Zoom calls, we actually had Devon when it tests create multiple accounts, have them join the same Zoom call all from within their one VM and send voice memos back and forth to make sure that the functionality is working. So you can do quite advanced setups if you really push the limits of your code base. Um and it actually on top of all of this, you know, you obviously want recursive self-improvement. I think people think about this from the model sense quite a lot. But actually, if you think about it, every single line of code that's being written, every single PR that's being generated, every decision, if you have a cloud agent setup, that's all tracked across your entire code base. So there's no reason

**[7:25](https://www.youtube.com/watch?v=U92J5mCDLMc&t=445s)** why you shouldn't also be able to run agents on top of that, do the data analysis and figure out where are we wasting time, where are we wasting tokens what you know, things can be turned into scripts, what tests can we be adding to improve this process. And so we have a channel where Devon every day posts ideas about, hey, if we change our node setup, we can shave like a minute off of our CI. If we change this lint script, we can like catch 20% more of these bugs before they ever hit AI code review. Um and this is actually been a huge unlock and where you can just set up these systems and the agents will go and optimize your software factory for you. Um this has been really exciting. One of the things that I don't hear people talking about a lot, but I think it's really where things are going next is moving from the world where you're giving tasks to your agents to giving

**[8:13](https://www.youtube.com/watch?v=U92J5mCDLMc&t=493s)** jobs to your agents. And this is a bit of a paradigm shift. You you really have to start treating these things like co-workers. So what is giving a job to an agent look like? Imagine I care about back-end performance. Really this is what the development flow of the future should look like. You should send to your agent, hey, I want to improve P99 latency of my application. Instead of you telling it what to do to do that, it should say, okay, P99 latency, let me add the telemetry to figure out where our P99 latency is today. Let me set up alerts so I can figure out where we need to be in the future. Let me go break down every single task we need to do to be able to move this latency. Let me create DataDog alerts. Let me create weekly reports in Slack and let me send you updates on your phone every day on here's where a P99 latency is and here's how much it's

**[8:59](https://www.youtube.com/watch?v=U92J5mCDLMc&t=539s)** improved. This is fundamentally the type of systems that we encourage all of our engineers to be building at Cognition. We don't even we don't even want you to be prompting your agents most of the time. We want you to just be giving your agent goals that they can work toward over long durations of time. And anything in your company that you think isn't measurable, find a way to measure it. You know, do you care about your application performance? Go measure, you know, the latency of clicks on your application. If your application has a lot of weird layout shifts, go measure the bounding boxes and try to figure out how you can minimize layout shifts across your application. There's obviously P9 9 latency, but there's also things like, you know, onboarding retention. How much of what you guys do as engineers is things you can boil down to a single number or metric? And I encourage you that if you can do that, you should just set up an agent to go optimize that number 24/7.

**[9:49](https://www.youtube.com/watch?v=U92J5mCDLMc&t=589s)** So a great example of this is inference latency. At Cognition, we're lucky to be the first receivers of Nvidia's new class of Vera Rubin GPUs. Kernels were not built for these GPUs when we received them. So we had to from scratch figure out how do we build our own inference stack on top of this this new hardware that's coming out. And agents have allowed us to do this in a way that is much more efficient than before. So, we just tell it, hey, we care about the throughput, our TPM of these GPUs. Go figure out how to push that to its limits. And over the course of what is about, I guess here like a week, um the agent was able to go We We allocated it a permanent set of GPUs to work on. It was able to go find different strategies, test them. Uh the strategies that it found worked best it

**[10:36](https://www.youtube.com/watch?v=U92J5mCDLMc&t=636s)** was sent to a human engineer for final approval. But basically, there's eight or nine different things that were roughly discovered via just giving these agents these high-level goals. And we were able to push uh the throughput on these new Ruben GPUs from what was worse than the new GB 300s to what is now significantly better than the previous class of GB 300 GPUs. Um and again, this is all done by just giving a end goal to your agents. Another example that I like to uh share with folks. We We are a fairly small engineering team. It means we do not have often times the bandwidth to fully staff things that we might want to do like an Android application. But the other day, one of our engineers

**[11:23](https://www.youtube.com/watch?v=U92J5mCDLMc&t=683s)** on our team, Samuel, he had this brilliant idea. Is He said, okay, look, we have a team of people working on building a great iOS application. Can't we just use that as a blueprint for our Android application and tell Devin, hey, go maintain parity with from our iOS application to our Android application end-to-end. And that is exactly what he did. But it wasn't just, hey, one Devin session to go do all this. He said, set up permanent hooks against our codebase to monitor the iOS application. Uh you know, go listen to the Slack channels for user feedback about our applications. And then go recursively improve our application. Go do live QA testing of every detail and making sure it all works. Um sinking these things live has been really cool. Uh and I think the the final results

**[12:11](https://www.youtube.com/watch?v=U92J5mCDLMc&t=731s)** here are actually quite sick. So we really just gave our agent this one high-level prompt, which is, hey, go manage the entire Android application. Um and over the course of 44 days, uh we have a working application which we'll be putting out soon. But as a time lapse, most days there's not a single human message going to this agent working on it. And on those days, you know, it's merging upward of like 40 50 PRs a day. All of this is being live QA tested against the iOS application, pixel for pixel, uh testing whether, you know, escalating only the most important decisions to a human at the end of the day. And most of the time, our engineers

**[12:59](https://www.youtube.com/watch?v=U92J5mCDLMc&t=779s)** don't even need to look open dev and they're just from Slack looking at the recordings that it sends back to them. So in the end, the human is barely doing anything in this loop. This is how many messages the human actually had to send to our agent in this entire process. Um yeah, and it's not a it's not a slop application. Uh this is actually something that we will be going live with very soon. So cool. Uh that's actually all I had. Um I think the end message from all of this is if you set up the loops for your agents correctly, you can do some pretty incredible stuff. So I think really most teams are limited by the amount of ambition they have. So it's time to be

**[13:46](https://www.youtube.com/watch?v=U92J5mCDLMc&t=826s)** ambitious. Thank you.
