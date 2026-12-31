---
id: 253JHlNRH_s
title: "Agents That Write Megakernels: Multi-Day Campaigns for GPU Performance in SGLang"
slug: agents-that-write-megakernels-multi-day-campaigns-for-gpu
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-08T00:43:07Z
video_id: 253JHlNRH_s
url: https://www.youtube.com/watch?v=253JHlNRH_s
youtube_url: https://www.youtube.com/watch?v=253JHlNRH_s
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra"]
transcript: true
---

# Agents That Write Megakernels: Multi-Day Campaigns for GPU Performance in SGLang

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=253JHlNRH_s) · [Conference site](https://www.lmsys.org/)

## Description

Chengze Fan and Oguz Ulgen describe multi-day experiments in which coding agents fuse an entire model layer into a GPU megakernel. They show how they set performance targets, verify candidate kernels and review the resulting code, then trace the winning and losing changes in an AMD deployment.

Chapters
00:00 A whole model layer in one kernel launch
01:30 Organizing the agent’s experiments
02:48 Setting goals the agent can’t game
05:00 Testing from individual kernels to a served model
06:17 Reviewing a kernel for upstream use
07:44 The AMD case study
09:48 How small changes compound or reverse
11:50 Reading an intra-kernel trace

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*1,728 words · source: supa (en, exact timings)*

**[0:19](https://www.youtube.com/watch?v=253JHlNRH_s&t=19s)** So and then you won't be able to do any So the benefit of is that you can have a single kernel that has a and you're able to get all the operations and previous As the AI models are getting more and more advanced the are also changing. And with the more recent as well as like the more recent the writing kernels have been getting harder and harder by now. And so we started relying on agents to help us implement these more advanced As the

**[1:08](https://www.youtube.com/watch?v=253JHlNRH_s&t=68s)** more advanced agents are also like even though agents are getting improving all the time, they are also struggling to prove to to us that like the code they emit is correct. So now instead of having the difficulty being implementing these optimizations, the difficulty becomes how do you actually trust that your agent did a good job and how like to make sure all your agent is not actually gaslighting you. So the way we like to operate is that we as the owner, you are responsible for setting the goal, you're responsible for setting the parameters and understanding how you what kind of results you want. And then you should create a single orchestrator agent that is in charge of all the other agents. This orchestrator agent doesn't actually perform any response any implementation or any optimizations. This orchestrator agent is in fact a read-only agent. All the

**[1:57](https://www.youtube.com/watch?v=253JHlNRH_s&t=117s)** the only job it has is to actually talk the other implementary agents, to review agents and other um adversarial agents to uh coordinate with each other so that they can implement optimizations. Then comes the optimization lines. Um in these lines, the way we like to have things is that we have multiple agents running different um uh optimizations. Like you can run uh float code, you can run codex, you can run views, spark open, or any other models and try to have the agents configure each other in order to implement the best optimizations. And then you can have your reviewer agents go and discuss with these agents to understand like what optimizations actually out and what optimizations didn't work out. And using this you can have a feedback loop and be able to optimize and create um a more long like a more

**[2:46](https://www.youtube.com/watch?v=253JHlNRH_s&t=166s)** stronger optimizations. The other interesting thing that like that keeps coming up is how agents are very interested in instead of their results. They want to claim that they finished their job, so they tend to uh game the results. The way we deal with this is that we create adversarial review agents that are separate agents from the agents that are implementing the code and uh we let these adversarial review agents actually deny uh lines that have failed to create the results you want. An example of this is that if you ask an agent to improve performance by say 30% this might the agent might not be able to actually get the resultant the generate case. It might optimize a very

**[3:33](https://www.youtube.com/watch?v=253JHlNRH_s&t=213s)** specific case. Say you your kernel takes like many different shapes. It might optimize for a single shape and then vote like declare victory. In this case, adversarial agents are actually really good at understanding that this is a unification and then it repurposes the original agent to the correct goal. The other interesting that we have discovered is actually what I like to call introducing entropy. Um when you ask an agent to implement an optimization, it actually always uh agents are in some sense deterministic. It always tries to implement the same optimizations. So, if you have multiple agents working on the same optimization, then they will actually like not have enough understanding of how to do different ideas. So, we need to use entropy on purpose. So, what do I mean by

**[4:20](https://www.youtube.com/watch?v=253JHlNRH_s&t=260s)** entropy? Instead of saying giving the same prompt to all agents, you can actually create some sort of like a process where each agent has slightly different wording of the same prompt. So, so for example, you might want to improve the and instead of just telling all your agents to improve the memory performance, you can have a slight different flavors on this prompt. And you can even have a separate agent write the different flavors. And this way you're able to explore a much wider variety of topics than just always getting stuck on a single optimization. And then of course a reviewer can go through and understand how all these optimizations work and try to combine them. So, we talked about how do you actually trust the result of the agent. So, there are a few approaches we have

**[5:09](https://www.youtube.com/watch?v=253JHlNRH_s&t=309s)** came up with and then these are like I think becoming more industry standard. So, first thing is that you can do a CPU level SAS comparison of the output PTX and understand how PTX has developed from one optimization to another one. And there are like SAS verifiers or PTX verifiers that are able to understand which one is like how the code has changed and whether the reduction order has is causing any correct decisions or not. Then we can do actually run the code and do a bitwise comparison. Is the optimization I implemented only affecting the part like affecting any any generics or is it only performance optimization? And if your optimization is bit perfect bitwise in the previous version, then you can trust your agent And when in some cases you can actually

**[5:56](https://www.youtube.com/watch?v=253JHlNRH_s&t=356s)** maintain the bitwise especially with like reduction order changes. Different languages do different reduction orders. Sometimes certain reduction orders are better than others. In that case you can rely on a log P based approaches that maybe better comparisons. And then you can go to do the values or even like end-to-end comparisons. So the last thing I want to talk about is how do you go from this agent-integrated kernel to something emergent to your codebase? In most cases we've noticed that when you ask an agent to write a kernel you end up with this massive let's say like slot that is like maybe 10,000 lines long and it's not good to actually merge this code right into your codebase because it will be difficult to maintain and there might be a bunch of unnecessary parts of this agent-generated code.

**[6:43](https://www.youtube.com/watch?v=253JHlNRH_s&t=403s)** So what we'd like to do in this case is that we have smaller agents that distill the work of the original agent and try to create smaller components that are a lot more a lot easier to merge and a lot better easier to understand. So we have some sort of like a large many agent workflow where each agent takes a vote and then ranks which optimizations are the best and doing this allows us to pick the best optimizations using our agent-driven automated system. And now to talk about Spark optimizations. >> Hi, I'm So as a show is how we use the techniques that we used to optimize the

**[7:35](https://www.youtube.com/watch?v=253JHlNRH_s&t=455s)** We use this kind of optimizations using agents from the Let's start with the results. So increased the input speed as fast as fast at access one and even at access 64 we saw 1.3 x >> So mega increased the speed a lot. The good thing is that the numerics for the speed we only change the

**[8:29](https://www.youtube.com/watch?v=253JHlNRH_s&t=509s)** So how did they get there? It's it's basically two phases. The first phase is is a is a very large it is one that speeds the characteristics of the hardware from the from validation ISA about the to the speed and characteristics that could not be seen in the manual from the manufacturer. We launched the we launched the in validator. It is run for over weeks and eventually one in ten survived and eventually And we

**[9:17](https://www.youtube.com/watch?v=253JHlNRH_s&t=557s)** finally picked it the next phase. And in this case we also found that what actually works. So, in small batch, we found that we basically used all of the. For medium batch, and for large batch, we found that. And then we go to to after the. Remember that we, we, we we and not,

**[10:05](https://www.youtube.com/watch?v=253JHlNRH_s&t=605s)** not all of them. Uh actually uh, the medium, the medium, uh, speed up after survived the psychosis, only shift about less than 2 % of the staff. That's 2 % is less than our noise threshold of a and one benchmark. And how we how we And so basically a quarter of them are small uniform to get get a clear rate of the uh AB testing. And we what we did in that we measured from like the whole after we instrumented these of the that means the or benchmark. Uh those those small speed ups organizations also made us in uh another way that uh a snap can become

**[10:55](https://www.youtube.com/watch?v=253JHlNRH_s&t=655s)** can become a loss after the later change. Basically, it took some performance gain when we initially tested, but it come a loss after we had another development because our servers are very sensitive to the how we how we the hardware. And the lesson that we learned from this, uh, period is that we want to make the, uh, benchmark service very clean as we were looking for. Uh the next thing that so we implemented for for the agents to implement the we want the agents to see what actually inside This is an example. So the the bars here uh each bar actually means how much uh warps that the

**[11:42](https://www.youtube.com/watch?v=253JHlNRH_s&t=702s)** that a kernel is using. So at the end but there's 9 milliseconds 9 microseconds stream of only half of the computational limit is capable. And the the source of gain of uh mega kernels that we want to eliminated those streams. Uh this is another this is comes from the same each kernel thesis that I used to understand the mega kernels. Uh If we if we look at If we look at the yellow box here, it basically means that all of the computing units are idle when we when they are waiting for a job. And that's indicated as

**[12:30](https://www.youtube.com/watch?v=253JHlNRH_s&t=750s)** gives a different next can do with the image for the next space for And we can run this in our every night to run continue to find the [music]
