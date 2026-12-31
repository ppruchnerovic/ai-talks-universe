---
id: 7LcG6bTGVQ0
title: "Gabriele Monti - How far can $1.50 go? Fine-tuning LLMs and Stable Diffusion on a budget | PyData"
slug: gabriele-monti-how-far-can-1-50-go-fine-tuning-llms-and
conference: pydata
conference_name: "PyData"
category: "Practitioner AI conferences"
edition: "PyData"
year: 2026
speakers: ["Gabriele Monti"]
channel: "PyData"
duration_min: 12
published_at: 2026-12-23T12:18:38Z
video_id: 7LcG6bTGVQ0
url: https://www.youtube.com/watch?v=7LcG6bTGVQ0
youtube_url: https://www.youtube.com/watch?v=7LcG6bTGVQ0
tags: ["Gabriele Monti", "LLM", "LoRA", "NumFOCUS", "PyData", "PyData London", "Python", "Stable Diffusion", "data science", "fine-tuning", "lightning talk", "meetup"]
topics: ["Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: true
---

# Gabriele Monti - How far can $1.50 go? Fine-tuning LLMs and Stable Diffusion on a budget | PyData

**Gabriele Monti**

`PyData` · `PyData` · `2026` · `12 min`

`#Gabriele Monti` `#LLM` `#LoRA` `#NumFOCUS` `#PyData` `#PyData London` `#Python` `#Stable Diffusion` `#data science` `#fine-tuning` `#lightning talk` `#meetup`

[Watch the recording](https://www.youtube.com/watch?v=7LcG6bTGVQ0) · [Conference site](https://pydata.org/)

## Description

Speaker: Gabriele Monti

Lightning talk recorded at the 112th PyData London Meetup on Tuesday 1 December 2026, hosted by Jane Street.
Event page: https://www.meetup.com/pydata-london-meetup/events/317483522/

www.pydata.org

PyData is an educational program of NumFOCUS, a 501(c)3 non-profit organization in the United States. PyData provides a forum for the international community of users and developers of data analysis tools to share ideas and learn from each other. The global PyData network promotes discussion of best practices, new approaches, and emerging technologies for data management, processing, analytics, and visualization. PyData communities approach data science using many languages, including (but not limited to) Python, Julia, and R.

PyData conferences aim to be accessible and community-driven, with novice to advanced level presentations. PyData tutorials and talks bring attendees the latest project features along with cutting-edge use cases.

## Transcript

*1,417 words · source: supa (en, exact timings)*

**[0:04](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=4s)** Round of applause for Gabriele. Can you hear me? Yeah, I think so. Okay, this is a joke. Okay, so my presentation is about fine-tuning large language model and stable diffusion on a budget. So, how much can you do with $1.50? So why I do this basically? Some are my own project and some other stuff I've done for clients and so I want to talk about how to use large language model on a small budget but also on a small hardware. So I have only five minutes, there's a lot of stuff to go through. So I ask you first, have you ever tried this to fine-tune a large language model

**[0:59](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=59s)** or any neural network on your computer? Okay, so there is quite a bit of pee. And read the other question. So when we fine-tune a layer, like the attention layer has got about 4 million weights and the technique I use is LoRA and so how many how many weights are gonna train so I have one million hundred thousand sixteen thousand so the answer is on the next one so basically the trick is LoRA so low-ranking matrices. So what I do is to take the attention layers and I basically you freeze the entire model and this is W0 and you have to find this thin matrices that they are A and B they are low

**[2:02](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=122s)** ranking so they are highly compressible and basically means that every row of the update is just a mix of other row and they come this a and b contain a function that is easily easily found so remember that is highly compressible data so the rank for it means that we shrink it to as much as possible so w0 and then we find a and b and we basically multiply we add a and b to w0 and this is with the the training data that we're going to see next so the first project I did is back in 2023 when the JSON extraction wasn't really part of

**[2:59](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=179s)** the models now comes out as a standard anyway going from messy data to structured data wasn't that easy before and so I did a model that extracts resume CVs to a JSON extraction. So very quickly, I explain how I did. I took 1,000 resume. I labeled them with ChatGPT. Labeling means that you have the resume and ChatGPT wrote the JSON. And I trained with a small model, 2 billion LoRA, sorry, 2 billion Gemma with LoRA on a small GPU for 10 epochs. So, something that is not always clear how LLM works, they are autoregressive.

**[3:57](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=237s)** So you train them on basically data that is the resume, the CV, and then the JSON. and this the pound sign is the the limiter so to know it tells the LLM where to start when you use it you give them the resume and then it will continue from there giving you the JSON so stop me if something is not clear so to do this I spend one dollar fifty two hours on a small gpu 16 really go on local hardware and if you compare this to the cost the T4 cost probably a thousand thousand dollars if you have to run a full model you talking

**[4:53](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=293s)** about this 300k to buy to buy the hardware so this I mean just to give you comparison of what's going on under the hood. This is the second project and this was for a client so we used SDXL, a stable diffusion XL and he wanted a model able to replicate or generate images similar to the V&A open images. So the first image you see is the stock image that comes out from SDXL. So it's not really well refined and it's got watermarks of other stuff.

**[5:50](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=350s)** So we trained with a combination of, this is DreamBooth. plus LoRA and this is the result and if you go and match and look what the images from VNA they are very much like this one so it works and it can generate the images in an accurate form if you want. So here you have DreamBooth which is a technique from Google on top of LoRA. So DreamBooth means you have to label each picture with what is inside the image and you have to put this rare word. It can be TOK. It can be anything you want. But the system then learns to associate the new training with this, the new training basically

**[6:45](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=405s)** with the word. And that's all there is basically. So it's a simple but effective technique. So the third one is a game agent. This is another story. The game agent is a bit more difficult and we see why. So to generate an agent, it needs to go to this reason, act, observe loop. So, he writes, from your prompt, he generates some reasoning, so he generates some steps, he generates the code, he acts, he runs it in the sandbox, observe, and if he runs well, he will, you know, if he doesn't run well, he will do it again several times in a loop.

**[7:41](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=461s)** So I tried the small models to see how small you can go. So Qwen 7 billion, it didn't work basically. So I brought the traces and everything. So small model didn't reason well to generate the games. Gemma was the same. and the first one that started to be okay was a 14 billion model so you can learn a few games but 2d games but not all of them so the cost so there is a major reason that cost 150 and the museum jewellery something like that and the the Pygame agent it was a ten dollars because there's a longer

**[8:37](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=517s)** training and then we see also where I spend the other money for it so these are actually images from the generated game so you learn to do this few okay simple games the thing is a model is 14 billion so is small the the thing is the loop and needs to keep the all context in memory so I ended up using an 80 gigabyte GPU just to write one game and then there is more research should be done on that how to if you can shrink that to a certain level of you because 14 billion it wasn't really enough so the next step is to try a 70 billion model but then what is the context gonna need to fix fix to be to be

**[9:37](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=577s)** in so you need even bigger bigger GPU so another secret ingredient this is distillation and the other time I presented this somebody asked me what is distillation so distillation is take a big teacher so you take the frontier model and you ask them to label, caption and generate examples. So basically it does, now you don't need to do it by hand, so you can use another frontier model to generate the data. So here you have the example. So what I used, Game Agent was Claude plus ChatGPT and so on. Museum jewelry was used for caption and so on. So what's the point of this? You might wonder. And it's a cloud or on-prem? So what is the best? So what's the point of

**[10:43](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=643s)** this doing this. So for a small task, very narrow task, it works very well. So you don't need to use the frontier model and the API calls and all that. You can run this on your local server. The cost of after the training, well the training itself is very cheap and And then there is no API calls and it stays with you forever. And data stays in your machine, never leaves because you run it locally. And the cloud or on-prem, you can do a bit of both. the agent I used eventually because I used a very very very big GPU and a lot of RAM

**[11:39](https://www.youtube.com/watch?v=7LcG6bTGVQ0&t=699s)** I didn't have so I ended up using RunPod which is a cheap GPU service that you can with this many of these these days. Okay, so that is basically it. I hope it was five minutes. So small models, small budget, so you can pick up your task. It's down to your imagination and creativity where you can do these things. And if you want to talk to me about it later, I'll be available. Thank you.
