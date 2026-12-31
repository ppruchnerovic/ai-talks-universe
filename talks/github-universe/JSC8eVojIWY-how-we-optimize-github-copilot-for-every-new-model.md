---
id: JSC8eVojIWY
title: "How we optimize GitHub Copilot for every new model"
slug: how-we-optimize-github-copilot-for-every-new-model
conference: github-universe
conference_name: "GitHub Universe"
category: "General software conferences"
edition: "Universe 2026"
year: 2026
speakers: ["Julia Kasper"]
channel: "GitHub"
duration_min: 12
published_at: 2026-11-18T15:00:35Z
video_id: JSC8eVojIWY
url: https://www.youtube.com/watch?v=JSC8eVojIWY
youtube_url: https://www.youtube.com/watch?v=JSC8eVojIWY
tags: ["github", "git", "git and github", "github tutorial", "how to use github", "github for beginners", "code", "coding", "programming", "developer", "software", "software development", "GitHub Universe", "GitHub Universe 2026", "GitHub Copilot", "GitHub Copilot model evaluation", "Julia Kasper", "Microsoft", "Copilot coding harness", "LLM evaluation framework", "benchmarking coding agents", "testing AI models", "GitHub Copilot model routing", "LLM graded assertions", "OpenAI", "Claude", "Gemini"]
topics: ["Coding assistants & agents", "Evals, observability & reliability"]
transcript: true
---

# How we optimize GitHub Copilot for every new model

**Julia Kasper**

`GitHub Universe` · `Universe 2026` · `2026` · `12 min`

`#github` `#git` `#git and github` `#github tutorial` `#how to use github` `#github for beginners` `#code` `#coding` `#programming` `#developer` `#software` `#software development` `#GitHub Universe` `#GitHub Universe 2026` `#GitHub Copilot` `#GitHub Copilot model evaluation` `#Julia Kasper` `#Microsoft` `#Copilot coding harness` `#LLM evaluation framework` `#benchmarking coding agents` `#testing AI models` `#GitHub Copilot model routing` `#LLM graded assertions` `#OpenAI` `#Claude` `#Gemini`

[Watch the recording](https://www.youtube.com/watch?v=JSC8eVojIWY) · [Conference site](https://githubuniverse.com/)

## Description

How do you ship a coding agent that works smoothly across OpenAI, Claude, Gemini, and whatever model drops next week? You build a harness. In this GitHub Universe 2026 session, Julia Kasper from Microsoft shares the evaluation framework the GitHub Copilot team uses to continuously test, measure, and optimize its coding agent across a matrix of clients, models, and configurations. Discover how reproducible benchmarks, thousands of autonomous coding runs, and LLM-graded assertions catch regressions before developers do.

Speakers:
Julia Kasper, Product Manager, Microsoft

Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU

— CHAPTERS —

00:00 Optimizing GitHub Copilot for new models
01:04 Understanding the GitHub Copilot harness
02:38 Ensuring GitHub Copilot quality
03:24 GitHub copilot's model choice identity
04:14 GitHub Copilot model integration strategy
05:02 The model integration workflow
06:34 Continuous evaluation for harness improvement
07:06 Offline evals and internal dogfooding
08:21 Public GitHub Copilot benchmarks
08:57 Online experiments and key metrics
11:03 Key takeaways: harness is the Product

Stay up-to-date on all things GitHub by connecting with us:

YouTube: https://gh.io/subgithub
Blog: https://github.blog
X: https://twitter.com/github
Insider newsletter: https://resources.github.com/newsletter/

About GitHub
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

*2,211 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=JSC8eVojIWY&t=0s)** Hi everyone. I got the thumbs up so I think I'm ready to go. Who's able to hear me? Can I get just a perfect. Thank you so much. My name is Julia. I'm a product manager on the GitHub Copilot team, and I'm going to talk to you today about how we optimize GitHub Copilot every time we launch a new model. I think if I look back and after talking to Walker, we've had in this quarter alone, 25 new models that were launched in GitHub Copilot, which is crazy. Before we're starting, who has heard the terminology coding harness? Can I get a hands up? Oh, okay. Great. Who would say they can confidently describe explain what a coding harness is? All right. I'm seeing a little bit less of hands up here.

**[0:51](https://www.youtube.com/watch?v=JSC8eVojIWY&t=51s)** Also a big shout out to the back row. We have two of the VS Code engineers here who essentially worked on the integration of the GitHub Copilot harness into VS Code. Just as a little bit of a recap because I'm getting and seeing a lot of questions. We kind of throw the word coding harness around, but a lot of people. And if you start talking to them, they are having the question, well, what is it actually? So in a very high level, if we think of an agent, an agent like GitHub Copilot in VS Code, and is essentially the combination of a model and a coding harness, together, we as GitHub Copilot, we don't necessarily have a lot of influence into the model and think of the model as the reasoning engine. It. And that's where the weights and training is happening.

**[1:40](https://www.youtube.com/watch?v=JSC8eVojIWY&t=100s)** That's where the knowledge and the capabilities are coming from. They are doing and exposing the reasoning. They have the planning abilities and things like that. On the harness side, this is together how you get to see GitHub Copilot in VS Code. You get to interact with it. The harness essentially is the system around the model. It provides the system prompt. It gives instructions to the the model. It's also where we are exposing the tools and inference and the schemas to the model so that models know how to best call it. Also on the harness side is what we call the agent loop. So how each session is being called, how the tools are being called the interaction with the model overall. So a lot of things that are happening here. So the same model, a different harness could essentially heavily influence the quality of an outcome.

**[2:32](https://www.youtube.com/watch?v=JSC8eVojIWY&t=152s)** And that's what we see. And whenever we talk to customers on a daily basis. So if we release a new model into the harness, what are some of the things our team does to truly make sure that you're getting the best quality in your day to day work whenever you're using GitHub Copilot. This is a quote from last year from one of the Anthropic Claude Code quality reports, and I still think it fits very nicely because every time a new model drops, it can behave slightly different, especially across different model providers. So we have to make sure as a team and we spend a lot of time to make sure every time we are releasing a new model in our harness, it works. It is able to call the right tools, the right system, Prompts and all of these things.

**[3:22](https://www.youtube.com/watch?v=JSC8eVojIWY&t=202s)** And especially with GitHub Copilot, where our core identity is model choice. We don't just want you to be locked into one vendor, we have to make sure these models from across different vendors work greatly within our GitHub Copilot harness, so you can pick and choose whatever model you want. And you're not locked into only just one vendor. So we have to make sure every model is tuned into our GitHub Copilot harness. And also another opportunity for us is and different vendors keeps us honest, right? We are able to and score to compare across not just within the same model family, but even across different model vendors, which I think gives us a huge opportunity because we know how to tune not just for the right model, but also for different models within our coding harness here.

**[4:14](https://www.youtube.com/watch?v=JSC8eVojIWY&t=254s)** So our model integration strategy is simple. We want to make sure we are not locking you in. We have partnerships with all of the big model providers here. We actually have weekly check ins with all of these model providers. So we are staying in loop and knowing what is happening. When is a new model happening and drop about to come. And so we have to make sure even before model is dropped, we are kind of on the loop in the loop to figure out what we have to do once this is done, and especially now also with the GitHub Copilot fusion story and being released, we also have to make sure on the runtime this works not just across one model, again across multiple different vendors here as well. So what does the strategy look like? And I already teased a little bit how we work with these model providers. So we work very closely with them.

**[5:03](https://www.youtube.com/watch?v=JSC8eVojIWY&t=303s)** We have weekly check ins. So we learn about a new model that is coming up. They are based on the contracts that we have with them. They are able to share a little bit in advance when, and potentially we can have a new model that is being dropped. So the very first thing is we onboard it to our GitHub Copilot API system. So it's in our system. It's on our platform. The next very important step, as soon as we have it, we are starting to optimize our harness. We are going in, we are running offline events, which you can see here. We are also doing a lot of internal dogfooding before the model is even even launched. So we are truly making sure once it's launched, it's ready for you to go and you get the best quality overall. We always do share these findings with the model providers. They're always keen also to learn, hey is truly we run our own benchmarks. Is it the same quality that you are able to find on your side as well?

**[5:55](https://www.youtube.com/watch?v=JSC8eVojIWY&t=355s)** So there's a very back and forth win win situation for both of us. And so we yeah, we really appreciate the partnership we have with them once we share these findings, sometimes what we've had is they share an updated model checkpoint with us. They sometimes made some changes. They've provided a new checkpoint and depending on the feedback we have given them, we are getting also back some recommendation from them because clearly they are closer to our model training. So they know, hey, this is kind of the personality of a model. Maybe they're a little bit more or less lazy to call a certain tool. So this is a way how we work hand in hand, kind of to fine tune the harness and make sure it works. And then of course, model launch day, which is exciting. So evaluation keeps the harness honest and even before launch, but even after the launch as well,

**[6:44](https://www.youtube.com/watch?v=JSC8eVojIWY&t=404s)** is where we really tune in and stay and make sure it's not just a one stop go kind of situation. It's a continuous loop for us to use offline events. But once the model has dropped to use also online data to continuously improve our own system, to make sure you are always getting the best and the best quality here. So we have two angles. One is offline events, which we run on a very regular basis before the model launch, but also after. And we also have continuously dogfooding. We have different channels across Microsoft. Across across GitHub where we get the vibe. Check how something is also feeling. But then also we have, of course online data where we see, hey, maybe a certain model performs less or more faster. And maybe more or less token efficient.

**[7:31](https://www.youtube.com/watch?v=JSC8eVojIWY&t=451s)** So there are some nuances that we can make sure that it works on the overall harness here as well. Offline events, we have a curated set of different benchmarks. And we can run these not just across our own harness. We also run those across compete to make sure and see where different compute scenarios, what is something that we have to be better in. And this is a continuous cycle. We run these. So we have regression offline events. We have daily offline events. And we also have weekly or compete events that we continuously run. So our system is truly running. We are always trying to figure out what are some things or what are some key metrics that we have to tune and to make sure that we are getting on parity with what a lot of the other model providers their harness is seeing and what what we have to change up here.

**[8:21](https://www.youtube.com/watch?v=JSC8eVojIWY&t=501s)** Where are we today? You can open benchmark.github.com and see which was announced yesterday or released yesterday, and two public benchmarks, which is deep sea and one one and also terminal bench for where we are now showing you out there and information about our offline levels that we run with our coding harness. So you can kind of see it, how it performed across the different models and where we are at. And we are continuously, once new models are being released and added, you of course will try to keep this, this benchmark website updated. What about online experiments or online evals? And so even after the launch we talked about we are continuously improving. We are continuously working on it. So we always start with a hypothesis. Hypothesis, right? We see a number change which could be less

**[9:11](https://www.youtube.com/watch?v=JSC8eVojIWY&t=551s)** or more token efficient, which could be based on offline evils less or less higher than the resolution rate of some of the competes. So we start with a hypothesis. We start to get this in. We run an offline eval based on this PR that gets merged to see hey, is something changing? Is it regression? Is it regressing or not? Once we have confident based on our offline evils, we start an online experiments, which we usually start with staff shipping. And once it's staff shipped so we can get some internal data first, once we feel confident in whatever change we have, we are also then wanting to make sure that this comes to public as soon as possible. And and great, there we are. We have some improvements going in. What are some of the key metrics here? User engagement, of course.

**[9:58](https://www.youtube.com/watch?v=JSC8eVojIWY&t=598s)** And if we see a huge drop in suddenly users switching out of a certain model, it's clearly one of the signals. Okay, something isn't really working. And based on our online scorecards here. Tasks and success rate. If we look at our offline eval benchmarks, Latency is something that we know, and maybe you have experienced it yourself. If you use a certain model and it takes a very long time for it to finish its task. We want to make sure we have a good parity across latency metrics as well. And token consumption, especially in a world right now where a lot and a lot more enterprise customers, including Microsoft, is starting to look at these metrics around token efficiency and also cost per user. Here's an example of an online experiment. So as I've mentioned, we started with a hypothesis. We have a PR up here based on this PR.

**[10:47](https://www.youtube.com/watch?v=JSC8eVojIWY&t=647s)** We run offline events and then our production scorecard which is for staff shipped, but then also launched to public release. We'll be getting these metrics and we can check grade. Does it make sense for us to get it fully rolled out or not? What are some of the core things for you to take away? The harness is the product. And we, our engineering team, we spend a lot of time fine tuning, making sure you're getting the best quality that you deserve. We do this by using offline events, online dating, online data, and before and after the launch. What we have seen and every model that drops. We spend a lot of time making sure it works in our own harness and to give you the best quality. So it's truly, truly a tuning exercise.

**[11:36](https://www.youtube.com/watch?v=JSC8eVojIWY&t=696s)** And we work here hand in hand with the model providers. And also evaluation never stops. We are continuously looking at these numbers. We are continuously, even after the model launch, trying to improve the system and to make sure every model within our own harness meets your standards and makes your guys your guys's life easier. This being said, thank you all so much and we will be staying around. If you have any questions in particular about VS Code, how they made their the harness work, especially now that we've moved towards the GitHub Copilot harness, make sure to stop by and. Yeah. Thanks everyone.
