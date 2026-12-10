---
id: L7hEflQAQeg
title: "Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath"
slug: your-automation-is-overthinking-it-chibi-vikram-kevin
conference: ai-engineer
conference_name: "AI Engineer"
category: "Practitioner AI conferences"
edition: "AI Engineer"
year: 2026
speakers: ["Chibi Vikram", "Kevin Bernstein"]
channel: "AI Engineer"
duration_min: 16
published_at: 2026-12-02T14:00:24Z
video_id: L7hEflQAQeg
url: https://www.youtube.com/watch?v=L7hEflQAQeg
youtube_url: https://www.youtube.com/watch?v=L7hEflQAQeg
tags: ["ai", "ai engineer", "ai engineering", "software development", "tech", "startups", "software architecture", "machine learning"]
topics: []
transcript: true
---

# Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath

**Chibi Vikram, Kevin Bernstein**

`AI Engineer` · `AI Engineer` · `2026` · `16 min`

`#ai` `#ai engineer` `#ai engineering` `#software development` `#tech` `#startups` `#software architecture` `#machine learning`

[Watch the recording](https://www.youtube.com/watch?v=L7hEflQAQeg) · [Conference site](https://www.ai.engineer/)

## Description

Not every step in an automation needs a general purpose LLM. Chibi Vikram and Kevin Bernstein show how UiPath combines deterministic workflows, fast Jev decisions and deeper agent reasoning in Maestro Flow. A live fraud investigation leads into experiments with tournament reranking and email classification, illustrating how evaluation driven search can uncover useful architectures and concentrate expensive reasoning where it adds value.

Speaker info:
Chibi Vikram:
- https://www.linkedin.com/in/chibivikram/
Kevin Bernstein:
- https://www.linkedin.com/in/kevin-bernstein-685b863/
Resources:
- https://www.uipath.com/product/maestro/flow

Timestamps:
0:00 - Introduction
1:16 - Deterministic automation and focused decisions
3:10 - System 1 and System 2 in Maestro Flow
4:07 - Live account fraud investigation
7:42 - Reranking and hill climbing
10:14 - Tournament reranking
11:54 - Email classification and routing
15:08 - Try Maestro Flow

## Transcript

*2,865 words · source: supa (en, exact timings)*

**[0:01](https://www.youtube.com/watch?v=L7hEflQAQeg&t=1s)** [music] Hello everyone. Um my name is Si and uh I'm joined on stage by Kevin. Uh we're here to talk about how we believe that your automations are overthinking it. So um tell us a little bit about ourselves. We are from a company called UiPath. Uh we have been doing automation for the last 20 years. Uh we have been doing uh RPA before and uh we service more than 10,000 organizations around the around the world. Um and we build uh an agentic process orchestration layer which basically brings agents, robots and people together to interact with each

**[0:50](https://www.youtube.com/watch?v=L7hEflQAQeg&t=50s)** other and uh build extremely scalable uh automations that run for days and weeks. So we were inspired by this particular slide that you're seeing right now and you saw today today before us as well. Uh when uh Diego presented it 3 months ago the same slide uh it resonated really well with us because this is how we see automation as well. So the traditional software was is basically RPA. It's just robotic process automation. If else just execute some task and then keeps going. The control flow is deterministic just keeps going. And then when the LLMs came out, uh we all raced to go and build the just in time software where we have this one agent. We give it a bunch of tools. We

**[1:37](https://www.youtube.com/watch?v=L7hEflQAQeg&t=97s)** give it a task and ask it to finish and then we were seeing good results, bad results and then we added evaluations to slowly build the results up. And then finally we landed on asentic process orchestration which kind of weaves in this cognitive decision through a logical uh decision layer. So you have deterministic calls and clear cognitive decision points where you would use an LLM to control the control flow rather than leaving it all in the hands of an agent. So at this time we we saw where Je would fit in and when uh Diego was talking about Je we were really excited because we saw Je fit in in a very particular niche area. So uh here we see that Jev is a very powerful tool as

**[2:28](https://www.youtube.com/watch?v=L7hEflQAQeg&t=148s)** Diego was saying is a foundational tool that we would be able to integrate into all automation. uh and it fit right in between a deterministic case and an agent case. So, Jev is extremely fast and most of you guys would have tried it and we were surprised by how fast and how parallel we could make it work and uh and how intelligent it was. So, we were able to benchmark it around how good it was compared to an LLM and was pretty good uh not as a full LM but it was pretty good at in terms of intelligence as well. So it falls in between and uh there are so many ways we could use gel and uh I want to hand it off to Kevin to take you uh take you guys through a scenario where uh we use J in uh UiPath MRO flow. >> Yeah, thank you.

**[3:14](https://www.youtube.com/watch?v=L7hEflQAQeg&t=194s)** >> Thanks JB. Um so hi everybody. Uh today I want to actually walk us through a little bit about what UiPath is building with UiPath Maestro Flow and talk through a little bit of how we would go through and coordinate humans, robots, and agents all together inside of one canvas. Uh what we're going to walk through today is essentially um you know essentially a flow that will demonstrate how we kind of weave all these things together. And the way that we're approaching this is that we're going to end up having system one agents which are going to be able to make quick intelligence happen within our process. Think about things like, hey, is this transaction fraud or not? Um, additionally, we'll have um system 2 agents running where we're going to have more of a methodical deeper investigation that's going on where agents are going off and calling tools. And we'll see kind of this pattern these

**[4:03](https://www.youtube.com/watch?v=L7hEflQAQeg&t=243s)** patterns start to emerge where we're able to hand off from one to the next. And so with that, I'll I'll jump into an actual demo where we're going to demonstrate a account fraud uh scenario. And so our demo starts here with uh effectively a transaction coming in for $48,000. And this wasn't something that we were expecting. And so uh as I'm reviewing my bank portal here, I'm going to go ahead and report this as a fraudulent transaction. And so now this would end up smitting it off into our UiPath Maestro flow where this would act as essentially the trigger for this endto-end workflow to to go off and start processing. What we're looking at is a collection of various different nodes that are each going to kind of uh be orchestrated from the left side of the canvas over to the right. And we're going to use uh essentially a

**[4:51](https://www.youtube.com/watch?v=L7hEflQAQeg&t=291s)** combination of system one and system two models to actually process this uh and do analysis of this is fraud or not. And so the first thing that actually takes place is we're going to go through and get account activity. We're going to send this off to Jev to basically pull 60 transactions from the most recent uh credit card purchases that were made and analyze each one of those individually whether or not these are fraud. And this is happening in real time where Jev's able to process these transactions and ask that question of hey is this fraud or not within fractions of a second. Now, we found that there's about four transactions that recently appeared that it thinks are fraud. Now, in parallel to that, we're able to kick off another part of our flow, which is doing more of a semantic analysis on the entire account. We're looking at that one transaction that came in for $48,000,

**[5:39](https://www.youtube.com/watch?v=L7hEflQAQeg&t=339s)** which was flagged. And we're asking a question to Jev is, hey, is there enough information here for us to determine whether or not this is actually fraud? And just as we heard Diago talk about this earlier where you have these new kind of paradigms and logic come up, we ended up uh finding from this that there's uh a scoring that took place and we needed more information. Um we're asking the question, do we have enough information for fraud? And for that what we're going to end up doing is kicking off a system 2 agent that's going to go spin up and run for much larger longer calling a bank API and finding that you know there was a $48,000 transaction from a payee. uh basically creating a new account on his phone and it was earlier that day that that account got created. So high indicator of fraud. We circle back and ask that same question now to Jev and ask hey do we have enough

**[6:27](https://www.youtube.com/watch?v=L7hEflQAQeg&t=387s)** evidence now? Jev agrees and it finds 100% sufficious activity and we would hand that off effectively to another grading model that combines all those transactions that we found with the system payload and then finds that you know there is fraud in this particular use case. um square of you know 1 to five we got 4.97. Now stepping out of this um you know typically what would happen from this point onwards is that we'd go off to a human to review. We'd have somebody kind of review both the system one and system two logs and then find that there was you know potential fraud and freeze the account. But, you know, effectively what we're seeing from customers that are going through and implementing Jev inside of their workflows is that they're able to replace the typical LLM calls that are going on behind the scenes. And then in in process, we're saving about 50 uh times uh we're we're increasing the speed about 50 times

**[7:16](https://www.youtube.com/watch?v=L7hEflQAQeg&t=436s)** while also being 7.1 uh times cheaper um than calling a traditional LLM. Now, we we've gone through and and kind of shown how customers would use this within our technology, but we're also pointing the finger back inwards where we're trying to ask the question of how can UiPath use this within the products and services that we offer to be able to help customers out. And there's a number of different patterns that we're kind of exploring with Jev. Um, and today we're going to talk about um a re-ranking problem as well as uh what we're using inside of email mining. And so to set the stage for for kind of reranking um effectively what we're trying to do is run and add uh within our retrieval augmented generation within our agents the ability for us to find more appropriate chunks to be able to provide to our agent. And we do that by

**[8:05](https://www.youtube.com/watch?v=L7hEflQAQeg&t=485s)** basically finding relevant documents first and then using um typically an LLM to do this. But we're experimenting with also using Jev to go through and find the various different chunks that make are most relevant to answering the question and then providing those as as context to the LLM. And we've run a couple experience experiments on this now. And I'd like to hand it back off to Chibi who's going to end up telling us a little bit more about what we were able to find. >> Yeah. So this is where things got really interesting for us. This is like the first week of Je. We had got our hands on Je and uh we have these extremely strong benchmarks and uh uh eval sets that we had for reranking that we have been running for some time and we need those for like when we change from one model to another. uh and we realized okay why not take these eval sets and

**[8:54](https://www.youtube.com/watch?v=L7hEflQAQeg&t=534s)** build a hill climbing harness and ask Astra to say okay this is my score I can get with NLLM here is Jeff here are the three APIs find a strategy which can achieve that score and let it run and it ran for the entire night for 14 hours in a session and it came up with so many different strategies ies where it worked where it didn't work and then we were slowly seeing the number go up every two hours there will be one strategy would perform slightly better this was so surprising for us because what we thought was Jeff as an API if you just call it like when you just send all of yeah so when we call it uh we were getting only 866 which was very very low

**[9:44](https://www.youtube.com/watch?v=L7hEflQAQeg&t=584s)** at that point when we were trying it out when we were thinking how do we increase it And then it slowly got the got to the number of 8889 while it was uh trying out new strategies and that strategy is called tournament. And I want to showcase that strategy which it which these hill climbing models actually come up with and how we were able to see the intelligence squeaked out of Jev just by applying Jev in a different architecture and different uh call method. Uh and I want to take you through tournament now. So what tournament did is that it actually reimagined reranking differently. Instead of looking at every chunk and saying that it is how good relevant is it for my question, it created cohorts of different u different groups of these chunks and made them

**[10:33](https://www.youtube.com/watch?v=L7hEflQAQeg&t=633s)** fight between each other to be the best most relevant chunk by sending thousands and thousands of Javas for each and every one of them and it found leaders in those particular cohorts and then the winners would be promoted to the next round and then in from those winners we would again find like top winners from those chunks and then we'll slowly increase and find the top most the cream will rise to the top and you'll find the uh the most relevant chunks from the whole list. So this worked extremely well and we were testing it and uh we were surprised to see that even with thousands of Je calls and thou uh many millions of contexts being used uh we were still under a second we were able to make all of these calls right and uh this was a huge uh revelation for us and

**[11:21](https://www.youtube.com/watch?v=L7hEflQAQeg&t=681s)** we realized that gel is a building block that we can adjust and we are we have to find these new strategies where we would be able to apply this building block and it might look less intelligent on its own but with these strategies and patterns we can get more intelligent with even the current gem model that we have right and that's that gave us like 15x speed and we tested it out on uh our our live um indexes and saw how it performed and uh people were extremely surprised by this one and next we saw how uh J could be used um uh for mining. So mining is has a lot of stages. I'm going to talk only about the classification stage. And uh what happens is we have customers who have

**[12:10](https://www.youtube.com/watch?v=L7hEflQAQeg&t=730s)** millions of emails in a support uh email box. And uh what happens is they want to analyze and they want to dig into what happened in these emails so that they can take some actions. I'm sure every one of you guys have one of those email boxes. uh what happens is that like it's so hard to find the right categories and bucketizations without reading all of these emails. So what we used to do is that we would go and create uh a fine-tuning to figure out a model that classifies them and it would take hours and maybe day to fine-tune the particular model for the classification story. But what we found was this is again through hill climbing we found this pattern where we use we use an LLM to find an initial candidate list of categories and then it would say that okay these are all the 15 categories uh

**[12:58](https://www.youtube.com/watch?v=L7hEflQAQeg&t=778s)** that I think the emails will fit then what we would do is that we'll use gel and run all the million emails through it and see if where the buckets fill up and with that we can actually see which buckets are not filled properly which gets overfitted which buckets are never filled out and then we ask the LM to go back and optimize those buckets again and then once the buckets are rearranged we'll do another classification of all the all the millions of emails one more time because Je is so cheap we were able to do this multiple times and eventually you'll end up with a category list which is extremely fit towards the mailbox that you are dealing with because it's not the same across different different mailboxes the categories are completely But the powerful thing is once you did all of this work with an LLM going

**[13:47](https://www.youtube.com/watch?v=L7hEflQAQeg&t=827s)** through and finding these categories, you don't need the LM anymore because you have the categories which you where you have distilled down all the intelligence into these categories. Now you can just build a maestro flow which basically takes just the categories alone and uses gel. So whenever a new email comes, it only needs gel. It just looks at the uh looks at the email and fits the categories and we basically have a list of uh follow through. So if this matches this category, you are going to get an email. This team is going to get an email or that team is going to get an email so easily and we basically removed completely from the picture on this one. So and we saw a humongous speed increase on on just email processing. It was almost like at real time an email comes and suddenly

**[14:34](https://www.youtube.com/watch?v=L7hEflQAQeg&t=874s)** somebody will get notified. So that was an amazing uh um amazing thing to see as well. So over the few months we were so excited to play around with Jev and every day the Slack threads would light up everywhere in the in the company that I found this pattern, I found that pattern and uh it was such an exciting time uh during these last three months and I wanted to share that there are so much more patterns and strategies to be found. we are only scratching the surface of this and I want us to um try out and like share the strategies that we all find and uh collaborate here and if you're interested in trying out UiPath flow um we have it available for free right now scan the QR code on the screen here and we'll be able it'll take you into a portal where you can basically point your coding agent at it

**[15:21](https://www.youtube.com/watch?v=L7hEflQAQeg&t=921s)** and get complete access to build your first automations there. Thank you for your time everyone. Thank you.
