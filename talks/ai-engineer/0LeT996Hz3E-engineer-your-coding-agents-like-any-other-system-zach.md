---
id: 0LeT996Hz3E
title: "Engineer Your Coding Agents Like Any Other System — Zach Lloyd, Warp"
slug: engineer-your-coding-agents-like-any-other-system-zach
conference: ai-engineer
conference_name: "AI Engineer"
category: "Practitioner AI conferences"
edition: "AI Engineer"
year: 2026
speakers: ["Zach Lloyd"]
channel: "AI Engineer"
duration_min: 19
published_at: 2026-11-20T18:30:06Z
video_id: 0LeT996Hz3E
url: https://www.youtube.com/watch?v=0LeT996Hz3E
youtube_url: https://www.youtube.com/watch?v=0LeT996Hz3E
tags: ["ai", "ai engineer", "ai engineering", "software development", "tech", "startups", "software architecture", "machine learning"]
topics: ["Agents & orchestration", "Coding assistants & agents", "Enterprise adoption & strategy", "Evals, observability & reliability"]
transcript: true
---

# Engineer Your Coding Agents Like Any Other System — Zach Lloyd, Warp

**Zach Lloyd**

`AI Engineer` · `AI Engineer` · `2026` · `19 min`

`#ai` `#ai engineer` `#ai engineering` `#software development` `#tech` `#startups` `#software architecture` `#machine learning`

[Watch the recording](https://www.youtube.com/watch?v=0LeT996Hz3E) · [Conference site](https://www.ai.engineer/)

## Description

Most developers still run coding agents locally and prompt them one at a time, which caps throughput and makes cost, security and governance hard to manage. Zach Lloyd, founder and CEO of Warp and former Google Docs engineering lead, defines a software factory as a code-defined, closed-loop system for continuously measuring and improving cloud coding agents. He walks through the stack: factories as code, recorded agent runs, sandboxed compute, swappable models and harnesses, and orchestration. He demos live team views, online evals, self-improvement through PRs and benchmarks on your own data.

Speaker info:
- https://www.warp.dev

Timestamps:
0:00 - From Google Docs to Warp
0:57 - Most developers still prompt locally
1:42 - Why local agents don't scale
3:12 - What a software factory is not
3:57 - Factories defined as code
4:42 - A continuous closed loop
5:27 - Measure everything
6:57 - The new tools of factory engineering
7:42 - The factory infrastructure stack
10:42 - Demo: factories as code
11:27 - A live view of every agent
12:57 - Throughput, cost and online evals
14:27 - Self-improvement as PRs
15:57 - Benchmarks on your own data
17:27 - Engineer your agents

---

Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
Get tickets → https://ai.engineer/europe/2027

Read the transcript on the official AI Engineer talk page:

---

## Transcript

*3,051 words · source: supa (en, exact timings)*

**[0:01](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1s)** [music] >> All right. Hi everyone. Uh excited to be here and today I'm going to chat about the evolution of software factoring software engineering and how it's becoming factory engineering. So excited to do this. First, a little bit about me. Uh I've been an engineer for a long time. I was a principal engineer at Google. I used to lead engineering on the Google Docs suite. Uh helped scale that product to hundreds of millions of users. I'm currently the founder and CEO of Warp. Uh Warp builds a platform uh for companies to build their own internal software factories. I'm going to show a little bit of that

**[0:48](https://www.youtube.com/watch?v=0LeT996Hz3E&t=48s)** today. Um Warp is also well known for our open source agentic terminal. Has about 65,000 GitHub stars. Uh it's used by almost a million developers. Our mission has always been helping developers ship better software more quickly and it's it's it's cool to evolve what we're doing as the world changes around us. Um this is where I think we're still mostly at. Uh most developers that I talk to, most platform teams um they they're working with individuals who are running their own coding agents locally. Maybe they're running uh multiple of them at a time. Uh it could be through their terminal. It could be through an agentic development environment. Um just show of hands quickly actually. How many people

**[1:35](https://www.youtube.com/watch?v=0LeT996Hz3E&t=95s)** in here are mostly working in this fashion, local multi-threading? Okay, so still still most people but actually not everyone. Um I think that this is going to change and it's starting to change already. Uh the the reasons are there's a few of them. So one is like if you are doing local interactive prompting as your main way of working with coding agents um you're kind limited by you know, human throughput really. Like you cannot automate if every agent needs to be interactively prompted. There's a second reason too that I hear a lot from platform teams and from you know, engineering leaders. This mechanism of like everyone choosing their own local setup, their own models, their own skills, it makes it very hard to

**[2:24](https://www.youtube.com/watch?v=0LeT996Hz3E&t=144s)** actually make sure that you're using these agents efficiently from like a cost perspective and a productivity perspective. And then finally there's like a you know, big security problem and governance problem when everyone is setting up and running their own local agents. And so the thing that is coming I loosely call a software factory that means different things to different people. I would I'm curious for people in this room like how many folks are currently trying to build or building or using their own internal software factories? Show of hands. Guys so I would say that's almost more than the interactive agents at this point. That's super cool. So I'm going to define what I think of as a software factory, but I'll start by saying what I think a software factory

**[3:12](https://www.youtube.com/watch?v=0LeT996Hz3E&t=192s)** is not. I think it's not just a loose set of automations. I don't think of a software factory as a collection of AI teammates. I don't think it's a shared set of skills and MCPs and I also don't think software factories are personal agent swarms. I think these are all useful primitives but they're not the end state that we should be shooting for. And so to me, the way that I define software factory is very specific. And I'll unpack this, but I define it as a code-defined closed loop system for continuously measuring and improving cloud coding agents. That's a mouthful, but let me unpack it. So if you want to build a software factory and really scale it, I believe the first

**[4:01](https://www.youtube.com/watch?v=0LeT996Hz3E&t=241s)** thing you to do is fully encode it in a declarative language. So you need to say, okay, these are all of the coding agents that I want to run. These are how they're triggered. When work comes into this factory, this is the workflow from issue, you know, from triage to spec, whatever your workflow is, you need to specify what MCPs are available, where your agents run. Really as much as you can in a Terraform style declarative uh you know set of code files that define your factory. I'll talk about why this matters in a bit. The second part of it is a continuous closed loop of improvement. And that closed loop can look something like this. This is the typical one. This is just really the SDLC uh where you have ideas that come in from people. Um

**[4:51](https://www.youtube.com/watch?v=0LeT996Hz3E&t=291s)** uh they could come in from automated signals and then your agents do some amount of work um taking that issue through various stages from triage to implementation verification monitoring and so on. The important piece here is really this closed loop concept where the more that your agents run, the more efficient you can make this loop. And I'll talk about how you do that in a second. The third really key aspect if you're building a software factory is that everything needs to be measurable. Um if if you're just going on vibes in terms of how you deploy coding agents, you can't be confident that you're actually um getting the best highest quality outputs the at the best cost. You can't be confident you're maximizing throughput. So you really

**[5:38](https://www.youtube.com/watch?v=0LeT996Hz3E&t=338s)** need a a measurement mindset and measurement capabilities. And so if there's one thing that I'm hoping people walk away from this talk with, it's the idea that the way to work with coding agents and the way to think about them is that there there's a really cool fundamental new engineering problem which is how do you take this magic new primitive that we all have that we've gotten the last year. You have these intelligent agents, and how do you engineer a system around them to use them most effectively? To me, it's not about like growing a garden or following a recipe. We're all engineers. We've spent our careers learning how to solve problems from an engineering mindset. And when you think of coding agents as a

**[6:26](https://www.youtube.com/watch?v=0LeT996Hz3E&t=386s)** new engineering primitive, then you naturally want to you'll you'll naturally start to build a certain way of using them. That's the mindset. So yeah, just to unpack that a bit, so there's continual measurement and continual learning, but there's also a new set of tools. And so when I was learning how to become a better engineer at Google, um you know, I really had to get good at using things like debuggers and profilers and Chrome DevTools and basically there are all of these tools of the trade for building software by hand that maybe are not as important now, but they really separated the the best engineers from the okay engineers. And in the new world of factory engineering, there's a new set of tools

**[7:15](https://www.youtube.com/watch?v=0LeT996Hz3E&t=435s)** that everyone should be trying to to master. And so those are things like evals. It's can you set up self-improvement loops that work? Can you write benchmarks? Can you AB test your factory? And that's a really important skill set and that mastering that skill set is something that I I think of as like factory engineering. Now, that doesn't mean that that's the only kind of engineering you're going to be doing. You're still going to be doing product engineering, meaning you as an engineer should still feel responsible for, you know, does the product you ship actually solve a real user or customer problem? But the best engineers, and I would say like every engineer really is going to need to learn this new tool set of how

**[8:02](https://www.youtube.com/watch?v=0LeT996Hz3E&t=482s)** do you improve the system, not just build the product. And so what does that like? Uh, if you think from first principles about how do you engineer an agentic system, I think you come up with something like this. Doesn't have to be exactly this, but uh, it's kind of an infrastructure stack that uh, that you're going to want to use to engineer your agents. And so, at the bottom of this is what I call factories as code. I talked about this earlier. It's defining all of your coding agent workflows in a in a code format. And the value of that is that you get the ability to branch off it and test different factory configurations. You can roll back. And then, crucially, it opens up the way for self-improvement, which is the ability for coding agents themselves to

**[8:50](https://www.youtube.com/watch?v=0LeT996Hz3E&t=530s)** suggest changes to how your factory works to get that continual loop going. Above that is a layer of data and context. This is also crucial. So, if you are running coding agents at scale in an organization, you really must be recording every everything that those agents are producing. So, all of their conversations, all of their artifacts, the videos that they make, the screenshots. Uh, and the reason for doing that is that's the raw material that you will use to improve the way your factory works over time. On top of that is a compute layer. Um, so you need to have sandboxing. Uh, sandboxing increases security. It makes your factory more repeatable. Your sandboxing should be probably multi-platform. On top of that is the inference layer.

**[9:39](https://www.youtube.com/watch?v=0LeT996Hz3E&t=579s)** The way that I would think about inference and models in a factory is they are a degree of freedom to test. And so, your factory, however you build it, should support multiple models. Um, it should also support multiple coding agents because you know, Claude Code might be better for some things. Codex, Py, Warp. These harnesses all have different properties. You might want to write your own coding agent harness that has some of your organizational context baked in. So, So platform should support that. On top of that, you need an orchestration layer. So this is what actually moves work through the factory. In some ways, the least interesting part, but you need that. And then finally, your factory should be all API and MCP first, so that it can be used not just by

**[10:26](https://www.youtube.com/watch?v=0LeT996Hz3E&t=626s)** uh, you know, people, but can be used by other coding agents. And it can go to where the work is being done. So your factory should integrate into things like Slack, Linear, Jira, GitHub, and so on. I'm going to give a quick demo of what some of these tools look like in the context of Warp factories. But this stuff I'm going to show I think applies also if you're building your own. So let me start here. So the at the foundation, I mentioned earlier, is factories in code. And so I'm going to show some code. It's not going to be that interesting, but if you're familiar with something like Terraform, you will get what's going on here. You basically want a declarative way of saying this is my

**[11:14](https://www.youtube.com/watch?v=0LeT996Hz3E&t=674s)** factory. My factory uh has certain policies, it accesses certain repos, it has certain triggers, it has a sort of blueprint that defines the workflow of work going through it. And then if you zoom out, all of these other things that are part of the factory also have code definitions. The second thing, moving up a layer is um the idea that uh uh sorry, that everything that you do in the factory um should be tracked across your entire team. And so this think of think of what I'm showing here is this is a sort of Google Docs style live view of what every coding agent on Warp's team across all of our

**[12:02](https://www.youtube.com/watch?v=0LeT996Hz3E&t=722s)** engineers are doing at all times. And so I could click in and I could see, okay, I don't know what Maggie is working on, but I know I could look at it. She's implementing Opus 55 on the high plan. She's doing it from Slack. It has this artifact. I could look in and see the actual conversation here. I could see what it's generated. And so I could see this in real time, which is cool. But the really important thing is that you gather all this information so that it can be used for um improving the factory. And so that brings me to the third, you know, the third thing moving up the stack here is once you have all of this information that's being stored centrally, you get the ability very easily uh without doing any like install stuff on everybody's laptop, anything like that, to to understand

**[12:50](https://www.youtube.com/watch?v=0LeT996Hz3E&t=770s)** how these coding agents are working. And you can think of that in terms of like traditional output metrics, like your DORA metrics, like okay, cycle time. But you can also think of that in terms of like how automated am I? Like how many human interactions per PR? What's your throughput? You get um you should be able to see data very clearly here on like what's your cost? Again, surfacing this if you if you don't have this data, you you're kind of flying Uh-oh. Uh you're kind of flying blind. Um so this is really important. And then there's this uh next layer of data, which is also really important that I mentioned earlier, which is the ability to set up online evals that run across all your coding agent sessions. And so what I mean by this, an eval is just

**[13:37](https://www.youtube.com/watch?v=0LeT996Hz3E&t=817s)** like as these coding agent sessions are running and they're recording their output, you want uh the ability to to go back and have another agent look at them and score them on some dimension that might indicate how well they're doing. And to make that more concrete, so it's like we have an eval, a score here that we use that is looking for redundant tests. This is a good example. And so one common failure mode of coding agents is that sometimes they will write tests that are unnecessary. We want to catch that, and that's what this eval does. We want the ability then to see, okay, when it's writing too many tests, why is it doing that? And is there a mechanism that we could change in the factory for improving that? And so again, just to kind of recap

**[14:25](https://www.youtube.com/watch?v=0LeT996Hz3E&t=865s)** here, uh you want a way of recording all the runs. When these runs run, I didn't show this, but all of the runs are you know, you want the a way of specifying um what is the sort of like actual loop that they're running through. You want to be able to see where they are in that loop. As the runs uh work, you want to be able to gather their data. Once you gather their data, you want to be able to set up these online evals. And then these online evals give you a sense of like, okay, where are their opportunities for improvement. Once you have that in place, you can do something that we call self-improvement, which is rather than having humans look at the outputs of these scores, you have agents look at the output. And so the way to think about self-improvement is like it looks at the score output. It says, okay, we saw some

**[15:15](https://www.youtube.com/watch?v=0LeT996Hz3E&t=915s)** number of failed runs. Um let's try to look for patterns in those failures and suggest a possible solution. And then the form that that solution takes is uh as a PR against your factory definition. And so this is like the awesome thing about having your factory defined as code and being able to use coding agents is that you can then have the coding agents diagnose problems with how they're working internally and suggest fixes to them. The final tool that I'm going to point out that I mentioned earlier is the ability to create and run benchmarks. This is also essential. So if you're following discourse online, you'll often see things like, okay, this

**[16:03](https://www.youtube.com/watch?v=0LeT996Hz3E&t=963s)** is the best model, this is the new best skill, this is the best harness. The only way to answer those questions for real is to test on your own data. And so you should have in place some mechanism where you you basically create a benchmark set out of your real data, um and then uh replay those tasks. Oops, I'm on the wrong one here. And replay those tasks against different configurations to see how they would have done if you had varied some model or varied some harness or varied your factory configuration. So just to make this clearer, this is something that looks like what you might get uh when uh a new model drops, like in Sweebench or Terminal Bench.

**[16:53](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1013s)** It's showing the trade-offs of different models here in terms of cost and quality. You want to be in this upper left-hand quadrant, but it's on your own actual data. And you can you can test not just models, but also you want to be able to test, hey, if I got rid of these skills, does my factory perform better or worse? So these are some of the tools. Um and just to return to this big concept, like this has worked well for us. We have managed to use these tools to drastically improve our throughput and lower our cost. We we are just constantly doing this cuz this cost really matters to us where we're getting a performance baseline, we're scoring, we're benchmarking, we're testing, and we're doing factory engineering. And so that brings me back to this last point

**[17:39](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1059s)** that I just want to emphasize again. Engineer your agents. It's a new engineering primitive. We're all engineers. Think about how you can get the most out of them and build the system for that. I think this is very exciting. Um I know there's a lot of like angst around what it means to be an engineer right now. I know we're not writing code, but I'm still using all the engineering skills that I spent my whole career learning. And so to me, it's still a really exciting time. Uh if you're interested in more factories, you can check it out here. Thank you all for coming to the talk.
