---
id: BVno6H1tvcw
title: "Teaching Frontier Models to Do Real Work | Edward Hu | SGLang Summit 2026"
slug: teaching-frontier-models-to-do-real-work-edward-hu-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Edward Hu"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-03T21:14:53Z
video_id: BVno6H1tvcw
url: https://www.youtube.com/watch?v=BVno6H1tvcw
youtube_url: https://www.youtube.com/watch?v=BVno6H1tvcw
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# Teaching Frontier Models to Do Real Work | Edward Hu | SGLang Summit 2026

**Edward Hu**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=BVno6H1tvcw) · [Conference site](https://www.lmsys.org/)

## Description

Edward Hu, head of AI modeling at Mercor, asks what it takes to tell whether a model can do a professional’s job. He traces the move from individual tasks in APEX-1 to agents working across files and apps in APEX-Agents. A study with Ramp compares models with accountants on individual tasks. Hu then asks how to measure the rest of the job, including getting information and approvals from colleagues.

Hu closes with lessons from post-training Qwen models on expert-authored tasks. He explains why his team improved the tools around the agent first, what they learned from smaller models, and how data quality compared with changes to the training algorithm.

Chapters
00:00 Mercor and expert data for frontier models
02:06 From rubrics to realistic workplace environments
03:21 Defining economically valuable tasks for APEX-1
04:52 Working across files, apps, and tools in APEX-Agents
06:12 Comparing models and accountants with APEX-Accounting
07:57 Why a whole job is harder to evaluate than one task
10:04 Post-training Qwen on expert tasks
12:13 Lessons from the harness, model size, and data

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,269 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=BVno6H1tvcw&t=6s)** Everybody. So good to see you all here. My name is Edward. I'm an AI researcher for the last decade and some of you might know my work through Laura, Laura adaptation, which I led when I was at Microsoft Research and later I worked on reasoning at OpenAI and that work later became known as O1 and today I lead research at Mercor. So Mercor and today I'm going to talk about how we teach frontier models to do real economically valuable work. Some of you might have heard of the company Mercor. For those of you who are hearing about us for the first time, we are one of the largest data providers to Frontier AI Labs. For example, we have over 5 million experts on our platform. They are like physicians lawyers engineers consultants, and the data that we're

**[0:54](https://www.youtube.com/watch?v=BVno6H1tvcw&t=54s)** producing is far from what typically people think when they when they when people talk about data labeling. We're providing the frontier judgments that models can use to improve their existing capabilities. And as a result, because we are working with these frontier experts, we generally pay people very well and. The kind of data we produce include sophisticated RL environments and, increasingly, more and more evals. And we work with Frontier Labs, Neo Labs, and increasingly more enterprises. So today I'd love to share a bit more about the evolution of data in recent years. As many of you know, data is increasingly become the the important the if not the most important ingredient when it comes to model training when you

**[1:42](https://www.youtube.com/watch?v=BVno6H1tvcw&t=102s)** consider compute algorithms and data. And second, I'll talk about in particular how we teach AI to do economically valuable work and how that has shifted in the course of just a year. And finally, a lot of you here, I'm sure are interested in training models and we also train on Mercore, and we have open-sourced uh and interesting work with more to come, and I'll speak a little bit more about that as well. So how has data changed in just the last couple years? Within within post training, which is the stage of training we focus on, we have seen this change from just in 2024 where we are focusing human hours on creating rubrics, creating tasks, to now actually adding realistic tools to what

**[2:31](https://www.youtube.com/watch?v=BVno6H1tvcw&t=151s)** the model will do, whether it's simple coding tools or um web search tools to actual apps that people uh that enterprises are using CRMs like Salesforce or even sophisticated apps like Adobe Creative Suite. And this year we're seeing another trend that is the realism of data. To get model to do really well in production environment for enterprises so important to actually train model with the kind of environment that model will be operating in, and that actually involves more and more acquiring real company data, having real domain experts creating data bespoke. And we are uh and those are some of our specialties as data producers.

**[3:21](https://www.youtube.com/watch?v=BVno6H1tvcw&t=201s)** On Mercore, especially on the research team, we're laser focused on closing the gap between frontier model performance and all economically valuable work. And and what that looks like has changed quite a bit even in just last year. And I'll start with our first work in evaluating what economically valuable work even looks like. We started out just producing data and increasingly we're becoming a data research company. And our first work defining what economically valuable work looks like was called Apex 1, which we put out late last year. And there we hired experts from different domains, legal, finance, HR, you you name it. And we ask them, what does it mean to to what is a typical task that you need to do in your work? And they crafted it

**[4:10](https://www.youtube.com/watch?v=BVno6H1tvcw&t=250s)** into a prompt with the task description and all you need to know about the task to be able to do it, for a human to be able to do it. So that looks like the following. We'll have a task that's expert authored and also a verifier that often consists of a series of rubrics or in some cases programmatic verifiers. And those rubric items are things like, well, the result must stay this number and is later fed into a language model as a judge. So this is what initially how we evaluate AI's ability to do economically valuable work. And very quickly we realized that the model is doing better and better at it. And more

**[4:58](https://www.youtube.com/watch?v=BVno6H1tvcw&t=298s)** importantly, it is not really how we work as humans. When we go to work, not only do we not have the full context, we have to deal with various tools, Slack, email, and it's so important for models to be able to leverage those as well. So we created what we call Apex agents. And by the way, Apex stands for agent productivity index in this case for agents. And in this case, the data set looks much more complicated. Instead of just having tasks and rubrics, we also have a world. And this world represents what a knowledge worker actually sees when they're in front of a computer. For example, they have a file system with hundreds of files potentially, and they have a chat server, email server, and they have various tools, coding tools docs

**[5:47](https://www.youtube.com/watch?v=BVno6H1tvcw&t=347s)** sheets, slides, PDFs, all of that. And when we first put out this benchmark, the models were scoring in the low tens, twenties in terms of pass at one on these data sets. And over the course of this year, and this is a screenshot we took just a couple days ago, models have gotten really good at these tasks as well. And in fact, we did a study. We did a study on this benchmark we created with Ramp, the credit card company, on modeling what real accounting work looks like and turning that into a format that we can evaluate AI models on. So we created these realistic accounting tasks. We put out this benchmark called Apex

**[6:34](https://www.youtube.com/watch?v=BVno6H1tvcw&t=394s)** Accounting. And the question is, well, can a model do it better than a human? If you give human the model, can the human do better? So we did this study and the result was quite surprising. And we wrote a blog about it. If you want to learn more about it, here's the QR code. You can read it on our website. And the result is that for these very well-defined, knowledge-heavy retrieval-heavy accounting tasks, models are doing way better than junior accountants in our setup. And junior accountants here are defined as folks with less than [snorts] 5 years of experience on our platform. And and here it's not actually because the human were not giving enough time. A lot of the human actually submitted the

**[7:22](https://www.youtube.com/watch?v=BVno6H1tvcw&t=442s)** answer early, but just the level of thoroughness and the ability to crunch numbers that these models can do is hard for a human to rival. And humans were taking longer, they were more expensive in these cases. So we put it out in this blog. However, we were very careful to to frame it as not that we should just replace all the accountants with AI models tomorrow and that that's quite absurd. And we intuitively know that accounting as as a job is way beyond just doing these individual tasks, which is why we realize to actually model AI's economic value, we need to go beyond tasks. And that's the next step in our evolution of measuring AI's economic

**[8:11](https://www.youtube.com/watch?v=BVno6H1tvcw&t=491s)** value. That is, we need to measure organizational difficulty. What it means for an AI to actually be a coworker in an organization. So instead of giving AI a task and a bunch of tools, what if you give it a a work chart and a place in it? And there will be people on the work chart who's asking the AI for things and the AI needs to chase down people to get permissions or information to get things done, much similar to how we operate in an organization today. And we realize that there's actually no foundational language or taxonomy to describe that. Whereas on the task side, we have, for example, O*NET, which is the government's classification of economic available work here in the United States. But for organizational difficulty, we

**[8:58](https://www.youtube.com/watch?v=BVno6H1tvcw&t=538s)** need a foundation to build on top of. And we put out this blog about a week ago where we argue that a task is not a job. And when we evaluate AI models, it's it's important to distinguish technical difficulty from organizational difficulty. And and like one way to think about it is there are two axes and you can have a task that is technically simple but organizationally difficult. And and some of us who have worked in large organizations might have a a couple of examples come to mind. And on the other hand, we have a for example, Pythagorean mass theorem. It's it's almost all technical difficulty with virtually no organizational difficulty. And we found that most of the benchmarks that people are using today, they're citing today don't even claim

**[9:47](https://www.youtube.com/watch?v=BVno6H1tvcw&t=587s)** to to cover any of these dimensions of organizational difficulty. And that is absolutely a blank spot that we as a field needs to fill in when evaluating how AI is producing economic value. In the in the next couple minutes, I want to talk about our model training effort. At Mercor, uh model training has many many utilities when we produce a data set. It's so important for us to know that data is high quality. And one of the best ways to ensure that data is of high quality is to train a very strong model on it, demonstrate uplift, and a lot of our customers who are buying our data also appreciate having training recipes. And

**[10:34](https://www.youtube.com/watch?v=BVno6H1tvcw&t=634s)** increasingly, we see more and more enterprises realizing that they want to own their intelligence, they want to build their own models, and we want to support them as well. Back in September, we produced a blog post on our journey post training a 400 billion parameter Qwen model, and we open sourced everything except for the training data. In that case, we've sold that data to some customers, so we can't open source it, but we open sourced everything else. And we actually documented the steps we took to get to that result, and the big training run is only a very small part of it. There's a lot of tuning of the systems. There is a lot of de-risking at the smaller scale, and when you do everything right, the final scaling up to the largest scale turns out to be

**[11:23](https://www.youtube.com/watch?v=BVno6H1tvcw&t=683s)** relatively straightforward. So I'll just uh quickly walk through a couple of findings here. On this Qwen 400B model, we trained on this data set um that that is designed in the same shape as Apex agents. Earlier, I mentioned Apex agents as one of our frontier benchmarks measuring agents' ability to do this office work. And and this data set is of the same shape but completely disjoint from that Evol set so that there's no contamination. Uh but the but the type of work, the shape of task is similar. So there we're able to train this 400B parameter model and get it to be 70 per 70% relatively speaking better than the baseline. And here, Here, is pure RL, no SFT.

**[12:13](https://www.youtube.com/watch?v=BVno6H1tvcw&t=733s)** And if we look into the result, what's quite interesting is that number one, unlike typical like people's typically typical impression that oh the big run is what matters, here we we had a lot of gain by just getting the harness and the systems right. And in fact, without doing any training, just by auditing model performance and tweaking the harness, we were able to get 6% of the gain. And we worked with some vendors in the past on this data set. And sometimes people are producing no more than 6% of gain by training on this data for one epoch. So by tuning the harness carefully, we're actually able to skip almost one epoch of training in some cases. And the second thing that was quite interesting is we saw as the model gets bigger and more capable, the gain will

**[13:02](https://www.youtube.com/watch?v=BVno6H1tvcw&t=782s)** be smaller. However, we're seeing that the larger model in our experiments actually learned more. And that is because there are many tasks in the data set that the small model simply just could not have any success and it cannot learn from, whereas it's possible for the large model to learn from. And finally, we realized that data in our experiments, these algorithms were we tuned many knobs, different loss, different ways to to aggregate the loss and even different variants of the core algorithm. And we were able to squeeze out maybe 4% of gains, whereas the data set alone produced 10% to 12%. And this also corroborates with more recent reports say from DeepSeek where their post-training team said they spent most of their efforts during post-training

**[13:48](https://www.youtube.com/watch?v=BVno6H1tvcw&t=828s)** not on algorithms, but on curating and cleaning and building the right data. And we love for this work to be able to inform more people on this journey of post-training their own models. And we are also very grateful for the SG Lang team's effort to make this more democratized for everyone. And that is it. Thank you everyone. [applause] >> Great job. That's great. How about a big hand for Edward? That was fantastic. Great information. Great information.
