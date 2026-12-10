---
id: fTHByDwTxGM
title: "Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind"
slug: post-training-gemini-4-for-real-engineering-work-melvin
conference: ai-engineer
conference_name: "AI Engineer"
category: "Practitioner AI conferences"
edition: "AI Engineer"
year: 2026
speakers: ["Melvin Johnson"]
channel: "AI Engineer"
duration_min: 18
published_at: 2026-11-18T22:30:09Z
video_id: fTHByDwTxGM
url: https://www.youtube.com/watch?v=fTHByDwTxGM
youtube_url: https://www.youtube.com/watch?v=fTHByDwTxGM
tags: ["ai", "ai engineer", "ai engineering", "software development", "tech", "startups", "software architecture", "machine learning"]
topics: ["Coding assistants & agents", "Training, fine-tuning & model building"]
transcript: true
---

# Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind

**Melvin Johnson**

`AI Engineer` · `AI Engineer` · `2026` · `18 min`

`#ai` `#ai engineer` `#ai engineering` `#software development` `#tech` `#startups` `#software architecture` `#machine learning`

[Watch the recording](https://www.youtube.com/watch?v=fTHByDwTxGM) · [Conference site](https://www.ai.engineer/)

## Description

Passing the tests does not mean a coding agent solved the problem. At CODE Summit 2026, Google DeepMind's Melvin Johnson explains Gemini 4 post training for real engineering work, from harder tasks and rubric based grading to isolated evaluation environments. He connects reinforcement learning, reward hacking, honest model behavior and feedback from Google's engineers to faster releases, alongside Gemini 4 Carbon and Hydrogen.

Speaker info:
- https://melvin.app/
- https://research.google/people/105147/
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/

Timestamps:
0:00 - Gemini 4 Carbon and Hydrogen
5:32 - From code completion to real engineering work
7:23 - Harder tasks and richer learning signals
10:00 - Grading agents without rewarding cheating
13:10 - Training agents to report honestly
15:30 - Shipping faster through engineering feedback

## Transcript

*2,802 words · source: supa (en, exact timings)*

**[0:12](https://www.youtube.com/watch?v=fTHByDwTxGM&t=12s)** Hey everyone, good to be here. I'm Melvin and I lead post training for Gemini. So today I thought I'll take you through a little journey of how we post train Gemini 4. And our journey begins by people calling us not a frontier model. Um, so here's an example. You know, people say Gemini is cooked, but GCP is cooking. For all intents and purposes, we believe Deep Mind is no longer a frontier lab. Ethan Malik, who we respect a lot, he says in his own nice way, pretty long gap between launches is what he calls us. And I'm here to tell you we're not dead. We're here. uh and we have launched uh Gemini 4 Argon, we announced Carbon and

**[1:03](https://www.youtube.com/watch?v=fTHByDwTxGM&t=63s)** we launched Carbon all within the last 28 days. So we're on a we're you know we're on a run here and that's not it. Uh in the process we actually garnered an apology from Dylan. No, he says official apology to Google. Uh they're actually cooked. They're not cooked. Um Ethan says, you know, one of the most significant aspects of Gemini 4 is the speed at which we're launching things. Um so we've gone 236 days without having a Frontier model and we've had two Frontier models in 28 days. That's a 10x improvement in our speed of shipping. And you know, people call us Google kind of cooked, but Google's not cooked. So it's good um to see see that sentiment.

**[1:52](https://www.youtube.com/watch?v=fTHByDwTxGM&t=112s)** It's glad to be on the other end. It's also good to be on the receiving end of the bad comments because it pushes you to do better. I want to start by playing a little video of a bunch of things that uh Carvin has built. Thank you.

**[2:42](https://www.youtube.com/watch?v=fTHByDwTxGM&t=162s)** Now, kudos to the model for building that video uh itself. So you saw great examples of the model doing much better at 3D model building assets using Blender. There's lots of games in there. The real world use cases, model processing, multimodel documents. Uh but you know, it's not just the uh the demos. Carbon's actually number one on a bunch of real world customer use cases. And one of the things that we're really excited about is, you know, it's not just uh really good on these benchmarks, it's actually much cheaper. Um, so on Cursor Bench, it's the number one model today and it's 3.3 times cheaper than the second best model. On Perplexity's Wander, which is a benchmark for deep research um queries, it's the best

**[3:30](https://www.youtube.com/watch?v=fTHByDwTxGM&t=210s)** model. you know, you saw um competitor models come out were 9x cheaper than the second best model there. And on automation bench, which is Zapier's uh benchmark, again, we're number one while being two times um cheaper per task. And that's not it. I mean, today we announced the new element uh to our Gemini 4 series, and it's not surprise. Uh it's uh hydrogen. Um, so you know, you might have seen the launch earlier today. Gemini 4 hydrogen is where we're trying to bring the Gemini 4 intelligence to everyone. It's fast, it's dependable, it's launched on all surfaces on anti-gravity, on the Gemini API, in the Gemini app, and on search.

**[4:20](https://www.youtube.com/watch?v=fTHByDwTxGM&t=260s)** Um, and you know I have a graph that shows the AA index with many of you might be familiar with and time on the x-axis. You can see it's one of the fastest models for that level of intelligence. And to give you a sense of how far you know Gemini has come, 3.8 flash on terminal bench 4 was about 20%. And hydrogen is about 60%. So we're three times better performant while being three times faster, right? So that's no easy task and we're, you know, really happy to bring that to you in your hands so you can build things with it. And that completes, you know, our uh Gemini 4 series. So we have Gemini 4

**[5:09](https://www.youtube.com/watch?v=fTHByDwTxGM&t=309s)** carbon a frontier model for deep frontier intelligence. Gemini 4 hydrogen which is fast for everyday uh execution and we'll have more elements you know of course there are many elements left in the periodic table and we have a lot of work to do to exhaust them uh but we're glad uh to put it out there for you all to test it and for you all to play with it. Um, now I think enough marketing with the models. I want to I was told this is a deeply technical audience. So I want to talk a little bit about why post- training these frontier models is hard and what goes into that. Let me start by saying you know AI writes about 75% of Google's new code today. And this is up from less than 25% a few years ago. And there are 100,000 people using

**[5:59](https://www.youtube.com/watch?v=fTHByDwTxGM&t=359s)** anti-gravity writing code inside Google every single day. Now the complexity of the tasks that people do have also increased exponentially in the last couple of years. We started with you know models just completing chats which took seconds to writing small functions within the minutes. You can submit a PR and resolve an issue. Takes about an hour, let's say. But now people are doing days of real engineering tasks with the model. People have swarms of agents solving real open problems with the model. We have engineers across Google using anti-gravity and our Gemini 4 models to solve tasks over multiple days. Now, how do we go about post- training Gemini for real engineering tasks? We

**[6:48](https://www.youtube.com/watch?v=fTHByDwTxGM&t=408s)** have to start with hard tasks. So we need really need to source hard problems for the model. Grading of these models is actually a very hard problem. So you want to grade like an experienced code reviewer would grade. You want to grade like an experienced engineer would grade a solution. Large scale RL is how we train the model. And we want to dog food our models with our 100,000 engineer community and repeat the loop. So any failures in the dog food become tasks for the next iteration of the loop. So I want to start by going into a little bit more detail of each of these sections. So let's start with the hard tasks, right? Um so you might have heard you know as models are getting better lots of benchmarks are getting saturated and it's not just the benchmarks that get saturated our training data gets

**[7:36](https://www.youtube.com/watch?v=fTHByDwTxGM&t=456s)** saturated too. So here is a graph that shows for three different iterations of the Gemini 4 models how much uh the share of learnable prompts has gone down. So let's say we had x% of learnable prompts for the first iteration. By the time we finish and train the next one, the prompts are too easy for the second one. We finish that and train the third one, the prompts are too easy for the third one. So what's the problem with uh training on easy task? Easy task give you zero learning signal, right? So you have a prompt when all of your rollouts are going to be correct. There's no variance. There's no RL signal. So you really need to focus on getting hard tasks and you really need to be faster at getting hard task. Then the models are getting better, right? Um so how do we go about it? We first have to you know identify these easy tasks and prune them. So we cut

**[8:25](https://www.youtube.com/watch?v=fTHByDwTxGM&t=505s)** these simple sweep style tasks from the mixture that are too easy for the models. we expand into much harder tasks for example that are multifile repos. We go from unit test or binary correctness um to rubric based grading and rubrics give you dense signal. They're not just 01. There can be um more gradients within the um within the criteria. Here are some examples of hot tasks that we train on. So uh we look at multifile repos and we extract commits from them. From those commits we have models automatically extract rubrics. Um we don't actually ne necessitate unit tests being involved. We can actually uh generate rubrics on the fly based on

**[9:14](https://www.youtube.com/watch?v=fTHByDwTxGM&t=554s)** these repos. Another example a great example of tasks are you try to teach the model to build uh CLI tools from scratch. So you start with an empty folder and a specification. The specification says, hey, you have to build this tool. It's called GP. These are the parameters of GP. These are the flags. This is the functionality. And you let the model build the entire tool from scratch. And you know what the functionality for GP is going to be. So you have a hidden test suite that you can evaluate the binary on. The last uh example is production codebased diffs. So you look at real usage of the model inside your production codebase and extract useful tasks out of them. Now let me talk a little bit about uh

**[10:02](https://www.youtube.com/watch?v=fTHByDwTxGM&t=602s)** the graders. So agents you know they find any way you're you're training them to pass the test. So they will find any way to pass the test but if the test pass that doesn't necessarily mean that they've solved the problem. There are examples where the agent will bypass the checker. There are examples where the agent will game the benchmark. There are examples where the agent will fake the evidence. You know, it writes the uh fake evidence into a temp file. It'll delete any evidence of it faking it, right? Um so you have to be smarter about how you judge these models, especially as they become more capable. Now, this is what I meant by grading like a reviewer. So if you've done a code review, you have a very strict reviewer, you're going to know they're

**[10:49](https://www.youtube.com/watch?v=fTHByDwTxGM&t=649s)** not just going to think about the correctness of the solution. They're actually going to think about the style. They're going to think about maintainability. They're going to think of many different aspects. So what we do is we move from unit test base correctness to rubric base and these are generated from real commits. The rubrics also provide dense learning signal not just 01 signal and we penalize any sort of solution that is looking for a workaround. Right? So here is an example of a rubric where the criteria is you know here are the edge cases that need to be passed. This is an example of hygiene that needs to be maintained. These are constraints around verification that need to be satisfied. Now, it's not just about the rubrics

**[11:38](https://www.youtube.com/watch?v=fTHByDwTxGM&t=698s)** needed for grading. We also need to be careful about the graders not being gamed and you really need to harden the environment that the grader is in. So, we think about putting the graders in a isolated sandbox. So, we remove git history and git remote so the answers don't leak. The test sets are held out. So, only when the agent is done and submits the solution do we actually reveal the test. We've had instances where the agent will fake it and say, "Hey, I I'm done and the tests come into play and then it'll look at the test and resubmit the solution." Right? So, you don't want that. Um, we also want to be much more detailed with our scoring. So, we take the full diff and we look at the reference and we look at multiple aspects. It's not just the correctness. We also want to look at the code quality. We also want to look at the scope uh of the change that was done. And then finally we want to penalize any

**[12:31](https://www.youtube.com/watch?v=fTHByDwTxGM&t=751s)** sort of cheating attempt by the agent while being careful not to police the thoughts. Um so any you know cheating or hampering of the environment gets a very negative RL reward. Uh and all of this is detected just based on the actions that the model is taking not the thoughts. Um so a good example of how we've handled cheating is you know carbon for instance has 0% cheating rate on terminal bench 4. Our previous models had a much higher cheating rate and it's about 5x less adversarial than argon. So every generation of the model we're trying to make it much more aligned so it's not trying to cheat. Now finally I think uh I want to talk about model behavior a little bit and modeling honesty specifically. Now agents they always want to be

**[13:21](https://www.youtube.com/watch?v=fTHByDwTxGM&t=801s)** helpful and sometimes they fake helpfulness. You might have seen this in your usage of the agents. So sometimes they'll claim that tests have passed when they've obviously not passed. They'll declare done but obviously they're not done. They'll make edits that they'll claim to have made edits but they've not made those edits. Or they'll invent facts and APIs and whatnot. or they will give you a wall of text that has so many numbers that it's going to be impossible for you to verify. Right? We've gone through all of these examples. Now, here is an example of fabrication rates in Gemini. Right? So, we on an internal eval started with 8% fabrication in that hard eval. We cut that down dramatically to about 3% for hydrogen and carbon is half of that is

**[14:12](https://www.youtube.com/watch?v=fTHByDwTxGM&t=852s)** about 1.5%. But we're striving to get this down to zero. Like you don't want your agents fabricating anything, right? But they try to fabricate because they want to be helpful. And you really have to try hard to align them to be helpful but not by faking it. How do we reduce the fabrication? Believe it or not, you have to clean your data. Uh right. So we filter out lots of training trajectories where there's you know not just uh intended fabrication but unintended fabrication. There's lots of claims that are not fully supported. They're not verified. We ground in the full trajectory. So if the agent says I've completed the task and it has a final response, we actually look at that response and see all of the actions that the agent had taken in the

**[15:00](https://www.youtube.com/watch?v=fTHByDwTxGM&t=900s)** trajectory to get to that final solution and we look at the steps that were taken. So you really need to when the agent says, "I'm done." and gives you a summary, that needs to be grounded in the actions that were taken. And we want to reward honesty. So if there's a hard problem, it's better for the agent to say, "Hey, this is my partial progress. It's a hard problem. I'm done here. This is my partial solution." Rather than faking the last step and saying, "Hey, I've solved the problem. You know, this is done." Finally, shipping in weeks. So how are we able to ship so rapidly? And the biggest reason for that is our internal uh team of 100,000 plus engineers at Google using the model for realistic tasks. You know many of you might know Google is a monor repo and

**[15:49](https://www.youtube.com/watch?v=fTHByDwTxGM&t=949s)** what is a monor repo? The entire company is one codebase right and I don't know how to measure this but I think it might be one of the largest monor repos in the world. Now that's a really complex uh codebase and we have the best people in the world using a really complex code base to do really complex tasks. So every time we have a new candidate from post training, we actually serve that model uh for our users. We run blind battles with them through multiple different candidates. We let users you know uh pick the best model that they want. We also run less where under the hood we're routing the routing people to experimental models and get signal and feedback from that and we take all of

**[16:37](https://www.youtube.com/watch?v=fTHByDwTxGM&t=997s)** these signals and friction back into training the next candidate. So this is a cycle that helps us you know rapidly iterate really train on hard problems and as the models get better the engineers are going to push the model in interesting ways. This is also why, you know, we've gone from releasing in weeks um to releasing to we releasing in quarters to releasing in weeks. So, in the three in the Gemini 3 era, we've had launches every 2 to 3 months, but now we've had six releases in the last 16 weeks, right? Uh and we're very excited to have you all try Carbon and Hydrogen uh and Gemini 4. Um, and we're excited for for for us to see what you all do with it. Uh, and we're

**[17:26](https://www.youtube.com/watch?v=fTHByDwTxGM&t=1046s)** not done. So, we have a lot more elements uh to go through. Uh, with that, you know, thank you.
