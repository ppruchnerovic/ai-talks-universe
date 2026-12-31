---
id: Z-cmq_mOCkw
title: "ApprenticeBench: Can Agents Own an Entire Job via Learning on the Job? | Xiang Deng"
slug: apprenticebench-can-agents-own-an-entire-job-via-learning
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Xiang Deng"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-09T18:34:59Z
video_id: Z-cmq_mOCkw
url: https://www.youtube.com/watch?v=Z-cmq_mOCkw
youtube_url: https://www.youtube.com/watch?v=Z-cmq_mOCkw
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# ApprenticeBench: Can Agents Own an Entire Job via Learning on the Job? | Xiang Deng

**Xiang Deng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=Z-cmq_mOCkw) · [Conference site](https://www.lmsys.org/)

## Description

ApprenticeBench gives an agent a construction accounting job that unfolds over time. A task today can depend on a file it changed earlier, a correction from a colleague, or a procedure it learned on the job. Xiang Deng of NeoCognition explains how that setup tests computer use, long-horizon execution, and continual learning together.

Deng compares model performance and costs, examines what happens when access to history or feedback changes, and looks at the gap between using the computer interface and working through other tools.

Chapters
00:00 Giving an agent a construction accounting job
02:02 What the benchmark measures
04:18 How the agent learns on the job
08:00 Working through the computer interface
09:16 Dependencies across successive tasks
10:20 Learning from different sources
11:08 Comparing models and interfaces
13:24 What history and feedback contribute
14:30 Model performance and cost versus humans

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,538 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=6s)** Yeah, uh thanks for having me here today. So, my name is Shang Dun and I'm company co-founder and also CTO for New Combination. I know it's a long day. Hopefully like let's discuss something fun. So, today's topic is where I'm going to talk about a new kind of benchmark that we released. It's called Apprentice Bench. So, the goal for this benchmark is really trying to study can we actually have like these agents continuously to learn entire job. So, I think a lot of people here like work on agents and so far a large chunk of like how we do evaluation for like these agents or like model is their own individual task level. It's like given for example humanities last exam. So, it's really a

**[0:54](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=54s)** typical exam session. Like we go to when we go to school exam is a typical way that how we evaluate people's kind of knowledge and kind of the ability that you give a task and just solve it. However, in real world I think a lot of people here are working full time. The way we in like evaluate an employee in any company is generally like not just by interview. So, over the time you would want to see like how how a person actually grows. Like after one year you do the annual review like how much he can grow the scope, how much he can kind of perform better, more successful and be more efficient in this in this job. And over the year like you see the trajectory of how it works. It also is kind of how just generally like we work. That's why

**[1:41](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=101s)** kind of we call it apprentice. So, we really want to see like whether we can put an agent into a job function and to see how it can learn the full job from kind of someone with very little knowledge, maybe some common sense but know the job very little to someone that can actually execute the whole task. So the in order to develop like this benchmark, we tried to kind of combine several different kind of recipes into the benchmark, which we review as important for any job, especially the digital world that people are doing. So the first part is computer use. The reason we use computer use for benchmarking not kind of we are particularly like we is just the nature is for anyone working in an organization

**[2:32](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=152s)** nowadays, the human interface for all the workers. The interface that people are used to is computer. And the second factor is continuous learning because a lot of the nuances and like the rules and things in a company actually happens in a continuous fashion. You kind of do something wrong, you get feedback and you know how to do it better the next time. And the third part is the extremely long horizon execution. We have seen like encoding agent for example, you know maybe you have a task that we will run overnight. That's very typical, like over like 10 10 hours or so. However, in in real world, usually it's kind of every week you need to do something. By every month end you need to do something. And you go through like the whole year to see how you kind of progress and learn. So this is how we designed it. So we anchored

**[3:20](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=200s)** the benchmark in real world constructing accounting kind of task. So we have kind of a mocked company that is trying to hire some kind of accountant to help them close the book every month. And the setting is concluded of like many kind of edge cases. There are missing or incorrect data. There are late submission from your vendors. There are changing like tax rules. And the agent need to go beyond the fixed workflow and really need to work with different stakeholders trying to kind of manage the the PM from the internal team or like trying to merge to the external vendor and learn kind of like how things are changed. And uh finally the environment itself changes. Like maybe there's something happens and your tax rule uh

**[4:09](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=249s)** changed or like the approval need to be changed and then your agent need to be able to adapt to that change uh quickly. Okay. So let me quickly show you like how it uh works here. Uh Okay. Yeah. Yeah. So here uh we are showing kind of close fable uh doing uh doing the task. I will quickly Yeah. So on the left you can see uh we have the interface which is a GUI and on the on the right you can see uh it's kind of the kind of right now it's fable like trying to completing the task. It need to find historical examples of how kind of this

**[4:58](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=298s)** company complete like these billing process or comparable process in the past and then try to apply this to the current current week. So I won't play the hosting here but from the bottom left you can see even though it's just a single account payable task fable actually takes 30 minutes to complete. And in a typical company you will have like maybe 10 to 100 of like different peers every every month that you need to process. Although this task looks simple but still it's because the way we set it up it's still kind of quite challenging for even the frontier models. Okay. Yeah. So before earlier that I showed like one example of like

**[5:46](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=346s)** completing one task the next thing is kind of the overall setup. As I mentioned one key factor we want to measure is continuous learning as how we can put the agent in some kind of environment and measure its progress over the over time. So this is the overall setup here just like a human. So hire someone, uh you will help them to go through some like uh uh boot camp. So you are presented to uh to the uh to the employee a lot of kind of historical examples about like how you uh how your company processes in the past. Uh they will give some general instructions and company handbooks about how to do these things. So the agent can kind of learn these historical example and then go through the next phase of like hand-on mentoring. So during the hand-on mentoring phase, the agent will

**[6:36](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=396s)** kind of get receive immediate feedback at every turn. It's kind of you just hire the intern and you like sit side by side with him and pointing out every single uh like mistake that it's trying to uh it's making. And after some period, so here we are struck by months. So after like one month, we gradually be more and more hand-off. So what it means here is the feedback that we are given to the agent. So we will move from kind of very detailed uh hands-on uh feedback and kind of directly telling the rule compared to kind of more sparse reward, just telling the agent, okay, you are wrong. And the agent need to figure out like how to get corrected. And it will proceed until until this

**[7:24](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=444s)** like the November. So in this sequence, we are in this specific instance of parent bench. We are simulating a whole year. So it's like 12 12 months and we are splitting it into like these different phases. And in every month, you agent will receive several task instance that they can learn and gather feedback. Okay. So now let's talk about kind of the core challenges. So the first is computer use. So computer use itself, I think I'm not sure how many people here worked on computer use. Early days of computer use, a large challenge is still kind of like just how to figure out like what screen what the GUI is about. Like how do I know like which button to click. However, I think nowadays like with all the improvement of models, we have

**[8:12](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=492s)** gradually over overcome that that part. Like the model see a lot of screen nowadays and the grounding itself is not challenge. However, another thing comes up now, which is the extremely long context. So imagine like on this screen, if the this software provide a good API, maybe filling like post a beer or like fill a beer, yes, just like one API call. You just fill in all the parameters and issue a call that's the end of it. However, in a real world in this software, usually it's kind of 100 ish fields that you need to fill in and for model, it's even more challenging. I need to first click and need to type and like very notorious. That's why you can see here for like these models, even for a single task, it usually take range from like close to 200 to even 400 steps. And then

**[9:02](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=542s)** it actually comes in that your kind of context is full of like these individual tiny steps and every step is some screenshot with some reasoning which make it very hard for the model to to learn, especially kind of weaker models. The second task is extremely long horizon execution and kind of the shared state and the dependency. So the mainstream the mainstream evaluations nowadays, on one hand, we have moved from kind of single shot QA, like you have a question and you get answer to more deep and complicated task. But still that a single task instance. You may be take like 100 steps in this task, but that's every task is independent. So task A, B and C can be evaluated in independent

**[9:50](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=590s)** run in parallel. However, in our case, kind of it's a stream of dependent tasks. The later task depend on the learning of the earlier earlier tasks. So each individual task is 100 steps. And if you have 100 tasks, the whole horizon of like what you need to learn and when you need to keep in the context and when you want to move into other forms of knowledge or learning will be can accumulate over time, which is which makes it much more challenging. Yeah. And here like in our setting as I showed earlier, so we are trying to model continual learning from heterogeneous sources. So it's not just a binary feedback. We try to mock the different scenarios that you might face when trying to kind of deploy agent into our company. So the first part is people

**[10:41](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=641s)** will usually have some historical samples, historical peers, like examples from past human recording. And the second part is kind of like the human in the loop simulation of someone will be kind of reviewing your work and give more targeted guidance and to see how the interaction would work. Yeah. So I have showed most of the kind of those setup. Let me show some experimental results as well. So first is what we noticed is that apprentice bench even in the kind of the current version, we are already seeing very strong differentiation across the model families. I think that's one thing we have concerned is kind of whether the task will be too easy or like the task is

**[11:30](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=690s)** saturated per se. On the one hand, I think when we work on it, bad thing is we do see like Fable and Astro is already very super good at the the task. They can get very high performance close to 60 and 70. However, you can see some other models, for example, the open source frontier like Kimi K3 is still below 20%. We also have updated the leaderboard today, which we added a bit more kind of more recent models, but we are still seeing a strong differentiation. For example, I think Oppo 5.5 is still very strong. Gemini surprisingly it's actually catching up and especially uh in the efficiency front, but there's also other models that still kind of seem to

**[12:17](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=737s)** struggle in this uh learning phase. Okay, the second part is about uh computer computer use. Uh over the time, I think a lot of times like we debate about like whether we should do computer or whether terminal is the only thing that uh you need. Uh good thing is actually we're seeing like the core task uh task shrinks at the frontier. Uh despite the challenge in terms of managing the long contact, managing all the screenshots and how to operating on the GUI, we're seeing a huge improvement uh in the in the recent models. So for earlier model like GPT and Sonnet, we can see a huge gap whether you give it a proper interface like API or like you just let it use GUI. However, for some of the frontier

**[13:05](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=785s)** model, we are already seeing that sometime it even performed better in input because the GUI interface usually actually encodes more kind of knowledge and prior about like how to more efficiently operate in this job compared to the API, sometimes it's kind of more poorly designed. Yeah, and the next thing is about kind of learning from history and feedback. Here like we show some ablations of like what the the model whether the task is challenging enough or like whether the learning is actually needed. So in our case, uh a smart noise novice, for example a fable, with just its prior knowledge about how to do accounting in general, uh it only has like very low success scatter rate. So this is indicates that

**[13:53](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=833s)** it's only given the handbook and kind of some general rules but no feedback at all. However, once we start to give historical examples about like how this task is done and we give it kind of some online mentoring and feedback, it quickly kind of performs quickly jumps. So we are already seeing like these new models start to exhibit these kind of capability of doing the so called self improvement that the more example and signal that you provide they can actually learn on the fly. Yeah. So I will skip this. So this is the overall result. So as you can see in our case we also do the human tester like we find we find some kind of experienced accountant.

**[14:40](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=880s)** Usually actually surprisingly they can only get about like 50% We talked with them more. It turns out to be very challenging for human to sit there and staring at kind of 100 beers for kind of for 12 hour. However for agent agent agent agent like the model's patience is unlimited and they can be very kind of extremely helpful and we can see like the kind of the frontier. At that time it's already Gemini but I think nowadays Gemini carbon is even further on. Okay I think we are at time here. So I will stop here. So feel free to find more information on like our website. We are also hiring so

**[15:28](https://www.youtube.com/watch?v=Z-cmq_mOCkw&t=928s)** I'm happy to kind of chat with anyone offline. [applause] >> Thank you.
