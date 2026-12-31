---
id: 7wl_iDaDnBI
title: "Anya Tchernishov: From AI-Assisted to AI-Native in 12 Months"
slug: anya-tchernishov-from-ai-assisted-to-ai-native-in-12-months
conference: the-ai-conference
conference_name: "The AI Conference"
category: "Practitioner AI conferences"
edition: "The AI Conference"
year: 2026
speakers: ["Anya Tchernishov"]
channel: "The AI Conference™"
duration_min: 10
published_at: 2026-10-07T15:37:33Z
video_id: 7wl_iDaDnBI
url: https://www.youtube.com/watch?v=7wl_iDaDnBI
youtube_url: https://www.youtube.com/watch?v=7wl_iDaDnBI
tags: []
topics: ["AI in the SDLC & engineering orgs", "Agents & orchestration"]
transcript: true
---

# Anya Tchernishov: From AI-Assisted to AI-Native in 12 Months

**Anya Tchernishov**

`The AI Conference` · `The AI Conference` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=7wl_iDaDnBI) · [Conference site](https://aiconference.com/)

## Description

What does it actually take to go all-in on AI as an engineering organization? This session traces monday.com's 12-month journey through three levels of AI engineering: developers pair-programming with AI, builders working in agentic mode, and finally autonomous agents owning complete tasks end-to-end. Anya shares the real metrics behind the shift - from +14% developer throughput at Level 1 to autonomous agents now owning 45% of all merged PRs, with overall output more than doubling. You'll see what this looks like in practice, with agents operating as genuine team members across code review, incident triage, and performance analysis. And you'll hear where monday.com is headed next: optimizing the human-agent team as a single unit.

Video Recorded at The AI Conference. Copyright, The AI Conference, All Rights Reserved

## Transcript

*1,257 words · source: supa-gen (en, exact timings)*

**[0:13](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=13s)** So I'm Anja, I'm from Monday .com and I'm here to talk to you about speed. When AI first started, we kind of expected 10x increase in our speed immediately. Did any of you get 10x speed? We're not new in the field. We have 10 years old codebase. We have over 700 microservices running in production. 650 people contributing code. And more than 3 million users. So, speed and being fast is one of our values in how they come, and traditionally, we always had bigger plans to what we want to build that we could practically execute. Execution was really the bottleneck.

**[1:08](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=68s)** And then AI happened, and it pretty fast became the different way we built software. Taking you back to early 2026, and our annual company... To early 2026, again, our annual company, Kika, we decided to go all in on AI. And for us, first was changing our product from work management to doing the work for you with agents. And the second part was changing the way we work. We realized that to build the best AI workspace, we had to first become AI native ourselves. We had to first become AI -native ourselves. also, honestly, we understood that to stay in front, we have to increase our speed of execution with all the AI stuff going on. So we defined three levels

**[2:03](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=123s)** of AI engineering. First is pair -programming with AI. I work with my AI assistant, her cursor, clone, whatever. I tell it was, we code together inside ID. I tell it what... This is basically how we worked back then in 2026, early 2026. And it got us around 14 % more of monthly merged PRs per developer. This is a pretty good proxy to measuring speed. It's not perfect, but yeah. and the second level we call authentic mode. Now I'm not telling AI what to do, I define the goal, and AI achieves it for me. It means

**[2:54](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=174s)** I can work with skills and I can run multiple agents and complete multiple tasks. It's kind of upgrading me to a multi -threaded creature. This part was hard because engineers don't want to let go of writing every line of code themselves. So we declared a big AI month where all engineers had to write code explicitly only with AI. And it sounds trivial now, but back then we were like, what? So kind of shaking things up like that took us to level two. took us to level 2 and gave us 19 % more of monthly marriage PRs for a developer. But even this had a limit,

**[3:46](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=226s)** because there is a limit to how many tasks I can supervise in parallel as a human. And to break it, we have level 3, which is autonomous agents running on their own, completing tasks end -to -end. And it removes that limit and we stop measuring single really important to understand what's going on in the future. developer And it's really important to understand what's going on in the future, and it's productivity and speed and we move to measuring team speed. And this is how a team at Monday .com looks like today. We have our humans and we have our agents working together. So the agents, they share our context, they share our goals, and they know each other, and they know us. the shared context, the shared goals. Each autonomous agent has an identity

**[4:38](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=278s)** and its own permissions, and it shares our memory and context, and it shows up wherever we work. In our meetings, in Zoom, in GitHub, in Slack, in Maddecom, and whatever tools we're using, our agents are there. So let me show you a few examples of how it looks like. Meet Atlas, our first software engineer. So, let me show you a few examples. Atlas can open a PR for you and complete the task and attack screenshots and videos because verification is so much more important now that coding is faster. Atlas can also review PRs. It has guardrails according to each team. have guardrails according to each team and by now we are at

**[5:27](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=327s)** around 56 % of pull requests merged without any human comment. We're still reviewing the PRs, obviously, but many times agents get it right and close the loop without us. Another example is Spike, our performance analyst. Now, you probably know that performance is hard to track. And I remember... Oh, that's performance. It's hard to check. And I remember multiple mornings of getting up and getting an alert of system load is slow and panicking because we have a gazillion of microservices and microfrontends and you have to go and find where was the change. And Spike can help us with that. You can see a door here, not panicking, just taking Spike, saying system load got slow. Can you check? a full analysis of the

**[6:20](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=380s)** problem, the graph, of when it started, what's the impact, and the agent will go and find a feature flag that causes this, close it, and open a pull request with a fix. It could take days to do it, so it's really, really cool. And maybe last example of a full flow, that's my team's iteration board. and we have our agents here with us on the board. And we have our agents here. You can meet Impilia, she's a software engineer, and I have sent her a task of customers getting the wrong error. So Impilia will first of all look at our logs, she's connected to CoreLogix, and then she will find the root cause and write a test, and open the pull request, We'll be assigning ReviewG,

**[7:13](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=433s)** our reviewer agent, to the pull request. ReviewG then adds some comments, Impilia fixes the comments, still no human, and eventually we deploy and release this fix. This is still done by humans, and Impilia can validate its own working introduction and mark the tasks as done. So, we have over 2 ,000 agents running in production across the organization. I have to say, it was a hard work to make them really valuable, but once you get it right, there's no going back. If you want to know how we build it, you're more than welcome to scan this QR. Unfortunately, I have no time to get into the architecture. And

**[8:04](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=484s)** last thing, let's go with about today's numbers. And, last thing, let's go. We already talked about level 1 of AI -assisted, level 2 of agentic mode, so let's see where autonomous agents brought us. Okay, so we have around 45 % merge pull requests owned by autonomous agents. It means there was no human in the loop, almost half. In addition, we more than doubled the amount of pull requests across our organization. Another surprising result that we didn't expect, we have fewer tickets and our resolution time is faster. So autonomous

**[8:55](https://www.youtube.com/watch?v=7wl_iDaDnBI&t=535s)** agents helped us dramatically increase the speed of execution and the bottleneck now moved upstream to how do I decide what to build to actually make a difference to my customers and downstream how do I measure success and how do I ship all of this our next challenge to maybe reach this 10 X that we wanted is to make the whole team Design, analytics, products, all of them to work with autonomous agents. And let's see where it gets us. All right, so thank you. I hope you enjoyed the session and you can find me in a book.
