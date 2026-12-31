---
id: LKfD599xtmo
title: "Rob Ferguson | Keynote: Specialized Intelligence with Open Models"
slug: rob-ferguson-keynote-specialized-intelligence-with-open
conference: the-ai-conference
conference_name: "The AI Conference"
category: "Practitioner AI conferences"
edition: "The AI Conference"
year: 2026
speakers: ["Rob Ferguson"]
channel: "The AI Conference™"
duration_min: 10
published_at: 2026-10-07T16:34:06Z
video_id: LKfD599xtmo
url: https://www.youtube.com/watch?v=LKfD599xtmo
youtube_url: https://www.youtube.com/watch?v=LKfD599xtmo
tags: []
topics: []
transcript: true
---

# Rob Ferguson | Keynote: Specialized Intelligence with Open Models

**Rob Ferguson**

`The AI Conference` · `The AI Conference` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=LKfD599xtmo) · [Conference site](https://aiconference.com/)

## Description

Rob Ferguson will discuss how organizations figure out their real AI trade-offs: when to post-train, when to keep paying for frontier models, and how to know the difference. The answer comes from eight practices that turn AI from a line item into a competency.

Video Recorded at The AI Conference. Copyright, The AI Conference, All Rights Reserved

## Transcript

*1,400 words · source: supa-gen (en, exact timings)*

**[0:03](https://www.youtube.com/watch?v=LKfD599xtmo&t=3s)** Please, welcome to the stage, Rob Ferguson from Fireworks AI. So, it's really wonderful to be back at the AI conference. I was here two years ago, and I did the one thing that no one should ever do if you're planning on returning to an AI conference, which is I made a bold set of predictions of what was going to happen over the next five years. So I guess today is my 2024 report card. So let's see how I did. The big change, of course, that happened between 2024 and now is that we went from a era of... in 24 and

**[0:52](https://www.youtube.com/watch?v=LKfD599xtmo&t=52s)** now, is that we went from an era of AI talkers to AI doers. We went from AI doing a single response for a single action to 40 to 50 things for one given prompt. Now they're part of our software factory, and all the best AI companies are building custom versions of their own models. Now these systems are still learning how to work together. Memory remains a challenge. Identifying the cost for a task or agent before we start is really prohibitively difficult. These things have unknown data sizes, unknown dimensions. And so we saw the era of token maxing. We also saw the quick end of token maxing as enterprises across the world spent their entire AI budget

**[1:44](https://www.youtube.com/watch?v=LKfD599xtmo&t=104s)** in the first quarter. Now, my talk was on September 11th, 2024, and September 12th, 2024, OpenAI introduced O1, the first reasoning model. So any predictions I made were, of course, maybe a little suspect. But so began the era of Open Model Winter. Basically, everyone believed that Open Models could never exceed the capabilities of closed models. could never exceed the capability. And I think that rhetoric still persists to some degree today. It wasn't until January 20th, when DeepSeek R1 launched, that people understood that open models could continue to compete in this space. Once reasoning became open, we saw an entire world where there's more models released all

**[2:40](https://www.youtube.com/watch?v=LKfD599xtmo&t=160s)** the time, and now it's very difficult to keep on top of the latest and greatest of the and now it's very difficult to keep on top. state of AI. And the truth is that the frontier is not fable, it's not astra, it is knowable and demonstrable that it is a mixture of models. If you route between several models, you will get the best possible result. The state of the art is now routed. So in my description in 2024, I drew this. Now, looking at it now, maybe it's not too bad. I think I did a pretty good requirements diagram for a harness. But, of course, now it's become much clearer since then how these pieces work together. How much they determine what the model can accomplish.

**[3:32](https://www.youtube.com/watch?v=LKfD599xtmo&t=212s)** So, what's changed? But everything has changed, and everything changed because of agents. Harnesses allow But everything is changed, and everything changed. an LLM process to do work. The harness manages context, connects tools, maintains state, and coordinates models across model calls. It gives the model somewhere to work, something to work with, and a way to find out what happened. Give it a way to delegate, and it can divide the work, give it feedback, and it can expect a failure and the work. Give it feedback, and it can expand. try again. Which, of course, begs the question, how well does the harness use what's been given to it? Of course, the model knows what a test is. The harness lets it run that test. Behavior, and really that's the keyword, behavior, is whether it chooses

**[4:26](https://www.youtube.com/watch?v=LKfD599xtmo&t=266s)** a useful test, interprets the failure, changes its approach, and checks what actually freaks the bug. the failure, changes its approach. We can support those behaviors through the harness. We can also demonstrate and reward them through model training. Subcursor is kind of the most concrete example. Composer's training included souls, software engineering trajectories, tools, terminal commands, edits, and feedback. Fireworks supply the inference and rollout infrastructure supporting that learning loop. And the environment matters. According to Federico, his account describes model learning, models learning shortcuts when training environments that differ from production. The harness in the environment helped determine what the model would learn. So in 2024, I think we

**[5:18](https://www.youtube.com/watch?v=LKfD599xtmo&t=318s)** all spent a lot of time wondering This is how we are going to get information into the model weights itself. how we were going to get information into the model weights itself. Does the model know what happened today? But for changing facts, retrieval is an excellent way to provide current information and preserve its source. And still, the state of the art, retrieval is usually the best way to teach models what happened. But look at what we actually want here. We want the model to recognize the situation, find the relevant information, and the situation. choose a useful action, and check whether it worked. We want the model to recognize We're not teaching the model what to know. We're teaching the model how to know it. So, Fireworks,

**[6:09](https://www.youtube.com/watch?v=LKfD599xtmo&t=369s)** if you're not familiar, is your favorite AI company. and we continue to help all the world's best companies learn how to apply the best in AI. Of course, PyTorch remains sort of the fundamental building block that most of the AIs that you use today are built upon. We help connect the training loop for companies like Cursor, Heidi, and LaneChain, all of which want to turn their production experience into the next training run. That's the kind of skill that differentiates an AI company in 2026. That's the kind of skill that differentiates me. Now you've all seen bench -to -art diagrams that look something like this. But your customer gives AI different exams. They don't measure against the frontier, they measure against the success of what

**[7:01](https://www.youtube.com/watch?v=LKfD599xtmo&t=421s)** they're doing. You can't just look at the search frontier, you know, the very side where the most capable models do the very edge of what is really someone else's benchmark. what the best available trade -offs are for your own work. Above a certain threshold, you are not really getting anything more from an expensive AI. New models have options, but you can always route to slats between model behaviors. You can train specialized behaviors. You can use different serving methods to change the economics themselves. You can write evals to measure your training losses, and those outcomes guide the next improvement. Once you start measuring and evaluating your AI work, you stop pushing towards someone else's frontier, and you start creating your own.

**[7:54](https://www.youtube.com/watch?v=LKfD599xtmo&t=474s)** An AI -dependent team's main strategy for improving quality is to wait for the next model. And I can't tell you how many VCs and people I hear say, oh, I'm just going to wait to see if the next model solves my problem. But an AI native team, they develop their own abilities to improve the system outside of the model release cycle. It knows when to change the harness, improve retrieval, choose another model, or train a competency. In 2026, if you can measure it, you can ship it. The key to breaking model dependency is to start by finding the seams of your work by either learning how to make them measurable or start providing feedback and make your work learnable. Once you start

**[8:48](https://www.youtube.com/watch?v=LKfD599xtmo&t=528s)** decomposing your work into parts, that can be taught or evaluated or understood what needs judgment. It might tell you when to train, to change models, or even to improve the interface itself. Making your work learnable makes your organization aware of what the work is made out of. So in 2024, I said the future was multi -model. In 2026, I'm going to tell you that the work is learnable. Now, Fireworks is a combined all -in -one place to do AI inference and training. It combined all in one place to do AI inference and training all on one platform. Now you can start training your own models for as cheap as $100. But at $15 ,000 a month, it's about time to ask yourself, am I

**[9:41](https://www.youtube.com/watch?v=LKfD599xtmo&t=581s)** on my path to owning my own intelligence, or am I renting intelligence and making somebody else's intelligence better? So, thanks again for having me at the AI conference. I hope you enjoyed it, and I'll see you in a couple years.
