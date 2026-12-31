---
id: c3Zw3I_aowU
title: "Building a Safe Software Factory — Andrew Finch, Sonar"
slug: building-a-safe-software-factory-andrew-finch-sonar
conference: ai-engineer
conference_name: "AI Engineer"
category: "Practitioner AI conferences"
edition: "AI Engineer"
year: 2026
speakers: ["Andrew Finch"]
channel: "AI Engineer"
duration_min: 15
published_at: 2026-12-10T14:00:23Z
video_id: c3Zw3I_aowU
url: https://www.youtube.com/watch?v=c3Zw3I_aowU
youtube_url: https://www.youtube.com/watch?v=c3Zw3I_aowU
tags: ["ai", "ai engineer", "ai engineering", "software development", "tech", "startups", "software architecture", "machine learning"]
topics: ["AI in the SDLC & engineering orgs"]
transcript: true
---

# Building a Safe Software Factory — Andrew Finch, Sonar

**Andrew Finch**

`AI Engineer` · `AI Engineer` · `2026` · `15 min`

`#ai` `#ai engineer` `#ai engineering` `#software development` `#tech` `#startups` `#software architecture` `#machine learning`

[Watch the recording](https://www.youtube.com/watch?v=c3Zw3I_aowU) · [Conference site](https://www.ai.engineer/)

## Description

Generating more code shifts the bottleneck toward trust. Andrew Finch explains how Sonar approaches a safe software factory through four connected loops: pull request checks, verification after deployment, continuous maintenance and shared knowledge. He shows how AI code review and evidence can guide merge decisions and low risk automation, while engineers stay responsible for risky changes, incidents, architecture and the product intent behind the work.

Speaker info:
- https://www.linkedin.com/in/andrewafinch/
- https://www.sonarsource.com/products/gitar/

Timestamps:
0:00 - Building a safe software factory
0:52 - Automation follows the bottleneck
4:51 - Loop one: pull request checks
7:58 - Gate merges on evidence and risk
9:16 - Loop two: verification after deployment
10:18 - Loop three: continuous maintenance
11:26 - Loop four: shared knowledge
12:41 - Where human engineers still intervene

---

Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
Get tickets → https://ai.engineer/europe/2027

Read the transcript on the official AI Engineer talk page:

---

## Transcript

*2,003 words · source: supa (en, exact timings)*

**[0:01](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=1s)** [music] Uh my name is Andrew and I'm excited to talk to you today about the safe software factory. Uh but first a little bit about me. Uh I am a staff software engineer at Sonar. I work on Guitar which is Sonar's AI code review product. Uh and previously I was at uh Uber working on the driver trip experience and navigation. Uh and then after that I was at a health tech startup called Forward for a little while uh building a sort of an AI enabled primary healthcare system.

**[0:51](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=51s)** [clears throat] Okay, so the software factory. This is like the hottest buzzword in our industry right now. Everyone's talking about software factories. Everyone's trying to build a software factory. And the question is well oh well so first of all um most of you probably know what this is already. Um but if you don't I'll just give a really quick overview. Uh this is sort of the the main software development lifecycle loop uh as it existed before the AI era. So we have uh inputs basically product specs, feature requests, tickets, things like that.

**[1:40](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=100s)** Um we take those into the planning step if they're especially if they're complicated. Uh and then we then we build, then we write the code. Uh and then we um uh put up a PR and that PR gets uh reviewed and it goes through CI and then it eventually Uh and then we deploy that to production. And then users interact with our software and they give us feedback or they find bugs. Um or we we might also get some monitoring or and alerts as well. And then those go back in as more inputs. And the the cycle continues. And so um in the in the era of agentic coding and AI, automation has followed

**[2:30](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=150s)** every bottleneck. So the bottleneck used to be the the coding part, the building. Um now with coding agents, that's been automated. Um and now the bottleneck has sort of shifted over to the that review step. And we're starting to introduce uh AI code review systems for that. Um and then and we're seeing uh AI systems and automation happen really at every step of this now. Uh so we're starting to see AI systems for monitoring, deployments, controlling rollouts, triaging uh triaging, you know, tickets and incidents, planning. And so this this here is the sort of software factory that we're that we're creating.

**[3:21](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=201s)** And and so the question that we all have now is how do we make this factory safe, right? Uh in other words, how can we introduce enough layers of verification into this so that we can trust that the software coming out of it is it works as expected. It's free of bugs, free of security vulnerabilities. Um our CEO uh Tarek said recently, code is abundant, confidence is not. So what I'm going to talk about today is just how we at Sonar have been thinking about uh how to introduce uh confidence uh at at at all sort of all different points within this software factory. And uh

**[4:12](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=252s)** we're approaching this this challenge with a defense in depth approach that comes from adding more loops you might not be surprised to hear. And I'm going to talk about four of them today in particular. So there's the loop one which is the PR checks loop uh loop two uh which is the post deploy verification loop. Loop three uh which is the maintenance loop and loop four which is the knowledge loop and this is kind of a kind of a special loop. Uh so first I'm going to talk about loop one the PR checks loop. So this is the loop that we probably all have in in some form. Uh you put up a PR it goes through some

**[5:00](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=300s)** CI checks it gets a code review nowadays it's probably getting an AI code review as well. Um but we're starting to see a lot more automation being introduced here as well. So we're starting to see agents pushing fixes to respond to the code review comments um and this loop kind of goes around and around until the PR turns green. And there's actually a lot more that we can be doing here um because catching a problem at this point is still cheaper than after it merges into the codebase. Uh so we have a real opportunity here to widen this review past the sort of normal tests and code review that most of us do.

**[5:48](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=348s)** So of course we have AI code review. We can also do static analysis here many of us do that. Uh we could do what's called functional validation. So this is where we can look at uh what the ticket asks for and see if the PR actually addresses those things. Um, we can look at rules that the team may set for coding conventions, uh, see if best practices, things like that, see if the PR is adhering to those. We can look at knowledge. So this can be knowledge accumulated from company documentation, from things that have been learned on past code reviews or past outages. Uh, we could do cross repo checks. So we

**[6:38](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=398s)** could actually look at other repositories and see if anything in in this PR, uh, will break or cause something to break in another repository. Uh, we could do cross PR analysis. So we can look at all the other open PRs as well and see if there's anything, uh, in this PR that conflicts with one of those. We could do security review, check for vulnerabilities secrets dependencies. We could do end-to-end testing. So for example, if this is a web app, we could open up in a browser and and click around and see if it works as expected. Um, and finally we can do risk assessment. So we could sort of, uh, look at this and compute, uh,

**[7:28](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=448s)** the blast radius and sort of categorize this into like low, medium, or high risk. And that can actually help us determine if this is a PR that a human even needs to look at at all. And so all of these things can flow into this the sort of decision, this merge gate, this decision of whether this PR is mergeable. And of course, uh, every time a a fix is pushed, all of these run again, at least in some degree. And and with all of this, it's important to gate the that merge decision not just on the fact that a test ran or that it passed, but on the evidence. So that would be like the actual code review findings, the results of the quality gates, uh any vulnerabilities, um the risk level. So all of that can be

**[8:20](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=500s)** uh basically fed into this merge gate and checked against criteria that the the team can set for what is a mergeable PR. And when you record that evidence uh to the PR, it just makes this uh the merge gate much stronger. And so what we're seeing now uh with teams who do this well uh is that they can actually delegate more and more trusts uh to this type of automation on the PR review. Uh so we're seeing teams begin to turn on not just automatic merge blocking, but uh even auto-approve in some cases for low risk changes and and even auto-merge for certain types of PRs that are that are low risk and approved. And this can just free up a lot of

**[9:09](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=549s)** review bandwidth for human reviewers to review the the more high risk changes. Okay, so now um I'm going to talk about loop two, which is our post-deploy verification loop. Uh so this is I would say very much in its early stages right now. People are experimenting with all kinds of things here. Um but the idea is that once your code is deployed, uh you can have you you can build AI systems to check uh to read like production logs, traces, metrics, and see if your code is actually behaving as you expected to in production. And then from there you can actually um uh we're starting to see things like agentic rollout where agents can decide whether to widen a rollout or roll back,

**[9:59](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=599s)** turn a feature flag off. And you can also do uh AI outage monitoring so you can uh monitor alerts and uh use AI systems to help you uh root cause and fix outages. Okay. Uh so moving on to loop three. Uh so this is what I call the maintenance loop. Uh this is kind of a a parallel loop that runs alongside your main software development uh life cycle loop. And this is where we continuously scan the code base on some schedule. And we check for a lot of the same things that we check for in the PR. We we could do code review, static analysis, security checks, etc. And then we can if we find an issue, we

**[10:47](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=647s)** can open up a remediation PR to address that. And this lets us catch things that we couldn't catch in the PR. So for example, you could imagine um maybe a new rule was introduced after code merged or a new vulnerability was published after code merged. Um or even something like slow drift where you you slowly get duplication or complexity building up that you can't really see on a single PR. Uh you can catch these kinds of things here with these uh with the continuous code base scans. Okay. And so finally we move over to the knowledge loop. And and this is becoming we're seeing this become a very important uh loop

**[11:35](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=695s)** for a lot of companies. Um every company has a lot of knowledge, documentation, product specs, um business decisions, um and the agents do a better job if they have that knowledge, right? So this [clears throat] loop basically collects all that knowledge from different sources as well as things that were learned on prior code reviews and from prior outages. It's curated and then it can be uh fed into all of the other loops, all of these other agents um so they can, uh, do a better job. And for example, this is really powerful with your coding agents because if they

**[12:23](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=743s)** have some of this knowledge, they can probably do a better job the first time, fewer issues, um, and then you'll you'll wind up with basically fewer review laps at the review stage. Okay, so what does this mean for our role as human software engineers in this factory? Uh, you might be asking, okay, so if if we nail all of this, can we just, uh, turn the lights out and run a dark factory? Uh, and I would say probably not, not right now. Uh, I like to say the factory runs dim, not dark. It's still very important for us to intervene in places where our expertise

**[13:11](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=791s)** is is really important. Uh, so that would be things like auditing risky code, um, verifying that evidence, verifying things are actually working as expected, handling exceptions like rollbacks and incidents, uh, reviewing architecture. Agents are not very good at this yet, I would argue. Um, and supplying the why or or helping to build that knowledge that that powers all these agents and all these loops, supplying the product intent, the trade-offs, the business decisions, things like that. And of course, we engineer the factory ourselves, right? We're we're we've sort

**[13:59](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=839s)** of moved into this era where we're we're building the software factory as a whole. So with that, I hope that gave you sort of a framework for how to think about, um, not just how to build your software factory uh but how to build a safe software factory. So, thank you. That's all.
