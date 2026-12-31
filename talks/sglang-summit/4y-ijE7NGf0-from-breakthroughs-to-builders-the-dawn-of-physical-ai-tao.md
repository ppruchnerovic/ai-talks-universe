---
id: 4y-ijE7NGf0
title: "From Breakthroughs to Builders: The Dawn of Physical AI | Tao Chen | SGLang Summit 2026"
slug: from-breakthroughs-to-builders-the-dawn-of-physical-ai-tao
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Tao Chen"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-08T00:40:31Z
video_id: 4y-ijE7NGf0
url: https://www.youtube.com/watch?v=4y-ijE7NGf0
youtube_url: https://www.youtube.com/watch?v=4y-ijE7NGf0
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra", "Multimodal, vision, speech & robotics"]
transcript: true
---

# From Breakthroughs to Builders: The Dawn of Physical AI | Tao Chen | SGLang Summit 2026

**Tao Chen**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=4y-ijE7NGf0) · [Conference site](https://www.lmsys.org/)

## Description

Tao Chen traces the shift in robot learning from instrumented labs to systems that learn from demonstrations and respond to ordinary language. He explains why reliable hardware develops more slowly than models, then shows Dexmate’s Vega robot and its DexFlow approach to teaching skills.

Chapters
00:00 What is changing in physical AI
01:44 Robots outside instrumented labs
03:06 How new sources of data changed robot learning
05:30 From chat to robot skills
07:14 Why software and hardware develop at different speeds
09:00 Building hardware that survives deployment
10:24 Inside the Vega humanoid
12:14 Teaching skills with DexFlow

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,436 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=7s)** Thank you. Hi everyone. Thanks for coming. Good afternoon. So I'm Tao. I'm the CEO of Dexai. Previously I did my PhD at MIT and I started this company two years ago. So here I am. I want to share some thoughts about robotics. So I've been working on robotics for like more than 10 years. And here are just sharing some thoughts. So first of all, I would like to talk about like what's actually going on in physical AI. First of all, of course, like a lot of people have noticed that actually a lot of capital is going into physical AI. You probably see like way more than like way more capital going into physical AI. Like when I graduated, when I was doing my master, when I doing a robotics major, it's like a pretty

**[0:54](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=54s)** non-popular major. Like if you graduated, you don't you don't actually have very good like companies to go to, a lot of them. But now if you graduate as a robotics PhD, you actually got a lot of options because I think people are actually paying more attention. The second thing, if you look at the talents, like how many people are actually starting to working in physical AI. Just giving an example, for example, CARO, which is the top robotics conference, robotics and AI conference. That's actually just happening right now in Austin. So if you look at the number of submissions, actually like it skyrocketed in this year. So you can actually see more talents also going to this industry. So you may wonder like if there's enough capital, if there's enough talents going to this space,

**[1:43](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=103s)** what's going on in this space? So here is some example. So if you look at the left, that's the one of the best robotics demo back in 2018 or 2019. That's from OpenAI. So back then OpenAI used a team and then were able to train an dexterous robot hand to Here the task is just to rotate the cube here. So, if I want to say if I want to rotate the cube to any orientation I specified, can I do it? So, back then there was a OpenAI team that successfully did it, but if you actually look at the setup, you see lots of cameras. In order to do do to do this, it's not like a clean setup. You see so many cameras around the environment just to get it to work. But now, after like six or seven years, now you can look at the

**[2:31](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=151s)** videos on the right. You can see like if you want the robot to take out the trash, it's fully It's very clean. Like you don't see messy cables around. You don't see like environment sensors everywhere. That's actually one of the big change in the recent uh recent wave of physical AI. The robot itself have everything on board. So, it has battery, it has compute, it has models, uh it has sensors. With this, you don't actually need to put a lot of sensors around the environment. And that's actually one of the pain points for traditional industrial automation. And if you look at the robotics companies back in the past few years, you can actually see a few trends. Like every year you probably see like some popular or trendy robotics startups coming out. But if you actually look at

**[3:20](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=200s)** them, they are just uh trendy because actually they use different ways to collect data. So, first of all first wave is simulation data. This is actually pretty old. Like we have been using simulation back in like 2019. Back then we used simulation data to solve the quadruped locomotion. So, with simulation you can actually make the quadruped robot to go hiking like for two hours. That's actually back in 2019. And next wave there's like also teleoperation data, right? Teleoperation is not a new thing. It's been around in robotics for like 30, 40 years. But what it actually make it uh available to everyone is that it may uh people started realizing you can do teleoperation in a very cheap way. So if you can do it in a like a using $1 million, it's not going to be popular.

**[4:08](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=248s)** It's going to be popular because it can be made in like $10,000. So that's actually the second way. The third way is that people realize if you do teleoperation, you still need a robot. You need literally need a robot to collect data. That's not scalable. So now people figure out like let's just remove the robot. Let's just have people to hold the gripper and do the daily manipulation task. So that's a third way. The fourth wave, now people realize, okay, the best way to scale it up probably just use internet data. Doesn't matter if the data is about robotics or not. Let's just use whatever data we have in the in the field. And that's what OpenAI and Anthropic, they are tackling the way they are tackling the robotics problem. And of course, like I don't think that everyone just use one type of data. In the end, people will just use

**[4:56](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=296s)** all of them, mix all of them together. And then if we compare the like the the curve that we have for large language models, so if we see nowadays every few weeks we see a new robot like a large language model released, we will see similar trend in physical AI. Nowadays like it's still in a pretty early stage, but as we see like release of like for example Fable 5.2, GPT Extra 6, they are becoming pretty good in robotics. And we will see more models being released in a much higher frequency. So just to give an example, like for example like GPT-6 or Gemini Akon or Fable 5.2, they have not been specifically trained for these tasks, never. So this is pretty much zero shot

**[5:44](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=344s)** and you can still ask the model to do to control a robot to do something. It's not perfect, but it's pretty amazing as a roboticist to see that something that has been trained on some some other data, it can it can actually train a robot to do something like this. So if you are in a robotics lab, you probably hear that in the old days when people you want to automate something, there's something called fresh student decent. So, when you want to have the robot to tackle something, you ask for one graduate student, work for day and night, work for several months in the lucky time, in the unlucky time probably several years, and that's how you get the robot to do one thing. But now, actually you just you can just chat with the agent and the agent can actually help you to do something very easily. So, I think that's the way that

**[6:32](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=392s)** that's the trend that we are seeing right now. And the other thing is also the about the hardware. The hardware cost is actually actually goes down a lot. Back in 2016, like 10 years ago, if you want to build a general purpose robot, it cost like $2 million. That's very expensive and it's not affordable. You cannot just do even do research on that. But nowadays, if you want to do it, it's actually much much cheaper. It's like 30 times cheaper and this trend will continue. It will become even cheaper. So, actually like there brings another problem is maybe in the next few years, there will be you will see lots of deployments coming out, lots of companies working on deployments. But actually there are some challenges. So, first of all, I think like a few things we I want to mention that one, we always we tend to underestimate how fast

**[7:23](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=443s)** the AI models iterate. Like several years ago, nobody imagined that you can actually using a coding agent to pretty much write very complicated software. People always underestimate. But the other thing is also people overestimate how fast the hardware iteration takes. People always like we have customers who came to us and say, how I want to like have like 10 robots and I ask when do you want it? Tomorrow. Okay, that's not going to happen because hardware iteration actually takes way longer time. And I think there's one point that's probably underestimated is that actually in the next few years, there will be a bottleneck coming from the hardware side. The models will get ready very very fast and there will be more and more deployments. But then who's going to supply so many trust uh trustful robots?

**[8:14](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=494s)** It's going to be a bottleneck for pretty much a lot of the deployments. Because if you look at the hardware development, you need to design it, you need to verify it, you need to test it. And then you need to think about how do you mass produce it. When you build one robot and versus when you build a 100 or 10,000 robots, it's a completely different thing. Because when you are building one robot, you are having your best engineers in the world to assemble it. It's a very It doesn't matter how it takes how much work it takes. But when you are manufacturing 10,000 robots, you are actually asking normal people. You're not asking your best engineers to do it. So your whole manufacturing pipeline needs to be super super simple and robust. And that's actually the uh will be a bottleneck for hardware development. Even when you talk about hardware, there

**[9:02](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=542s)** are lots of things that we actually underestimate. Like you want the hardware to be reliable, you want the hardware to have the high torque density, but also keep the minimal energy uh keep the heat dissipation very good. So a lot of hardware issues. And these are typically the scenes that people underestimate and will become a bottleneck for the next few years if the deployment actually starts happening. And the the other argument is also like people will wonder like why do you even care about building a general purpose robots? If I build a industrial specific machine, like if I know clearly I want to move this stuff from A to B, I can just build a automation machine to do it. Actually that's going to be probably like more efficient in the task from the past

**[9:50](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=590s)** perspective. But actually I think people also over underestimate there's the rights law. When you mass produce something, when you actually increase the capacity by two times, you actually decrease the cost. So in theory you can design 1 million different machines to automate a lot of different stuff for a particular use case. But the cost actually will be much higher because when you design a general purpose robot, you can reuse it. You can use it for many applications. You can produce it in millions of robots, and the cost will be much much lower actually. So here is just like one of the products that we designed. It's actually like a humanoid robot that we have been shipping globally. It's actually being used in many warehouse and factory use case.

**[10:37](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=637s)** It's pretty much like a humanoid robot on the wheels. And we actually do it being a very deep level. So for example, we also designed our own actuator. What does the actuator do? Actuator is the most important part in a robot in a robot, and we do it fully in house. We actually have a pretty good actuator like IP67. What does that mean? It means if you drop it in the water, it will still keep working. Doesn't matter what kind of environment it is. And we the reason why we can do this is because we do it like in house. We build, iterate, and design verify the actuators, everything in house. That's how we can get very fast iteration. In the next few years, we will see many deployment companies, and unfortunately, I think many deployment companies will

**[11:24](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=684s)** be will not have like a lots of a resource. Actually, there will be many small deployment companies because in different industries, people care about service. People care about how good the service you provide. It's not going to be just one company's game. It will be many companies' game, and every company probably just care be the king in their own industrial domain because they know the domain knowledge. They can serve the customer in that industry very well. But it doesn't mean every company needs to start from scratch because that takes a lot of time. So our mission is actually to make this whole process very simple. If you want to do some deployments, you probably needs to do like collect the data, train the model, process the data, train the model, deploy the model, do the free management everything. If you want to do the deployment, you

**[12:11](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=731s)** probably pretty much needs to solve all this problem. And in our platform, we just do it in a agentic way. So even if you don't understand what robot is, what robotics is, you can come to our platform, you can do it in a agent way. Just like nowadays, you can chat with ChatGPT, it will help you build a software application. We are building a platform so that you chat with the agent and the agent help you build a robotics application. So we actually like in the past few years, we have been shipping robots globally. A lot of the big customers, we have been shipping hundreds of robots globally across different nations. And most of the well-known big tech companies in Frontier Machine Labs are actually using our robots. And to end my talk, these are just some examples of how our customers are using the robots.

**[13:00](https://www.youtube.com/watch?v=4y-ijE7NGf0&t=780s)** We have examples from Frontier AI Labs and also deployment companies. One of the reasons why they choose our robots is because it's super easy to use. You don't actually need to know what a robot is. You can just plug in, use cloud, it will be it'll work. So that's what we are doing. Essentially, if you want to do a robotics company, if you want to do deployment in next few years, you don't need to worry about you don't understand robots. It'll be very easy. You can do it very intuitively. That's my talk. Thank you everyone. [applause] [music]
