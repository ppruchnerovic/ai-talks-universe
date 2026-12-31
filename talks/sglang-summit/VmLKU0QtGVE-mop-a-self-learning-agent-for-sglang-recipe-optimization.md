---
id: VmLKU0QtGVE
title: "MOP: A Self-Learning Agent for SGLang Recipe Optimization | Balaji Varadarajan | SGLang Summit 2026"
slug: mop-a-self-learning-agent-for-sglang-recipe-optimization
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Balaji Varadarajan"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-10T22:36:43Z
video_id: VmLKU0QtGVE
url: https://www.youtube.com/watch?v=VmLKU0QtGVE
youtube_url: https://www.youtube.com/watch?v=VmLKU0QtGVE
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: true
---

# MOP: A Self-Learning Agent for SGLang Recipe Optimization | Balaji Varadarajan | SGLang Summit 2026

**Balaji Varadarajan**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=VmLKU0QtGVE) · [Conference site](https://www.lmsys.org/)

## Description

A serving configuration that improves latency can lower throughput or make a GPU-hour more expensive. Balaji Varadarajan explains how DigitalOcean’s MOP agent chooses one SGLang setting to change, runs a benchmark on real GPUs, and measures the result against several goals. He walks through the bandit that selects the next trial, safeguards for noisy measurements, and an example after 26 rounds of tuning.

Chapters
00:00 What makes an inference recipe hard to tune
02:36 Automating the expert tuning loop
04:08 Measurements, guardrails, and experiment history
08:28 Following one trial from proposal to score
09:12 How Thompson sampling chooses the next experiment
10:48 Separating a real improvement from a lucky run
12:04 Comparing the original recipe with the winning configuration

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,364 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=7s)** Hello everyone. I'm Balaji and I am a staff engineer with DigitalOcean and I'm part of the inference services team and my role is to basically convert GPU into tokens. That's as simple as that. So inference is a hard problem to solve for three reasons. One is it needs GPUs and GPUs are scarce. It needs GPUs and GPUs are expensive and optimization is a hard problem because it's expensive and it needs GPUs. So the sooner, the faster you do the tuning, faster you do the optimization, faster you find out which levers to pull for the optimization the better it is and better it is for the GPU utilization and

**[0:56](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=56s)** for the revenue. So why is a recipe tuning pretty hard, right? So every trial that you need to run on your benchmarking is it takes time and every model architecture is different. Every GPU is different. Every specific inference engine, every specific model attention layers, so there's a lot of nuances that go into inference. So I've just listed few here. You can see like you have the layout which is the TPDP, you have the scheduling, you have the kernel attention, speculative decoding. All these, all these settings are they cannot be tuned one at a time. They have to be in a combination. So faster you find those combinations, faster your tuning can be. So that is

**[1:44](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=104s)** the goal of the optimizations. So um we took one LLM recipe and that is for Minimax 3.1 flash and what we saw there was like what we were trying to find out what are all the levers that we had to pull? So what were the what were the high level levers and how do we optimize them? And how do we make sure the agent is able to go deeper into each of these? That is where we picked these as our critical steps like. So in an inference problem, there is a prefill and decode and prefill is compute intensive, decode is memory and they need different types of levers to be pulled. And that is also impacted by the TTFT and ITPS that your model is putting out

**[2:32](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=152s)** when you do the benchmarking. So for each of these, there is a different lever to pull. And in order to do that, we need to go with an agentic optimization. So why why not why not just do manual tuning, right? I mean like I like doing manual tuning. I just need to give a list of experiment. I just need to give a search space tell the tell the uh tell just run a script. It's just going to keep each trial run it one at a time and it's going to give me the result, right? I mean, what's what's so what's so what's so bad in that, right? So going back to my first point, which is GPUs are scars, GPUs are expensive. So and these trials when you do manually, they're not going to have any history. They're going not going to have any memory to attach to it and they don't know where to go next. So

**[3:20](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=200s)** it's going to just take a list of trials, execute one by one and without knowing why it ran each of them. So that's why we went with mop, which is the model optimization agent. Um it's we we started developing that couple of months back and then we took a different approach, which is more RL based approach, which will where you can think about like the environment is where the agent is being run and the goal and the reward is each time it hits a target, right? So the target can be 100 TPS, 150 TPS, one millisecond, um sorry, two millisecond, three millisecond ITL, whatever your target is. And that is where we wanted to make sure that we an RL based approach and each trial is taken with our specific reasoning behind that. Now, let's talk

**[4:09](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=249s)** about the layers, right? So, like in any agent, it needs some base information. And all the information and all the initial analysis, there is already there somewhere, right? So, we have like um we have inferencex, we have semi analysis, we have SD Lang cookbook. And so they already contain a specific state of the recipe that is going to give enough performance. So, and whenever you run an experiment, whenever you do your benchmarking, you're going to store them somewhere and those historical data is also an input to the self-learning agent. So, when all the data set comes into picture, we use Thompson sampling to basically first pick a random set of values, random set of trials. And then we apply a contextual banded on

**[4:59](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=299s)** top of that that is going to basically rank and pick only the trials that are sure to enhance your enhance your performance. It would discard the ones which it feels it is not going to be useful for you and that is where you get the maximum time back and that is where it gives you the most performance. And and then we have a judge which will basically take the recipe and it will have some initial analysis like does this does this recipe run properly or does it should it be discarded even before it starts the trial? So, it does that quick run and then it acts on it. So, I keep talking about recipe. What is a recipe, right? Recipe is just a docker command. So, recipe is a docker command with a bunch of uh parameters for

**[5:47](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=347s)** pre-fill, for decode and a bunch of environment variable. So, the next thing the agent does is basically it acts on it and we we basically run the specific recipe on uh on the docker container and we store we use AI perf and semi analysis and we store the results in MLflow. And while the benchmarking is happening, that is when the agent basically observes, fetches the kernel profiling, and it basically keeps track of what is the what is the prediction? What is the What is the understanding? What can the recipe actually beat the target? So this is where the agent can immediately find out if the trial can actually meet or beat the target.

**[6:36](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=396s)** And within the first few minutes, if it is not able to see that, it rejects it. So now this is where you save, you bring back more time, and this is what helps the RL to exactly discard this trial or discard a similar flavor of this recipe next time when it tries to pick from the sample. And finally, it remembers, right? So this is a this is a self-learning. This is a more self-learning agent where it has to basically get fed with the history of the experiments back into it. So when we do the experimentation, when we run the benchmarking, we store the results in MLflow. We also store all the kernel level profiling and everything. The results are fed back into the into the agent. And this is the results from which also is used by RL to basically judge if a certain trial that it has

**[7:26](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=446s)** picked from the lot from the lot can actually have the higher odds of winning or not. If it does, then it will promote that to the next step, which is the act. Otherwise, it it discards. So these are the different steps here. So basically you act, you run the recipe, you run the validation, and then you observe what's happening and then you do the research, which is essentially like, okay, next, what can we do? Next, what can be the thing or what can be the best recipe? What is the best uh winning recipe to get the odds out? And then you do the judge and remember. So essentially that this loop is is basically you pick you all you have to do is you pick one half optimized recipe you send that to into the agent and all the agent is

**[8:14](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=494s)** going to do is it's going to run it and then from there from the learnings it's just going to keep iterating. Now you measure, you choose diagnose. So you take one trial, you basically run it on an on a real GPU. You diagnose it. Where is the problem lying when you do the diagnosis? It could be in TTFT, it could be in ITL and that is where that is where the optimization loop comes into comes into picture because every every inefficiency needs a different diagnose a different way to act and that is where the measurement, choosing the right measurement comes into picture where Thompson sampling and contextual Bandit will be able to pick. Okay, your target is you're already well up well above the target that you need for TTFT. You don't have to optimize it.

**[9:02](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=542s)** Let's optimize for ITL and that is where the contextual Bandit and Thompson sampling come into picture to base make sure that it picks the right trial to get to the next step. And um that is where the banded also plays a role where the band banded basically finds the odds and it gets the best draw out of the trial and uh one more thing that we added or noticed was um sometimes there's a noise between the benchmarking running. So basically uh when you do the same when you say the same recipe multiple times, you might find a delta of I don't know, 10 to 15% sometimes right? So in those cases, we make sure that the winning recipe or the the leader recipe is always ranked twice to make sure there is not much of a noise. So the noise level is also playing a vital role here to make sure that we are picking the right one and it is not a fluke.

**[9:50](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=590s)** That is what we want to make sure here. Now, how the mop learns is every trial we call it and every campaign is combination of trials. It basically picks a runner, picks a winner. It basically checks what is the noise from run to run and then it would make sure that the past wins are take are given higher reward and the and the loss is basically discarded whenever there is a recipe that it matches this and then it would not basically choose the levers that do not contribute to the performance. There could be a lever like I want to change the tokenizer, right? For instance, or or just a log level. So those things will be discarded out of the picture and the mob's prime goal is to make sure that it does not it does not run many

**[10:39](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=639s)** trials that is not going to contribute towards the optimized recipe. And that is where it saves a bunch of GPU time, right? Now, as he said, the win has to survive a rerun. We don't want to do any we don't want to make sure the win is a fluke. So we make sure that the noises are tracked and then the single win is always taken as a provisional. So more so a specific recipe flavor, if it gives more number of wins, that is the direction in which the bandit will go next in order to go towards the reward. So the next thing is like what it actually search for as I mentioned, it it looks for very few levers which contribute towards DDF and ITL. It looks for like okay, so let's look at the draft acceptance. What does it look like on the KV group? So it basically

**[11:28](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=688s)** looks for specific set of parameters without complicating the entire search space. It looks for a very specific ones on the configuration and it basically provides the next set of values. Now we start from what others have already measured like semi analysis, inferencex, um MLflow history, which the trials already have run. So now the agent has a bunch of historical data, a bunch of semi analysis inferencex wherever it's needed and it has it can pick a trial from any of these. So that is the goal here. Now yeah. So this is what we had have over number. So what we saw was that for a couple of our models, the we were able to achieve this if given the goal, we are able to go 7 to 8% above the goal.

**[12:19](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=739s)** So, when the optimization agent runs, it was able to have these targets in in in its path and it was optimizing towards it after 26 trials. So now imagine that, right? So 26 trials and this is all very random, randomly picked but educated guess made by the bandit. If it was a manual tuning, it would have taken way more than 26, right? Because you don't historical data is not not be taken. So a lot of these noises come into picture. So but Mob was able to just take 26 trials to basically get it beyond this part. And where do we go from here? So there's a lot of transfer learning that is that can be done and right now the hunt more which we call as the true uh RL based uh approach has some LLM involved in it

**[13:10](https://www.youtube.com/watch?v=VmLKU0QtGVE&t=790s)** which basically advises RL to whenever it gets stuck, it basically gives some uh advice to it. So we are trying to make it a little bit more sophisticated and make it completely an RL based loop. And uh this is the this is the sequence here. So the sequence here is you take the prior runs, you take you take a baseline, you do some research and then you let the hunt mode do the apply the bandit and apply the RL techniques to basically make the agent self learn from its own mistakes and to take it to a better recipe each time. So that's all I had. Uh it was a great opportunity. Thank you so much.
