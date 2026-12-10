---
id: oF9eNQxfhuQ
title: "Startup Stage: AI Sovereignty - Jaroslav Beck, Co-founder & CEO, BottleCap AI | Slush 2026"
slug: startup-stage-ai-sovereignty-jaroslav-beck-co-founder-ceo
conference: slush
conference_name: "Slush"
category: "Business & industry events"
edition: "Slush"
year: 2026
speakers: ["Jaroslav Beck"]
channel: "Slush"
duration_min: 9
published_at: 2026-11-27T08:22:31Z
video_id: oF9eNQxfhuQ
url: https://www.youtube.com/watch?v=oF9eNQxfhuQ
youtube_url: https://www.youtube.com/watch?v=oF9eNQxfhuQ
tags: ["Helsinki", "Finland", "Startup", "Pitching", "Scaleup", "Technology", "Entrepreneur", "VC", "Investor", "Tech", "Festival", "Event", "Conference", "Nordics", "Scandinavia", "Europe", "Venture Capital", "Innovation", "Growth", "Business", "Slush 2026"]
topics: ["Enterprise adoption & strategy", "Governance, ethics & regulation"]
transcript: true
---

# Startup Stage: AI Sovereignty - Jaroslav Beck, Co-founder & CEO, BottleCap AI | Slush 2026

**Jaroslav Beck**

`Slush` · `Slush` · `2026` · `9 min`

`#Helsinki` `#Finland` `#Startup` `#Pitching` `#Scaleup` `#Technology` `#Entrepreneur` `#VC` `#Investor` `#Tech` `#Festival` `#Event` `#Conference` `#Nordics` `#Scandinavia` `#Europe` `#Venture Capital` `#Innovation` `#Growth` `#Business` `#Slush 2026`

[Watch the recording](https://www.youtube.com/watch?v=oF9eNQxfhuQ) · [Conference site](https://slush.org)

## Description

Jaroslav Beck, co-creator of Beat Saber and now co-founder and CEO of BottleCap AI alongside word2vec creator Tomas Mikolov, presents an efficiency-first approach to language models. BottleCap AI builds smaller, faster LLMs for real-world business uses where speed and cost matter as much as capability.

Slush is the most founder-focused event on Earth, delivering actionable company-building advice while bringing together the who’s who in startups and tech.

Slush will be back on Dec 1–2, 2027 in Helsinki, Finland.

Stay in the loop:
slush.org
x.com/slushhq

## Transcript

*1,186 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=6s)** [music] >> Hello, good afternoon. I'm Miroslav Beck, co-founder and CEO of And we are European research lab who is focusing on making AI models radically more efficient. And why the efficiency is such a big deal, I will show you right now. So this is we call it the bill. This is actually up-to-date data from Open Router and you can see here that this is how many tokens are being spent. And you can see it's growing fairly quickly. Actually, fun fact is that in February

**[0:55](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=55s)** this year it was first time when agents overtook humans in token spent because agents are really proactive and doing all sorts of loop. Actually, Goldman Sachs is predicting that by 2030 the token spent overall will increase 24 times. If I should bet my beer, I would say it's closer to 50 times, but we'll see. Why actually this is a big deal? There is one, I would say, problem hidden behind it because, like as you know, we have quite already shortage with GPUs to meet such a demand. But you can still build factories. The

**[1:43](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=103s)** thing what you can't build that fast is power grid, the electricity, the grid which is not being necessarily built for the AI boom we are experiencing right now. And for that the efficiency is absolutely crucial because we basically need to make AI what you can send to already existing data centers with already existing hardware and hopefully make it multiple times more efficient so you get more compute from it without changing the hardware which is already being installed. Uh so what we as a research lab are doing about this uh so we go layer by layer. One thing what we actually are doing is uh working on post training of the already existing

**[2:31](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=151s)** models and first thing what we did is uh something what we called thinking cap. Uh we took Qwen 3.6 which is on the right and post train it in the way that it's much more token efficient. Uh it's on the left. It's actually on average two times more token efficient without losing the accuracy uh which is pretty big deal. Uh with that you can do much more and complex task for agents but more harder questions you actually ask the better improvement you get. Actually we tested it and if you take one GPU from NVIDIA or uh other manufacturers and run it for 20

**[3:20](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=200s)** minutes uh by shortening the reasoning uh you free up GPU memory which means that you can actually shoot many more AI request towards that GPU and in this case you can get 4.7 time more work from the unit which is very important for example if you are running inference business and overall therefore by making by having efficient model you also making the whole stack more efficient. And right now the thinking cap it's not just theory uh you can try it on hugging face right now and uh the technology what we develop it's not working just on Qwen models it works on NeMoTron from NVIDIA It works on Gemma from Google and basically every open model we tested, which is out

**[4:08](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=248s)** there. Right now on Hugging Face it has more than 3 million downloads, so feel free to test it. One interesting thing what we actually find out, well post training these models is that the models are not behaving the same. And we find out that there are certain questions especially in politics and economics which just like every model is responding differently. And for us to understand it really we needed to build ourselves a tool which measure what happened with the model after it was trained on internet scale data. So we actually see how the some opinions in the model shifted compared to the internet's internet base.

**[4:54](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=294s)** And the tool you can try yourself. It's on our website and it's called AI Scan. We are also able to take the model and untrain whatever shifts you don't want to be there. So apart post training what our lab is actually doing novel algorithms. We started with this and it's a big part of the efficiency. We actually managed to create algorithm in mid 2025 which speed up the training of the model almost two times, which means that you when you start training a model you get to like final final model two times faster which is pretty big deal in case you are training like the giant

**[5:41](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=341s)** tech models what you see from the frontier labs. And we are continuing developing this algorithm. So who is actually behind this? Who who is behind the lab? And you may know name Tomas Mikolov. He created word to vec, work on fast text. He was back there in Google Brain, then Facebook Research. And I met Tomas in 2019 when I was creating my first company, which is called Beat Games, and we created VR game. Some of you may know, it's called Beat Saber. You are cutting cubes in the in the rhythm of the music. And at the time we were really looking into AI and how this can help with the game.

**[6:30](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=390s)** Later on Beat Saber was acquired by Meta, and that's how I met Tomas, and we started to chat how actually AI can impact the future. And back then it was very clear that AI is going to be one of the most important revolution in our lifetime. And during that time, actually David Herel was Tomas's student who was focusing on novel architectures and LLM efficiency, and we decided that we will form the company. But we spent a lot of time in US with Tomas and we didn't know if Europe is actually the best place to found the research center of the scale what we are actually thinking about. And some of you may seen this meme. And when we saw it, it actually make us little angry,

**[7:20](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=440s)** [laughter] but also motivated at the same time. So we thought how crazy it will actually be, you know, if we would take this narrative and start owning it and hopefully improve it in the future. So we called ourselves Bullseye We incorporated in Europe. And we raised seed round early this year to from 20 VC and amazing group of founders and other VCs to really start pushing for the frontier of efficiency in Europe. So what's next for us? I would say as in gaming industry is commonly said, the final boss of

**[8:09](https://www.youtube.com/watch?v=oF9eNQxfhuQ&t=489s)** efficiency, the hardest part. And like it is very important if we truly want Europe to dominate in AI, there is simply no way that we can outspend everybody. It's not not going to happen. So how are we going to do it? I think that we really need to rethink the mathematics behind the technology itself. And I hope that I will be able to meet you all next year and talk a little bit more about it. Thank you so much. Take care. >> [applause]
