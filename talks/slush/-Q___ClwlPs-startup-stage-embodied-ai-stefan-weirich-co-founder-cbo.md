---
id: -Q___ClwlPs
title: "Startup Stage: Embodied AI - Stefan Weirich, Co-founder & CBO, mimic robotics | Slush 2026"
slug: startup-stage-embodied-ai-stefan-weirich-co-founder-cbo
conference: slush
conference_name: "Slush"
category: "Business & industry events"
edition: "Slush"
year: 2026
speakers: ["Stefan Weirich"]
channel: "Slush"
duration_min: 11
published_at: 2026-11-26T12:53:14Z
video_id: -Q___ClwlPs
url: https://www.youtube.com/watch?v=-Q___ClwlPs
youtube_url: https://www.youtube.com/watch?v=-Q___ClwlPs
tags: ["Helsinki", "Finland", "Startup", "Pitching", "Scaleup", "Technology", "Entrepreneur", "VC", "Investor", "Tech", "Festival", "Event", "Conference", "Nordics", "Scandinavia", "Europe", "Venture Capital", "Innovation", "Growth", "Business", "Slush 2026"]
topics: ["Enterprise adoption & strategy", "Multimodal, vision, speech & robotics", "Science, healthcare & applied ML"]
transcript: true
---

# Startup Stage: Embodied AI - Stefan Weirich, Co-founder & CBO, mimic robotics | Slush 2026

**Stefan Weirich**

`Slush` · `Slush` · `2026` · `11 min`

`#Helsinki` `#Finland` `#Startup` `#Pitching` `#Scaleup` `#Technology` `#Entrepreneur` `#VC` `#Investor` `#Tech` `#Festival` `#Event` `#Conference` `#Nordics` `#Scandinavia` `#Europe` `#Venture Capital` `#Innovation` `#Growth` `#Business` `#Slush 2026`

[Watch the recording](https://www.youtube.com/watch?v=-Q___ClwlPs) · [Conference site](https://slush.org)

## Description

Stefan Weirich, co-founder of mimic, presents the company's AI models for robot dexterity. mimic's video-action models predict a robot's next move, so it can handle complex, unstructured tasks in manufacturing and logistics.

Slush is the most founder-focused event on Earth, delivering actionable company-building advice while bringing together the who’s who in startups and tech.

Slush will be back on Dec 1–2, 2027 in Helsinki, Finland.

Stay in the loop:
slush.org
x.com/slushhq

## Transcript

*1,954 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=-Q___ClwlPs&t=6s)** [music] >> Good afternoon, ladies and gentlemen. My name is Stefan and uh just like here, I flew out here to Helsinki to talk to you about robots. And the reason why we have to talk about robots right now, today, um is because you have probably seen a lot of really cool videos out there recently of robots dancing and fighting and doing all sorts of really cool things that look very impressive. Now, it's very important to understand about these type of videos that most of what you see here is really uh teleoperated, so remote controlled by a human and the robot copies its movement or it is a simple preprogrammed sequence that we're playing on.

**[0:56](https://www.youtube.com/watch?v=-Q___ClwlPs&t=56s)** And if you want to have robots do meaningful work on their own, it's actually still quite complicated to do that, right? So autonomy is fundamentally the way that it is deployed right now. Still very much unsolved. And obviously you could go about uh programming these robots with specific X, Y, Z coordinates, um following like feedback loops for specific sensors and so on. Uh but this would always cost you a lot of engineering hours like it has been over the last 50 years. Now, uh recently uh people started applying generative models to robotics and as you might know from the language space or the image space, uh generative models need a lot of data to train on. And in robotics it's actually not that easy to get this data. So you'll have pictures like this where companies build entire factories just for humans to

**[1:43](https://www.youtube.com/watch?v=-Q___ClwlPs&t=103s)** control robots to train data to collect uh for these models. Right? Uh so this also doesn't really scale, right? And we we also don't want to do that. Um lastly um even if you manage to train a model with this data, uh the model itself is a somewhat stochastic Sometimes it might work out, sometimes not. And this is fine if you have a chatbot, but if you do stuff in the real world, this can become quite problematic, right? So just because we have a model doesn't mean it's deployable in industry. Now at Mimic, we're working on changing exactly that. So we built foundation models for robotics to predict future actions for a robot in the real world, just like LLMs would predict text tokens. And with this, we want to scale robotics much more like AI rather than

**[2:32](https://www.youtube.com/watch?v=-Q___ClwlPs&t=152s)** conventional automation you've known. To do this, we essentially at Mimic, we we work on three things, right? So we build robotic foundation models, we call them video action models. We train our models from pre-training to post-training. And we have a certain bet on scaling this architecture based on video and world models beyond what you've been able to do with previous VLA approaches. Secondly, we also build a full stack system to deploy these models at best performance, right? And to tap into human data at scale with dexterous robotic hands and wearable data collection devices that we built in house. And with the robotic software stack to make these work really well on any robot. Lastly, we also develop what we call the model harness. That's a software layer that allows us to manage orchestration, success management, remote interventions if

**[3:21](https://www.youtube.com/watch?v=-Q___ClwlPs&t=201s)** anything goes wrong, and interfaces with safety architecture and factory software. So as I mentioned before, right? If we want to train a big model for robotics, we need a lot of data, right? And that's sort of the first problem that we ran into when we wanted to do this. And fundamentally, we were just too lazy to scale tell operation in a data factory like like this, right? So we had to find a clever way to combine different data quantities and qualities. And we ended up with this pyramid scheme quite literally where we build heavily on large-scale video data, right? With video model backbones that we're leveraging to have really diverse pre-training. Latest versions of the models are trained on like 6 million hours of video data, both general video as well as more manipulational video. Um and this is great for diversity, um but it's not quite accurate in the

**[4:09](https://www.youtube.com/watch?v=-Q___ClwlPs&t=249s)** physical world yet. So we also need higher quality data in the real world. Um and that we get from wearable devices. So we developed our own wearable devices um essentially to collect data on humans uh wearing gloves while doing their regular work in factories and warehouses um without requiring a robot to be there. And then only at the very end we do a tiny bit of teleoperation or data that we collect on the robot. Um but really we're really lazy so we're trying to avoid that as much as possible. Right? Now to make all this possible, right? And to make sure that we can align the morphology uh across these different phases of learning um we had to build some enabling hardware to do that. We usually try to own as little hardware as possible, but in the end it turned out to be very useful um to have a certain control over the robotic end effectors that we're using. So we built

**[4:56](https://www.youtube.com/watch?v=-Q___ClwlPs&t=296s)** five-fingered humanoid robotic hands that are less the sleekest, most humanoid design you've ever seen, but much more optimized to have the right level of dexterity, to have the right sensors, the right cameras, um and all the right data uh that we need to train the best imitation learning models for the best policy performance. Um apart from that there's also just optimize a bit more for factory use, right? So we can run a few million life cycles on this. We can bump into it without it breaking. Uh which is quite important if you actually want to deploy robots right? And then uh we have uh the privilege um by doing that ourselves to co-design it and co-develop it with a wearable device that allows us to collect the same quality of data you'd otherwise get in teleoperation um on a human just wearing a robot hand like a glove basically. Right? So this is an exoskeleton that

**[5:45](https://www.youtube.com/watch?v=-Q___ClwlPs&t=345s)** matches the robotic hand design exactly in kinematics, in contact surfaces, in uh sensors, tactile sensors, position sensors, uh in cameras that we integrate to get one-to-one teleoperation quality data without the robot even being there. And this is what we're already deploying in actual factories today to collect high quality data for this mid-training level. Now, this is really just an enabling factor. Another of the key problem that we have to solve is that um previous model architectures weren't actually able to be trained on on video at scale, right? Um so when folks started applying um generative models to robotics, they came up with this architecture that's called Vision Language Action Model. That's sort of the trailing state of the art here. And the Vision Language Action Model fundamentally builds on the Vision Language Model, so a model that

**[6:31](https://www.youtube.com/watch?v=-Q___ClwlPs&t=391s)** understands static images um and static text, right? Um and that can help you a little bit like ChatGPT to understand the semantics of something um what you want to do in a certain task. But it doesn't understand physics and dynamics. And all of this you have to learn on large-scale robotics data. So you're back at that data factory where you have 100 people teaching robots how to do things, right? And there's still someone that we want to avoid. Um so instead we have to come up with entirely new model architecture. And last year we introduced this concept called Video Action Model. And this essentially builds on top of a video model backbone instead of a VLM. And now a video model fundamentally only predicts future frames of video, right? You might have seen this from fake AI videos on social media. Uh they're quite useful, right? I can use this to drop a robot into Central Helsinki with a

**[7:18](https://www.youtube.com/watch?v=-Q___ClwlPs&t=438s)** parachute, for example. Uh allows you to do quite a lot of fun things. Um but even behind that, right? So behind all of this content generation, they have really good internal representations for physics, for dynamics, for how the world behaves, how gravity works, when there's a contact, how the wind interacts with the flag poles in the background, and all these sort of things. And this is really valuable in robotics, right? So we can use all of these representations um and we don't have to teach this from robotics state anymore, right? So we can get away with a fraction of the data on the actual robot. Now, reason why we're doing all of this, right? Is in the end we want to get to better results with less data, right? So we've shown that this with these type of models we can work with about 10 times less data to get to really reliable performance. And even with a single video we can prompt a robot to uh

**[8:07](https://www.youtube.com/watch?v=-Q___ClwlPs&t=487s)** already understand the new task and do something meaningful. And the other thing is that just the overall performance is much better. So by now we're the top performing real-time model on the RoboLab benchmarks so some of the public dominant benchmarks in the robotics space. The other cool thing about this and that's just really for fun is that they're actually quite visual and you can observe these models think to some extent. So the video action model allows us to output either a video or action, right? Obviously at inference time we would only look at generating actions, but what you can see here on on the left side is entirely fake AI generated video of what the model predicts the robot should do next. And on the right side you can see the robot actually executing that in the real world and by now you can almost not distinguish anymore the difference in between the two. All right? It is also something that massively evolved over the last couple of months with

**[8:54](https://www.youtube.com/watch?v=-Q___ClwlPs&t=534s)** increasing video model capabilities. Now all of this is like fun and games that it's all really cool research. It's a really exciting field to work in um but obviously we're also applying this so we deploy these robots directly within industry partners. Um ultimately these type of generative models have the potential to commoditize physical work across different sectors. Um right now we're very much pragmatically focused on using this in manufacturing, in logistics, in industrial multi-shift work that has a real high ROI for our customers when they automate. And we'll work in here with some of our German automotive friends um as well as big industrial manufacturing companies, third-party logistics, wire harnessing specialists and so on. Also working on all of these challenges that conventional deterministic programming struggle with. So everything

**[9:41](https://www.youtube.com/watch?v=-Q___ClwlPs&t=581s)** that's changing positions and orientations of objects, um soft bodies, cables, everything that was too tricky and not predictable before. Now my name is Stefan. Um I have the pleasure to represent here a team of about 60 of the craziest, most talented individuals I've worked with in my entire life which has been a lot of fun. Uh essentially we cover everything across the entire stack from AI research with guys from the Google DeepMind Gemini robotics team, uh robotics software from ABB, from Anybotics, hardware engineering from the Tesla Optimus program, based in Zurich and in San Francisco. And if you want to talk about robots, please come find me after the session. It's been a lot of fun. I hope you enjoyed it. Thank you. >> [applause]
