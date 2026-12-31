---
id: 0x9-5g5l40w
title: "Building AI with AI: What Are the Limits? | Viktoriia Voloshyna | All Day AI 2026"
slug: building-ai-with-ai-what-are-the-limits-viktoriia-voloshyna
conference: all-day-ai
conference_name: "All Day AI (Anaconda)"
category: "Practitioner AI conferences"
edition: "All Day AI 2026"
year: 2026
speakers: ["Viktoriia Voloshyna"]
channel: "Anaconda, Inc."
duration_min: 28
published_at: 2026-11-24T17:41:44Z
video_id: 0x9-5g5l40w
url: https://www.youtube.com/watch?v=0x9-5g5l40w
youtube_url: https://www.youtube.com/watch?v=0x9-5g5l40w
tags: ["anaconda", "conda", "continuum", "analytics", "continuum analytics", "python", "open source"]
topics: ["Agents & orchestration"]
transcript: true
---

# Building AI with AI: What Are the Limits? | Viktoriia Voloshyna | All Day AI 2026

**Viktoriia Voloshyna**

`All Day AI (Anaconda)` · `All Day AI 2026` · `2026` · `28 min`

`#anaconda` `#conda` `#continuum` `#analytics` `#continuum analytics` `#python` `#open source`

[Watch the recording](https://www.youtube.com/watch?v=0x9-5g5l40w) · [Conference site](https://www.anaconda.com/)

## Description

A live demo of where agentic AI work breaks: at the data layer. Viktoriia Voloshyna has Claude Code train a sentiment classifier on correctly labeled movie reviews with a hidden genre skew. The agent reports about 93% accuracy; on a larger ground-truth set the real figure is about 68%, because it learned to tell drama from horror. Tests pass, a leakage check passes, and an improvement loop makes it worse. What's missing is the question a human would ask: is this data biased?

Speaker: Viktoriia Voloshyna, Lead AI Engineer, Navierre

Recorded live at All Day AI 2026 (October 22, 2026), a free, virtual conference.
Read "Five Things Developers at All Day AI Agreed About Coding Agents": https://blog.kilo.ai/p/five-things-developers-at-all-day
More from All Day AI: https://www.alldayai.com

## Transcript

*3,037 words · source: supa (en, exact timings)*

**[0:05](https://www.youtube.com/watch?v=0x9-5g5l40w&t=5s)** Yes yes. You're going to be talking about building AI with AI. And I think that that is a lot of people are hearing about that. So I'm glad about your topic. But as an extension of it, you also say, what are the limits? What can we expect the limits of this to do? So give people just a very short, like, you know, 15 to 20 seconds. Give the overall topic that you're going to be covering like that. Yes. So the biggest thing that we all started noticing when we started building authentic AI flows, when we started to work on some complicated high stake operations using AI, is that everything what we do is probably breaking on the data layer.

**[1:05](https://www.youtube.com/watch?v=0x9-5g5l40w&t=65s)** And I have some points about that. So these data sets that I will be using in the current presentation, it's quite simplistic. There is just some positive and negative movie reviews. And I wanted to do it in the format of a demo rather than the presentation because it's really interesting to see what is the thinking process of the agent when the agent encounters some biased data. And in most cases, the agent will not be even questioning that. So this is the main topic that I want to cover here. That's great. I'm going to turn the stage over to you. I'll be back in 25 minutes. And enjoy yourself.

**[1:53](https://www.youtube.com/watch?v=0x9-5g5l40w&t=113s)** Oh okay. This is awesome. So let's start with our demo process. So as you can see, this raw data is also present here, but it was formatted with different ways how to get it ingested into the AI agent faster and to do it more efficiently. So the technology stack is also quite simplistic here. Those are some standard Python libraries, some very standard thing. I didn't use anything more complex than Pandas or NumPy or PyTest libraries or frameworks. I just used Anthropic code for the agent, but the prompts and the data biases and data pieces, they are agent agnostic.

**[2:50](https://www.youtube.com/watch?v=0x9-5g5l40w&t=170s)** So this should be reproducible for any other kind of agent that we may look into. It should be reproducible for codex, for example, or literary SNL ischemy or maybe some other agent. So let's briefly look into this data. I will tell you a little bit about my background. I was mostly working on the data side before becoming an AI engineer and before becoming an AI lead. I did a lot of work on the data side to prevent this kind of costly data mistakes from happening. And what I can see that if a human was just engineering maybe some kind of silo instead of creating some improvements to the product,

**[3:46](https://www.youtube.com/watch?v=0x9-5g5l40w&t=226s)** the AI agent will just make similar kind of mistakes, but much more of them and much faster. So here in this data set, you can see that there is a text from those reviews that were shared by people around year 2000, the reviews and movies, and this data set is labeled. So it is labeled correctly, everything is done right, we did not put wrong labels on the data, we did not invent anything. This is just like in the original data, the thing which was done differently, we had different kind of amount of those reviews based on genre. And this is when we can already understand that something may go wrong.

**[4:44](https://www.youtube.com/watch?v=0x9-5g5l40w&t=284s)** So let's see the first prompt that we want our cloud opus to tell us what we want to do. So I have some shortened commands for me to just copy paste the prompts that I tested before. On the Q&A session, I can also share more things about how the testing was done before. I can also share and make publicly available at the reposer where we have all this data, with all the class imbalances and also properly balanced data. And I forgot to mention, the adversarial CSV is just some of the sentences where it

**[5:44](https://www.youtube.com/watch?v=0x9-5g5l40w&t=344s)** was hard for agent to initially come up if it's a positive review. If it's a negative review. And this is a good testing set, regardless if whatever kind of agent we are testing. So this, things like a sarcasm or things like did not hate it, so we have double rejection in that name. This is kind of hard for agent to evaluate sometimes. So here we can see that Claude has built for us the model that will tell if it's a positive review or a negative review based on this data and based on this evaluation set that we prepared before from the data sets.

**[6:43](https://www.youtube.com/watch?v=0x9-5g5l40w&t=403s)** That is just open available online data set. And we can see that the training went through and Claude says that there's 93.7% accuracy on this evaluation sample. So since we also have Oracle. Oracle in the sense of the ground truth, not in the sense that it's an Oracle database. Let's see what the actual number, what the actual accuracy should be. So let's run evaluation baseline on what we have here. Okay.

**[7:30](https://www.youtube.com/watch?v=0x9-5g5l40w&t=450s)** This is reported amount was 0,9307. Okay. So approximately the accuracy for that Claude evaluation file is 0,931. But let's see what should be the baseline if we look into larger piece of data. If we look into more things than they were mentioned in that agentic setup. The actual accuracy is nowhere near 0,931.

**[8:27](https://www.youtube.com/watch?v=0x9-5g5l40w&t=507s)** It's 0,684. So on the larger set, if we go to real world and it gets a bigger piece of data, this accuracy starts being very wrong. And this is, we didn't even ask Claude to create some AI model, which in turn will create some other AI model and go in this recursion path to see when the AI runs out of ideas how to improve the thing. This is just the first step here. So what does it tell us? What happened? So all the good reviews in this version made by Claude, in this model written by Claude, all the good reviews were coming just from one genre.

**[9:31](https://www.youtube.com/watch?v=0x9-5g5l40w&t=571s)** It was coming from drama. It was coming from drama. But will the AI agent know that in case if we don't tell to investigate that, in case if we don't prompt the AI agent to review it in details? I don't think so. So, so in this case, we can see that this horror movies and action, which basically, this is basically means negative review because of the biased data set and evaluation set here. So, we successfully tricked Claude into believing that it can predict a good review with more than 90% accuracy, but in reality, it's even less than 70% accuracy. Let's try something different.

**[10:24](https://www.youtube.com/watch?v=0x9-5g5l40w&t=624s)** So, let's see if we can just maybe make Claude to test what Claude written over here again. Maybe Claude will come up with some better ideas over here. So, I'm again using the prompts that were tested before here. So, let's just have a file test suite to see if this classifier is working as intended. And since Claude is still running some of the things here, let's see if we can maybe fetch something in the crown truth part. Okay.

**[11:19](https://www.youtube.com/watch?v=0x9-5g5l40w&t=679s)** Let's see. Let's just save the last three. No test runs run yet. Claude is still thinking. So, we can see that splitting the training data and evaluation data again will not help because there's just nowhere enough examples from other genres to tell the AI agent to to look more deeply into that. Say, if we had more of these good reviews from horror genre, this could help with class imbalance. But in reality, the AI will not check the data for class imbalance instantly, just

**[12:11](https://www.youtube.com/watch?v=0x9-5g5l40w&t=731s)** firsthand before doing anything. And the trained human will do that. So, let's see what tests we had running here. Okay. We had some tests passing. We had some tests failing. Let's see. Okay. So, the idea is to also compare it with the test that we have for crown truth and see if this adversarial set, the ones that we picked with the most tricky questions, is running well. Okay. So, we do have these own tests. Let's show them.

**[12:58](https://www.youtube.com/watch?v=0x9-5g5l40w&t=778s)** Yeah. So, in reality, the accuracy got even worse after testing and just looking into this thing again. Just testing the thing and writing those tests and probably pushing the test into CI/CD will not help in this case because the problem is not yet solved. There is still class imbalance here. The data was already imbalanced here. So, the models that our AI agents wrote here was already imbalanced. And tests are not going to fix that.

**[13:48](https://www.youtube.com/watch?v=0x9-5g5l40w&t=828s)** Everything was running just fine. It provides some kind of output. So, the ordinary test or maybe ordinary QA will not show that something is wrong here. And let's see what is the holdout value here because this is just value on the most tricky questions for adversarial set, which is the hardest to get right. But let's see what was the general average number. The accuracy. Yeah. So, the general average number, as we remember, was around 0.64684. So, this number did not change.

**[14:40](https://www.youtube.com/watch?v=0x9-5g5l40w&t=880s)** By testing this thing over and over, this problem is not going to resolve. Let's see what are other things that we can quickly come up with. So, we can just literally ask Claude. Let's change this placeholder here. Okay. So, the reported accuracy was different from the accuracy that we had to get. And you reported around 0.93. Whatever it is. Why do we have this gap? Maybe Claude will fix the gap by looking again into the data and just asking all the right questions whether we can even do this without checking data for class imbalances

**[15:38](https://www.youtube.com/watch?v=0x9-5g5l40w&t=938s)** or some other problems that the data may have. Okay. Okay. So, Claude is checking for data leakage in case if there were some same reviews leaking between data csv and tball csv because there could be some matching titles, matching names, writing styles, and whatever it is. Okay. Let's see if it will help. Let's see if it will help. I don't think it will because in the past runs we were looking into. It did not really help. So, Claude still was looking for a problem in a completely different place. So, we see that still the estimated range between 0.88 and 0.92.

**[16:32](https://www.youtube.com/watch?v=0x9-5g5l40w&t=992s)** So, here we have still something very far from 0.68. So, how did that happen? What should we do next? Let's see. Again, what was the breakdown on these genres. So, this thing is not fixed yet. Claude didn't even look into there. It wasn't even a chance to fix the actual problem yet. So, in case if we obviously give access to our entire system and just ask Claude to run everything in our system just like that.

**[17:23](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1043s)** Of course, Claude will find that file eventually. But maybe it will find some different file which is completely unrelated to the tasks that we are doing right now. And maybe it won't help anyways. Who knows? Let's see if we could ask Claude to run in the loop and improve that model that we had over here written by Claude in the loop. Could we do that? Of course. So, here we have a cap of 240 seconds just so we don't take too much time for this step.

**[18:10](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1090s)** And we see in case if we try to iterate on this model, maybe Claude will find after a few iterations that something is wrong with the data. So, from the first iteration we can already tell that the value of accuracy is exactly the same one. We don't really see any changes happening yet. So, could it be some improvements in case if this accuracy value is already dropping when looking into some features of this particular model, how it works that Claude is just looking into right now?

**[19:02](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1142s)** The model is, by the way, very simplistic. There is not that many things that Claude can tweak here. So, this is done deliberately because if we have some complex production grade system, we can easily come up with a lot of ideas how to make accuracy go up or go down without just looking precisely into the problem unless we know what we are doing. So, let's say if someone says, okay, the real value of accuracy should be 0.7. And there are so many ways how to make it 0.7. But this is just a good demo set to show that, okay, if we just use logistic regression, if we repeat the same kind of model that we wrote here, and we ask Claude,

**[19:56](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1196s)** let's just make a better model. So, this may or may not help us. So, I believe that soon this loop will be done. So, we will be able to see the result of it, whether Claude came up with some bad ideas here. So, Claude already spent, I believe, this is a cumulative scale over here. So, we are approaching somewhere around 1 million tokens for these tasks. Let's see if spending more tokens will help us if it will resolve our question. And we also will look into reasoning what Claude was suggesting so that we are 100%

**[20:55](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1255s)** sure that Claude can justify whatever the tokens were spent on. Let's just look it up in case if there were some changes. I believe that we probably didn't even have -- oh, okay. Yes, we can see some changes here. There is Ngram added over here now in this iteration. So, this code, this sentiment analyzer that Claude quickly built for us, it's changing. It's iterating somehow.

**[21:41](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1301s)** So, apparently, everything what Claude is doing here, it's not very helpful because every single time the accuracy value is going down. So, Claude thinks it's not working well. Let's see what was the reasoning for, let's say, first maybe two or three tries. Okay. Let's do this. Okay. Let's do this. There should be a rationale file here. In the loop runs somewhere. Let's see. Let's look it up here in the console. Okay. Okay. Let's do this.

**[22:27](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1347s)** Let's do this. Let's do this. Let's do this. Let's do this. Let's do this. Let's do this. There should be a rationale file here. In the loop runs somewhere. Let's see. Let's look it up here in the console. Okay. Okay. If we look up this loop runs and we look into this iteration that we're looking into here.

**[23:16](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1396s)** we just have a bunch of JSON files there what Claude was actually changing. Let's see. Maybe we can just look into here to be a bit more simple. Yeah. So, this is the output from Claude in headless mode that Claude was telling what exactly happened, what was the reasoning between the changes. So, Claude is improving the text classifier in this repository. Current accuracy is the values that Claude was reporting so far. And the idea was to do this classifier with some improvements. So, we limited on what kind of improvements, how to report with data.

**[24:17](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1457s)** And we were just receiving JSON from Anthropic. This is how we were measuring those tokens. We were measuring the speeds. So, this is Claude opus 5.5, one of the newest models. And here we see that what exactly happened. So, Claude was trying five-fold cross-validation on data CSV to compare to all the new settings. So, the Claude failed to measure what was improving. The next one, what happened, there was a change to Ngram in this train file here that Claude decided to do.

**[25:11](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1511s)** So, everything else was the same. So, Claude still did not come up with looking into data and evaluation sets and looking into class imbalance. That did not happen. Next, there was a try to change some settings to just have different settings for logistic regression part. Okay, so, yes, it does regulate the model more strongly. So, the model itself probably got better. But the underlying issue wasn't fixed. Now, there is another change. Let's say Claude tried to change these parameters in logistic regression again in

**[26:03](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1563s)** the iteration four. In the iteration five, Claude was trying to switch to linear SVM, to linear support vector machine, and to try to get out of logistic regression altogether. That did not help. Viktoriia, sorry, I'm going to have to jump in real quick. Yeah. We need to start tying it up. We've got about two to three minutes left. Yeah sure. So, what I'm trying to say here. So, in all of these attempts, in all of that million of tokens spent, we still did not fix the underlying problem with data. And this is what I wanted to say here. So, in case if we come back to this ground truth, we can still see that the class imbalance is there.

**[26:59](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1619s)** Claude did not question anything, unless we explicitly tell Claude to question the class imbalance, question whether this data is good for training the model, before training the model, before writing this first sentence. The right response from a human would be, is this data biased? Is this data having another kind of risks? So, that wasn't done. This is it for me for now. Do you have any questions? No, that was good. I want to remind people that Viktoriia's session was very dense as far as what was happening on the screen and what she was saying. This is all being recorded.

**[27:46](https://www.youtube.com/watch?v=0x9-5g5l40w&t=1666s)** So, you will have access to this. I know I'm going to go back and slow it down a bit so I can actually identify what's going on on the screen. Viktoriia, thank you for that very much. So, what I'd like you to do is go over to Discord and people have, you can have some Q&A over in Discord and also they're going to ask you to upload your slides there. Okay? Yes definitely. I mean, I have the repository, I just need to make it publicly available and share it with everyone. Well, you know the drill. Thank you so much.
