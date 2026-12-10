---
id: Q7UwZjEVFWA
title: "CoreWeave Forge: Demo from Fully Connected 2026, with Corey Sanders"
slug: coreweave-forge-demo-from-fully-connected-2026-with-corey
conference: fully-connected-wandb
conference_name: "Fully Connected (Weights & Biases)"
category: "Practitioner AI conferences"
edition: "Weights & Biases"
year: 2026
speakers: []
channel: "CoreWeave"
duration_min: 11
published_at: 2026-10-06T00:24:58Z
video_id: Q7UwZjEVFWA
url: https://www.youtube.com/watch?v=Q7UwZjEVFWA
youtube_url: https://www.youtube.com/watch?v=Q7UwZjEVFWA
tags: []
topics: ["Evals, observability & reliability", "Training, fine-tuning & model building"]
transcript: true
---

# CoreWeave Forge: Demo from Fully Connected 2026, with Corey Sanders

**Speaker not identified**

`Fully Connected (Weights & Biases)` · `Weights & Biases` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=Q7UwZjEVFWA) · [Conference site](https://fullyconnected.com/)

## Description

The complete CoreWeave Forge demo from Fully Connected 2026: Corey Sanders takes a help desk agent through the whole AI loop, uncut.

Start building on CoreWeave Forge: https://www.coreweave.com/forge

What you're watching: Corey's IT help desk agent files tickets, sets a priority, and routes them, and sometimes it gets the priority or the routing wrong. Over eleven minutes he fixes it without leaving Forge: he instruments the app, finds the failing pattern in production, picks a fix with ARIA, trains with serverless reinforcement learning, proves the new version wins, and ships it with its history attached.

Chapters
0:00 The help desk app, and the problem
0:53 Signing in to Forge; ARIA prepares the Agent Lens diff
2:30 Observe: Agent Lens traces, costs, tools, and spans
3:38 Curate: tags and an LLM judge
4:46 Insights finds the pattern: 1.6% of conversations misprioritized
5:26 Improve: ARIA's performance summary
6:32 Would serverless RL work here?
7:14 RL runs in Weights & Biases Models
8:08 Scaling the runs in CoreWeave Sandboxes
8:29 ARIA's report picks the best run
9:01 Evaluate: new model against old, on his own traces
10:14 Lineage: where the new model came from
10:37 Run, observe, curate, improve, evaluate, and run again
11:04 Sign up for CoreWeave Forge

The tools in the demo:
CoreWeave Agent Lens records every step the agent takes in production and groups the conversations that fail the same way, so you start with the cases that matter.
ARIA, our AI Research & Iteration Agent, reads your runs and traces and answers with a plan, from the code change that adds observability to what to try next.
Serverless RL trains the agent against a score with no training cluster to set up and no reward function to hand-write.
CoreWeave Sandboxes give every run an isolated environment, so the RL jobs scale out in parallel.
Weights & Biases Models tracks the runs, and the evaluations compare the new version with the one you run today, on your own traces, before anything ships.
Lineage shows where every model came from, so you can see what changed, why it changed, and whether it actually improved results.

CoreWeave Forge is the development layer where teams run the entire AI loop for models and agents, open to any model, framework, or cloud. It launched at Fully Connected 2026 and it's live today: Forge Free to start, and every new account gets a 30-day Pro trial. https://www.coreweave.com/forge

Why we built it, from Chen Goldberg, EVP of Product and Engineering: https://www.coreweave.com/blog/coreweave-forge-turn-ai-iteration-into-compounding-improvement

Your data. Your stack. Your AI.
#FullyConnected26

## Transcript

*2,407 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=0s)** So Hen took you through run. We've been through observe, curate, improve, and evaluate. Impressive. I got them all. Now it's time to show you the whole thing live. All right. So here I have my app. This is an IT support request app, right? And so it creates tickets. It does the priorization. It does the routing. So let me show you a little bit of what it does. So I type in here. My laptop keeps flickering on and off. Okay? Okay. So, I'm typing that in, sending it to our agent, uh, and it's going to create a ticket number. It's going to send me the pri tell me the prioritization, and it's going to route it accordingly. And so, here you can see ticket number prioritization. Great. So, the app works. That's exciting. But, I've noticed some quality issues. Sometimes it's not doing the right prioritization, and sometimes it's not

**[0:46](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=46s)** doing the right routing. So, I've heard about this magic AI loop, and so I'm going to give it a go. And so, I go in here and I go to forge. Type it properly. forge.core.com. And here you see you can sign up for the account that Hen mentioned earlier, right? And get going. I I actually happen to have an account already. And so the first step here is going into observe. And so to be able to observe, I've got to be able to see all the all the actions that are happening. I got to see all the conversations. And so luckily, I have Arya here to help me. So Arya is our AI research assistant. uh and it is a coding agent that will allow me to do some AI specific work here. And so I will admit I uh set this up ahead of time asking AR to prepare some code changes for me. Uh and so let me kind of click in here and say show me the GitHub

**[1:36](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=96s)** diff for agent lens you prepared. And so what this is doing is it's got my GitHubert in here. It's got access to the code uh that I've written for for this uh help desk. and it's going in and it's going to show me the diff it recommends to bring observability into my app. Uh, okay. And so it's pulling from GitHub directly. And there you can see it's got some actual code that it pumps into uh the experience here. Uh, and uh, and I can actually click on the diff here. And so it opens this up and it'll show me right here in GitHub the diff that it's recommending for me to go add this lens capability to my code. Uh, and so uh, this looks good to me. uh I would do the pull request and submit it, but I've actually done that ahead of time. So now I'm going to go into lens itself. And so you can see I pulled down this menu and you can see all of the

**[2:24](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=144s)** different capabilities we've talked about today, frankly, uh built right here in the forge experience. And so I click on agent lens and this is the observe platform. And so I hop right in and you can see I've got activity, I've got all the conversations that are happening. Uh I can look at cost down here and see how much these models are costing. I can even go down here and look at the tools that are being called and the latency and so on. Now, all of this is being built out of a conversation view. So, every conversation that's being uh that's being used in my uh in my agent pops in here. And so, I'll click on one this one here. And so, you can see it's got two turns, right? So, it's got two interactions here. And so, this first view here is is really geared towards domain experts, PMs. We can go look at this and see what's happening with our agent. But we also have this cool spans

**[3:13](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=193s)** view that shows me every single agent that's uh excuse me, every single tool that's running as part of my agent. And I can understand why it's running and how long they're taking. I can even go into my timeline view and take a look at every single partial second here for what's running and why things are taking long. So it gives me this really nice view to investigate what's happening. Now as I move from observe into more of curate, this is where tags comes in. tags is a way to classify to be able to define different areas of focus in my agent. And so I can ask Arya to create the best tags for me based on what it's seeing from my from my uh traces. I can also go ahead and create my own tag and type in what I want. And this will allow an LLM judge to apply it directly to conversations coming in. So if I click

**[4:02](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=242s)** back on my conversations view, you can sort of see I've got a few down here, right? So this one you see was misouted escalation. that's the problem I'm trying to solve. And so it is finding it, it's tagging it, uh, and it's making it easy to uh, to understand what's happening. I can also do the tagging myself. So this my own curation, a uh, human in the loop moment. No. Okay, next time. Thank you. Thank you. One clap. All right, we're good. Uh, I go here and I say priority. You're so enthralled by the demo. I know you couldn't notice my shirt. Um, and so I click on that and I add it. Uh, and so you can see then I've done that that basically that human in the loop moment. Now, as I mentioned earlier, sometimes it's it's even hard to understand what you should be looking for. It's hard to even know where you're supposed to go. And this is what our insights tab does here. This is actually an agent working

**[4:50](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=290s)** on your conversations to be able to detect problems. And so, if I zoom in here, you can see incorrect policy priority assignment. Again, one of the problems I noticed as potentially being a problem, only 360 traces. So, 1.6% of my conversations are seen this. I would never notice that by just scanning the conversations, but here I can see it. It jumps out of the page for me. Uh, and it allows me to go make those improvements. And so, this is a treasure trove of information of manageable, actionable data for me to go make my changes. Okay. And so, with that clustered information, I can now go in and work on improve. So, I'm going to go back to Arya for that one. And I'm going to ask Arya. Okay, Arya, can you please provide a performance summary of the help desk agents

**[5:39](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=339s)** behavior? And can you include tables and charts? And so what Arya is doing here is it's looking at all that information that I just showed you. It's looking at the conversations. It's looking at the tags that I've created. It's even looking at its own insights to understand what may be happening there. And so you see as it kind of comes up, it's now pulled up a beautiful little view here right in the experience that shows me uh uh different aspects of what's running. So correct action team and priority. So again, the problems I'm looking to solve. It pulls it up uh and it comes down here and it shows all kinds of additional information, strengths, sort of opportunities to improve and so on. And so it gives me a really nice view of what I need to go work on. And so from there, let me say this. Can you please recommend a good postraining strategy? And then I'm going to lead the witness a

**[6:29](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=389s)** little bit because I've heard about RL and I think it's cool. Uh would, uh, serverless RL work here. Okay. And so, uh, you know, again, human in the loop experience. I'm not kind of coming with a blank slate. I think RL probably does help here. Uh, and and sure enough, uh, Arya agrees. So, if I zoom back up to the very beginning of this, you can see yes, serless RL is a good fit and should be the the primary uh uh post-training strategy that I use. And so, that's great. Now, I could take this a step further and if I had a lot more time, I would say, great, Arya, create those RL scripts. Let's get them running. Let's get the information we need. Uh, but because they said I couldn't spend, you know, 30 minutes doing this, uh, they asked me to to just build this ahead of time. And so if I go here into my weights and biases models, which is where I can track these types of runs

**[7:18](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=438s)** and the information coming out of them, I click right into my help desk agent. And so here you can see this is the RL work that's happening. Now, it's important to sort of lay out a little bit what RL's doing. So RL is basically taking this agent that I built uh and it's running a bunch of simulated runs uh with a scoring uh that basically rewards if it gets the right answer and penalizes if it gets the wrong answer. And the goal is that it just gets smarter, right? Every time it rewards, it's like, "Oh, that's cool. Let me do that again." Uh and so this is the progression of what RL is supposed to do. And so you can see with these runs, you can see, you know, many of them show sort of up to the right. That's the scoring function uh getting better. Now to run that you need an isolated environment that's going to be able to run and scale in parallel and be able to use a whole bunch of these agents all at

**[8:06](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=486s)** the same time. And so to do that I've used Coree sandboxes. So here you can see I've got this Yes, someone loves sandboxes. I do too. You see I've got sandboxes here running and it's spinning up these RL jobs. So it's running in parallel. The RL jobs are are are executing and it's putting back my score into the system. Now, this is a little bit tricky to read which one's best and worst. And so, I've asked Arya to create a report for me. So, I can go over here to my report section uh and I will click on this and I will click on the report. And so, this is one again that Arya has created for me to tell me what looks good. And so, if I go just to the very top, you see highest measured quality 2443. Okay. So, now I've got my new model, right? So, I've gone now through the observe and the curate and I've gone through the improve step, right? But I

**[8:54](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=534s)** do want to go do my own evaluation of this. As much as I love Arya, uh I want to go make sure that what I'm looking at is right. And so I go over here into my eval section and I'm going to click each one of those RL runs created an eval for me. And so if I go down here to 2443 and I click on my two before and after just to show you 243 before and after, those are my eval. And I click the simple compare button. This is going to give me a view of the the before and after view. So the red is the new agent which is awesome and the blue is the old agent which was not so awesome. Uh and so you can see here it basically the things I'm looking for the fully correct uh the the priority okay the things I was hoping to improve have popped out here. Now, it is worth noting the latency is a little bit worse. And this is an experience I'm sure we've all had, right? You improve one side and you

**[9:42](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=582s)** end up impacting the other, right? And so, if I zoom in here, it looks like, okay, so it's, you know, the calls are taking maybe a little bit over a second longer for my app, for my experience. That's okay. I'm okay accepting that. I'm going to take the quality uh to perhaps take a hit on the performance because a second is fine. Uh, and so I've now decided this is my new model and I'm ready to bring it back into run. And so I click back on it. I'm going to click into my model. And so if I click over to artifacts and click on the Laura model that was created. What's really cool here, you can see the lineage. So right here you can see the lineage of where this model came from. And so as you build more and more of these models and they improve and expand and grow, you end up having a beautiful tree view that shows you where they came from. And so I click back onto version. Uh and so here I've got my my model URI and I can

**[10:31](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=631s)** copy and paste it. I even have sample code. And so from there, I've been able to now get back to run with the new model. And so I've walked you through run observe curate improve evaluate and back to run. That is the AI loop. Uh, and I've moved now from first agent to best agent until we loop again. So that's the demo. Thanks guys. So as I said, run, observe, curate, improve, evaluate that first agent of S agent. And now you can run it yourself. So sign up for Corey Forge today. You don't have to talk to sales or commit to any infrastructure. Every new account will start with a 30-day pro trial, including credits across every product line you've seen today and in my demo. So start on your own and bring in your

**[11:20](https://www.youtube.com/watch?v=Q7UwZjEVFWA&t=680s)** team and let's get building.
