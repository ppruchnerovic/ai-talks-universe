---
id: _NBx2NNOuA4
title: "Give Your On-Call Its Own AI Teammate - Swaapnika Motapothula, Chinmay Gandhi & Vlad Tsvang, Meta"
slug: give-your-on-call-its-own-ai-teammate-swaapnika-motapothula
conference: ai-engineer
conference_name: "AI Engineer"
category: "Practitioner AI conferences"
edition: "AI Engineer"
year: 2026
speakers: ["Swaapnika Motapothula"]
channel: "AI Engineer"
duration_min: 16
published_at: 2026-11-10T17:57:20Z
video_id: _NBx2NNOuA4
url: https://www.youtube.com/watch?v=_NBx2NNOuA4
youtube_url: https://www.youtube.com/watch?v=_NBx2NNOuA4
tags: ["AI Engineer", "AI Engineer Code Summit 2026", "CODE26", "Online Talks"]
topics: []
transcript: true
---

# Give Your On-Call Its Own AI Teammate - Swaapnika Motapothula, Chinmay Gandhi & Vlad Tsvang, Meta

**Swaapnika Motapothula**

`AI Engineer` · `AI Engineer` · `2026` · `16 min`

`#AI Engineer` `#AI Engineer Code Summit 2026` `#CODE26` `#Online Talks`

[Watch the recording](https://www.youtube.com/watch?v=_NBx2NNOuA4) · [Conference site](https://www.ai.engineer/)

## Description

Twelve alerts fire at 2 a.m., and a useful assistant can still leave the engineer coordinating every step. Meta's on call team uses that illustrative scenario to explain a different design: one AI teammate per rotation, with shared context, its own identity, persistent memory and explicit limits on what it can do. Swaapnika Motapothula, Chinmay Gandhi and Vlad Tsvang describe a system that connects alerts, tickets, incident history and code changes instead of leaving each automation with its own isolated view. The goal is to bring a human a decision with supporting evidence and a proposed action.

Their autonomy ladder starts with investigation, advances to drafting fixes for approval, and permits selected lower criticality work only when mistakes are cheap to detect and the agent has earned trust on that action. Critical production decisions stay with people, and code changes still go through normal review and continuous integration. The team explains the automation loops for triage, recovery from stuck runs, and shift handoffs, plus how team specific skills and memory carry expertise between engineers. Corrections reopen work and become new evidence, while memory entries can be promoted or retired. The examples show the intended experience rather than a measured time savings result: the speakers explicitly reserve that claim for a rigorous study. Their next steps focus on accepted mitigations, better feedback and earning further autonomy.

Speaker info:
Swaapnika Motapothula, Meta
- https://www.linkedin.com/in/swaapnika-motapothula
Chinmay Gandhi, Meta
- https://www.linkedin.com/in/cvgandhi
Vlad Tsvang, Meta
- https://tsvang.com/

Timestamps:
0:00 - From faster coding to production operations
1:21 - An illustrative 2 a.m. incident
3:18 - One AI teammate per rotation
5:08 - The three levels of autonomy
7:15 - A smaller human decision queue
9:31 - Triage, recovery and handoff automation
11:44 - Shared identity and memory across shifts
13:24 - Feedback, customization and team adoption
14:11 - What changed and what still needs measurement

## Transcript

*2,245 words · source: supa (en, exact timings)*

**[0:01](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=1s)** Hi, I'm Chinmai and with me are Swapnika and Vlad. We're excited to share our journey as well as our learnings around building an AI on call teammate at Meta that now runs real on call rotations everyday and around the clock. We are part of the engineering team that builds the tooling platform and infrastructure for incident response on call experience and mitigations at meta. That space is evolving rapidly with the increase in AI capabilities. AI changed how fast we write code. About 3/4 of new code is now written with AI and more AI generated changes reach production every single day and some of it can cause production failures just like any other core change can.

**[0:51](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=51s)** But on call did not speed up with it. High quality code can pass review and still break in production. And when it does, someone still gets paged at 2 a.m. The bottleneck moved from writing code to operating it in production. And on call is where that operational load lands. So we asked if AI is writing the code, can AI also help operate it? And we think it can. Now, let's quickly run through one of those on call pages with a simplified example. It's 2:00 a.m. and 12 alerts are firing. Same night, it can go two different ways. On the left is how most of us do this today. And notice we already have good AI. First, you sort the alerts by

**[1:40](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=100s)** yourself. Checkout, payments, disk. Which one to pick first? Let's say you pick checkout. Then, you ask your assistant why P99 latency is high. It's genuinely useful. It pulls the metrics and finds the deployment at 149. And when you ask, it reads what changed and checks the runbook. It figured out that the time config was changed to a lower value. And based on the runbook, it suggests to roll back, which is all very helpful. However, if you look at the shape of it, it waited to be asked. You picked every next step. You were the glue between the questions and once it answered, it went dormant. At 239, you know the cause, but the roll

**[2:30](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=150s)** back, the changes, and the follow-ups are still yours. Now, on the right, the same 12 alerts, but an AI teammate started before you woke up. It had already ranked them. Checkouts first, payments merged in as the same cause, and the other 10 handled separately. It read the dashboards, diff the same 149 a.m. config change, and matched two past incidents. You get a hypothesis, a 30-cond way to verify it, and a fix waiting for your review. At 2011, you verified it, and you're back to sleep. That gap is what this talk is about. So why were you the glue?

**[3:22](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=202s)** Every team was bolting automation onto on call, one silo at a time. An alert script for alerts, a triage bot for tickets, a deploy bot for deploys, a fix it agent for incidents. Each one solves its slice, keeps its own context, and forgets it. Now replaying your 2 AM page, the alert script saw P99 latency above 2 seconds. The triage bot saw three tickets saying checkout is slow. The deploy bot knew about a config change at 149 and the incident history had two similar past incidents. Every clue existed, but nothing connected them. So the on call became the glue exactly as we saw on the left side of the

**[4:10](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=250s)** previous slide. Our bet was one AI teammate per rotation instead. One loop across every signal, one team memory that learns every shift, its own identity so it acts as itself and a human gate so you approve instead of operate. But giving one agent all that context and reach raises the stakes. Which is why autonomy has to be earned. Under the hood, the teammate or the AI teammate is the simplest agent. There is model using tools in a loop acting on an environment and reading the feedback. Everything else in this talk is what we built around that loop to make it safe to leave it running. And for that I will

**[5:01](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=301s)** hand over to Swapnikai and Vlad next to get into the actual details of how it works. >> To achieve this we started with an autonomy ladder. Think about how you onboard a new engineer to on call. First the shadow. They investigate and suggest but they don't touch production. Then the pair they write the fix and another engineer approves it. With time they gain knowledge. We give our agent exactly the same ladder. At level one, it investigates and tells you what it found. It changes nothing. At level two, it acts with approval. It drafts the fix, but nothing reaches production until a human approves. At level three, it clears lower criticality work on its own and only interrupts you for what

**[5:50](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=350s)** matters. High criticality work stays with humans. So, what earns the next run? We use a simple test. How costly is a mistake? And how easy is it to catch? So an action climbs only when mistakes are cheap. They're caught by tests, CI or review. And the agent already has a track record on that exact action. That's why the agent can close a noisy alert on its own while a production mitigation still waits for a human. At level one, the investigation is layered and stops at the first confident answer. The agent investigated the issue using the team's memory and runbook. It also shared the root cause analysis, but human had to apply the fix.

**[6:39](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=399s)** At level two, it writes the fix with the root cause and a test plan. It answers reviewer's comments and fixes CI, but nothing reaches production until a human approves. Most drafts don't land and that's fine. Review is the filter. At both levels, the agent does the homework, but you still had to grade every single paper. The help got much better, but the tasks requiring human input didn't get smaller. Level three shrinks the pile. Look at this example. 23 items came in, but only three need you. On the right, the agent handled the long tail noisy alerts, duplicates, routine fixes that

**[7:28](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=448s)** went through normal review and CI. Two more are still being worked. You don't have to drive each one to completion. In the middle is your much smaller decision queue. Each item makes clear what it needs from you with a run this button that has a call to action. And remember our 2 a.m. checkout page that still stays human owned. The agent brings the investigation. The human owns the critical decision. It's the new hire ladder again. Trusted to handle routine work. Ready with the homework when it needs help. Not just less work per item, but fewer items waiting on you. That board is where the work lives. But nobody stares at a board all the time, right? So the agent is also available

**[8:18](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=498s)** across many surfaces like chat and native incident surfaces. At 9 every morning it posts a digest. 23 came in three need you. 18 handled. Each thing that needs you come with a one-click next step. So approving the quota bump takes one tap from your phone. The 18 it handled are summarized not listed. and the two that are still in progress tell you what it's doing about them. And when you want to dig in, you just reply in the thread. As you see on the right here, you open the checkout incident and ask for the evidence. It already has it. Errors start at 8:41, 2 minutes after a config push cut the payment client timeout. The same pattern

**[9:06](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=546s)** as two past incidents. You ask a follow-up, is it only EU? And it answers with a breakdown. It drafts the role back. You approve it right there and errors start recovering. You never opened a dashboard and you never had to explain the context because it was already there. That's what a teammate feels like. A morning handoff a colleague you can ask. Now under the hood of this AI teammate, it's AI automations. The first investigates on every new signal, auto triage classifies it, checks its criticality, and kicks off the right agent. An alert goes to the incident investigator, a task to the team's own agent, a test failure to a coding agent, a lookup to memory, and code search.

**[9:58](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=598s)** The second keeps the system healthy. Unattended automation fails quietly. So on a schedule, it looks for stuck or failed runs, retrace and repairs broken schedules, and it only pages a human if it can't fix it itself. Nothing stalls silently. The third hands off at every shift change and every morning at 9, it summarizes the shift. What needs you with the fix ready and what it handled on its own? Posted to the team chat. Not only in the morning but every urgent issue that needs user attention gets notified in chat with findings and draft fixes. It also tags the next own call in the chat during handoff. But the entire cycle still continues.

**[10:48](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=648s)** And because it belongs to the team, it runs the agents and the skills the team already trusts. That's the slot in the middle. Bring your own agent, add your own skills. If a team already has an agent that has the team's runbooks and the knowledge base, the automations leverage it. Alongside that, it has our own incident investigator and a deep dive coding session. Work comes in from alerts, tickets, incidents, team posts, and chat. The agent itself is generic. What makes it good at an on call rotation is the team's agents skills, memory, and playbook. And every run is logged so anyone on the team can inspect the trajectory or resume the conversation. Now I'm handing off to my teammate Vlad

**[11:39](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=699s)** to talk more on the shared agent. An uncle agent can't belong to just a single person because the uncle itself doesn't. So it belongs to the team. There's one teammate per rotation on one board. Whoever is on call can ask it, correct it, or pick up its work mid investigation. It carries the team's on call expertise, the playbook of lure profiles and past decisions from one shift to the next one, the way a good handoff should. Here's what that looks like. Monday at 2 a.m., Sam is on call and tells it, remember, if checkout times out after a config push, roll back the config first. It saves it to the memory. Three days later, Jordan is on call, hits the exact same alert, and just asks

**[12:28](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=748s)** for a fix. The agent answers with some fix, says where it came from, and has the roll back drafted. Teach it once, the next call gets it, and it accesses the team its own identity owned by the rotation with only the access the team is comfortable granting it. And it learns from every uncle shift. Handoffs, decisions, and corrections all flow into memory. So shift number 30 is better than the shift number one. The same way a new uncle gets better every week. But memory erodess over time. So ours has to earn its place. It retrieves semantically uses what it finds, scores what it actually helped, and promotes or retires entries automatically.

**[13:17](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=797s)** When someone says that was wrong, the item reopens and the correction becomes memory. Three things made this work beyond our team. First, a loop that never stops listening. Every piece of feedback or course correction reopens the item and ultimately gets absorbed into memory. Feedback is an input to the system, not a story read once a quarter. Second, customize instead of forking. Teams bring their own playbooks and skill workflows and it's still the same teammate underneath. Third, what we call one rotation to end. Identity, config, and memory are per team. So add a rotation becomes a setup, not a new project. The agent is generic

**[14:06](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=846s)** while the expertise is owned by the team. So what has changed for the people on call? Well, first their job shifted from driving deep investigations to making key decisions. They start from a hypothesis with linked evidence, not a blank task or dashboard. Second, the load is getting lighter. Early signs of on call load reduction are promising for teams that run it automatic autonomously and we want to measure it rigorously before we put a number on it. And the third, every change that agent writes still meets a human. Fixes land only through normal review and continuous integration. And most drafts don't land. That's the point. Review is the filter. Encle stops being attacks and becomes a

**[14:55](https://www.youtube.com/watch?v=_NBx2NNOuA4&t=895s)** review cue. Here's what we're focusing on next. First, mitigations that get approved, not just drafted. We grade every mitigation that agent proposes and feed the outcome back so it earns its next level instead of being handed it. Second, skills are written from the chat so a team can turn its runbooks into skills without writing any code. And third, measuring the time we give back properly with a rigorous study of call time saved rather than usage counts. And the next rung on the ladder is uh earning medium criticality autonomy with evidence. On that, thank you so much for listening to us and hopefully that was helpful. Bye.
