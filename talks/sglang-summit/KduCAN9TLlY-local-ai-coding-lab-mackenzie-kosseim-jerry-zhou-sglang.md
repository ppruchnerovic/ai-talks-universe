---
id: KduCAN9TLlY
title: "Local AI Coding Lab | Mackenzie Kosseim, Jerry Zhou | SGLang Summit 2026"
slug: local-ai-coding-lab-mackenzie-kosseim-jerry-zhou-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Mackenzie Kosseim"]
channel: "LMSYS Org Official"
duration_min: 113
published_at: 2026-12-10T22:47:03Z
video_id: KduCAN9TLlY
url: https://www.youtube.com/watch?v=KduCAN9TLlY
youtube_url: https://www.youtube.com/watch?v=KduCAN9TLlY
tags: []
topics: ["Coding assistants & agents", "Inference, serving & GPU infra"]
transcript: true
---

# Local AI Coding Lab | Mackenzie Kosseim, Jerry Zhou | SGLang Summit 2026

**Mackenzie Kosseim**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `113 min`

[Watch the recording](https://www.youtube.com/watch?v=KduCAN9TLlY) · [Conference site](https://www.lmsys.org/)

## Description

Mackenzie Kosseim introduces local AI hardware, then Jerry Zhou runs Qwen3.8-27B with SGLang on a cloud-hosted RTX PRO 6000. The lab uses a coding agent to diagnose a chunked-prefill bug, build a playable game and inspect GPU use during generation.

Chapters
00:00 Local AI with NVIDIA
00:50 Personal, companion and shared machines
04:24 Frontier models on a desktop
08:04 Developer tools for local inference
11:53 Jerry Zhou introduces the coding lab
14:13 Setting up the GPU instance and downloading the model
32:34 Live walkthrough during network setup
53:20 Checking the image and model downloads
56:48 Speculative decoding
01:04:59 Testing the inference endpoint
01:09:16 Diagnosing a chunked-prefill problem
01:16:27 Using the local coding agent to repair the implementation
01:23:26 Verifying the fix
01:24:28 CUDA graphs and overlap scheduling
01:37:52 Playing the agent-generated game
01:40:32 Inspecting GPU utilization

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*7,257 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=KduCAN9TLlY&t=7s)** And uh we are going to try and get the Wi-Fi sorted here for you all, but in the meantime, we're going to get started and just kick off the discussion today and hopefully we can get the Wi-Fi fixed by the time I wrap up here. Sounds good? Okay, awesome. So, good afternoon, everybody. My name is Mackenzie Kasim. I am a software product manager at NVIDIA and I focus on inference on local AI hardware. So today, I'm going to spend some time talking with you about what is local AI, why you should care, and why it's important. Provide you a little bit of insight into NVIDIA's local AI hardware and we'll get you started on the workshop. So, first off, let's all level set on what is local AI. The most simple

**[0:56](https://www.youtube.com/watch?v=KduCAN9TLlY&t=56s)** definition to me is any device that you can power from a standard wall outlet. And there's really three key categories of these devices. The first is personal machines. So think about your laptops that you guys all have on your desks or a standard desktop. You can download a local model and be up and running with the same machine that you use for your everyday tasks. The other category is companion devices. So think of this as a smaller device that maybe powers one, two to three people. And it you can offload that AI compute from your primary device to a dedicated piece of hardware, but still power it from a standard wall outlet. Now, scale it up one more time and you have a team machine. This is almost like a mini server, but you can have everyone from

**[1:45](https://www.youtube.com/watch?v=KduCAN9TLlY&t=105s)** your team point their local primary devices towards that endpoint. So rather than having everyone set up their own companion device, you have a shared companion device that runs at a larger scale for your team. And why would you run local? We all are very comfortable running in the cloud, and there's a couple key benefits that really drive home the benefit of running a local AI. The first and foremost is privacy. So your data, whether it's your personal data or your company's data, stays on your device and your network. The second key advantage is connectivity and availability. You don't have to worry about internet connection or even the status and uptime of your endpoint provider. I think we've all been in that situation where we have

**[2:34](https://www.youtube.com/watch?v=KduCAN9TLlY&t=154s)** a flight and are dependent on the Wi-Fi to get some work done. It's a little rusty, and then there you go, you lost 5 hours. With local AI, that problem goes away because you have the model already downloaded on your machine. The second key benefit is faster actions. So this is when you have your agents and your data co-located. You don't have to worry about data transfer as much. You're able to get things done faster, iterate faster, and you don't have to worry about that data exchange. And finally, token usage and token spend. We'll talk about this a little bit more in the coming slides, but with local, you pay for the hardware once and then you don't have to pay for any subscriptions or any token usage. So this allows you to experiment and to power agents. And what we're seeing is that 2026 is

**[3:25](https://www.youtube.com/watch?v=KduCAN9TLlY&t=205s)** really the year of agents. We're all feeling it. We're all using them, and we're really seeing what we're calling a tsunami of token usage within the ecosystem. On the left, you see the popularity of open source projects that were very popular and and trending right now in terms of open harnesses. So OpenClaw, Hermes, and Pi have skyrocketed. All these projects just launched earlier this year, and they're already surpassing popularity on GitHub than staggered well-established projects like Linux and PyTorch. On the right, you can see token usage in terms of humans versus agents. And it's just ballooning and you see the exact hockey stick and that momentum is going to continue. Agents use more tokens than traditional chatbots. They reason, they

**[4:14](https://www.youtube.com/watch?v=KduCAN9TLlY&t=254s)** do tasks, they actually help us get things done. And this is where local can really help to offload some of that cloud spend because you're able to take some of those tokens and run them locally. Another key inflection point that's really making local AI grow in popularity in 2026 is model intelligence. Earlier this year, in April 2026, Anthropic launched Claude Opus 4.7 Max in conjunction with Claude Haiku. And this really defined what we all know today as frontier or the baseline of useful AI. Now, fast forward a couple of months, in August, we had Quint 3.8 Flash Next launch, an open source model that can be run on local hardware that is equivalent intelligence.

**[5:02](https://www.youtube.com/watch?v=KduCAN9TLlY&t=302s)** So you can run this on a DGX Spark and be able to get the exact same intelligence of what we were calling frontier just 4 months ago. Now, you might be saying, okay, McKenzie, that's cool, I get it, but frontier models are continuing to grow and get faster and more intelligent. This is true. Don't get me wrong. We have Opus, Fable, we have uh Astra that are incredibly intelligent models, and these are going to continue to grow in intelligence. However, if you look at the average quad account, most people are using Claude Sonnet for most of their day-to-day tasks, which is equivalent to 13.8 Flash Max, which really begs to the point that there is a world for hybrid. You do need those crazy frontier intelligent models for some tasks, but probably not every task. So you can have a lot of the

**[5:50](https://www.youtube.com/watch?v=KduCAN9TLlY&t=350s)** comparable intelligence with local hardware and open weight models today. Now, let's talk a little bit about some of the hardware options that we have to offer at Nvidia. The first is DGX Spark. And if you haven't already checked out the hardware display in the expo area, I definitely recommend you do. We have some DGX Sparks on display there. And these are our first type of companion devices. They have 128 gigs of unified memory, and as I mentioned, can run Quantum.8 next. You can also scale up with your DGX Sparks. So we have on display uh two DGX Sparks connected together. You essentially connect two cables on the back, and then now you've doubled your capacity. If you want more, you can scale to four, and we actually have some people that

**[6:38](https://www.youtube.com/watch?v=KduCAN9TLlY&t=398s)** are running eight DGX Sparks now to power larger models or to take a smaller model and run it faster with parallelism techniques. The other category of devices is RTX workstations, and that's what we're going to be playing around with today in the workshop. You can buy a single RTX work pro workstation and plug it into a a single RTX Pro card and plug it into a workstation, or you can start at two or four is kind of our max that we support today. On two RTX Pro workstations, you get 192 gigabytes across the PCIe slots. And if you have four RTX workstations, you get 384. Now the final category of devices is really this team machine that I talked about in the beginning. And this is DGX

**[7:25](https://www.youtube.com/watch?v=KduCAN9TLlY&t=445s)** Station. DGX Station is truly the big the largest supercomputer that we have to offer, and it brings data center class compute to your desk. So you guys are all familiar with GB300 and V100. DGX Station is the exact same chip. We took a single GB300 and put it inside of a machine that you can plug into your wall. It has self-enclosed liquid cooling, beautiful design, also on display here today, so go check it out. And you can scale up to two DGX stations with just some cables on the back to double your capacity. Now developing on NVIDIA is not just about the hardware, it's also about the software. And our software ecosystem is incredibly strong and we've built it

**[8:13](https://www.youtube.com/watch?v=KduCAN9TLlY&t=493s)** over many years. At the foundational level layer, it starts with CUDA. We have over 100 CUDA-X libraries that are open source and available for you to use. We partner very closely with the different frameworks like SG Lang and Radix Arc in order to make you use those CUDA libraries in a useful way for your domain. And the other key advantage that you have with working with NVIDIA is you know that you'll have access to the latest models on day zero. We partner with the frontier labs to get them up and running on our hardware from the get-go. And finally, coding agents. So we talked a little bit about Pi, OpenCola, there's also GitHub Copilot and many others that are coming out and we partner very closely with them in order to make them run great in the AI accelerated on

**[9:00](https://www.youtube.com/watch?v=KduCAN9TLlY&t=540s)** NVIDIA. So, now that you understand local and what it's all about, it's time to play around. Today we're going to be using NVIDIA Brev. Brev is a platform that allows you to rent and access GPUs. So we're going to play around with an RTX Pro 6000, the same type of GPU that we mentioned uh fits inside the workstation, but accessible to you via the cloud so you can play around today. And thank you very much, guys. >> Thank you so much uh Mackenzie. So, um has anyone successfully connected to the Wi-Fi yet? So, if not, I would uh try to see if

**[9:59](https://www.youtube.com/watch?v=KduCAN9TLlY&t=599s)** anyone can like connect to their phone's data plan. Yeah, don't don't worry about it. We're not going to download the model into your laptop, so it's not going to use a lot of data. Um so we're just going to like connect to a remote SSH endpoint and that's kind of all about it. So um if you cannot connect to Wi-Fi, just try to connect to your phone instead. So I think the NVIDIA team only has like

**[10:49](https://www.youtube.com/watch?v=KduCAN9TLlY&t=649s)** 30 rough codes, which is basically the credits you can use to launch the cloud GPU instance. Um so we'll probably like we are way over capacity, so we want like you guys to like team up and work together. Welcome to the uh local LLM workshop. I want to say before we get started that um I actually worked at NVIDIA between 2020 to 2025 and uh Jensen is actually the greatest

**[11:38](https://www.youtube.com/watch?v=KduCAN9TLlY&t=698s)** CEO I've ever seen. It's uh unfortunate what has happened like during this week, but uh I wish NVIDIA continued success in the years ahead. With that said, um let's get started. So my name is Jerry and I'm currently working at Microsoft AI uh focusing on training efficiency and numerics across both pre-training and post-training. And uh when NVIDIA released H100 last year, followed by the RTX Spark this year, I actually led the effort bring SG Lang to these new devices. Um since since then, we've seen a growing community of developers basically running open source models locally with SG Lang on these devices, which has been really exciting to see.

**[12:27](https://www.youtube.com/watch?v=KduCAN9TLlY&t=747s)** And that brings us to this workshop, which is about local AI. Now, um ideally, we'd love for everyone to get their hands on the actual hardware, but since it's not practical to bring dozens of high-end GPUs to the venue, I will be using cloud GPUs instead. Um the GPU we'll be using today is the Nvidia RTX 6000 Blackwell edition, which is a popular choice to run local AI model because it has the performance of an RTX 6090 and with 96 gigs of VRAM. That's enough memory to run some fairly large language models on a single GPU. So, even though our GPUs are hosted in the cloud today, everything we're doing is designed around the idea of local AI. We'll be running an open source model ourselves, namely uh Qwen 3.8,

**[13:17](https://www.youtube.com/watch?v=KduCAN9TLlY&t=797s)** um using SG Lang as the inference engine without relying on any external AI APIs. And uh rather than just showing you how to launch a model and stop with it, we want to make this workshop a little more interesting. Um we're going to put you in a realistic engineering scenario where something has gone wrong and your job is to use a local locally running AI model to figure out what happened and fix it. So, you'll not only just learn how to run a large model locally, but also get a chance to see how useful these models can be for real world software engineering tasks. Yeah, so with that out of the way, I'd like everyone to open this short link on the screen. So, it's uh yb.sp/w. Um this link will take to take you to the um GitHub repo um that hosts the uh workshop contents.

**[14:07](https://www.youtube.com/watch?v=KduCAN9TLlY&t=847s)** And I and I want everyone to start working on it. Um So, in step one, you'll basically connect to the NVIDIA Bright um service, uh create an account, uh load up the uh credits, and then create an uh create an instance to kick off the download of uh SG LAN Docker image and the LM weights we'll be using today. So these are pretty large downloads, so they'll take a little while. Um once you've completed step one, you can uh continue on uh to step two. In the meantime, um if you have any questions, just ask me or other staff. >> All right, so your codes are individual.

**[15:45](https://www.youtube.com/watch?v=KduCAN9TLlY&t=945s)** They can't be shared across uh folks, but if you do not have a code yet, please raise your hand. I have a few extra, and I will come over and hand them to you. Just keep your hand up, and we'll make our way. >> Yeah.

**[18:28](https://www.youtube.com/watch?v=KduCAN9TLlY&t=1108s)** >> Yes. >> So >> Yes. >> So let's >> Hey.

**[20:39](https://www.youtube.com/watch?v=KduCAN9TLlY&t=1239s)** >> Yeah. There we go. How are you? >> Oh.

**[22:23](https://www.youtube.com/watch?v=KduCAN9TLlY&t=1343s)** >> yeah yeah

**[24:33](https://www.youtube.com/watch?v=KduCAN9TLlY&t=1473s)** >> Use this. >> Can you bookmark this keeper?

**[26:17](https://www.youtube.com/watch?v=KduCAN9TLlY&t=1577s)** >> Uh yes. >> Okay. Uh SG >> SG >> Yeah. dash lang and space uh V Victor S Sam. He is a piano. And it's a Nancy 61. Yeah, try now. Oh, sorry, there's a dash. Yeah. Hey. Very good. Thank you.

**[27:35](https://www.youtube.com/watch?v=KduCAN9TLlY&t=1655s)** >> Hi. >> Yes. >> That's right.

**[30:30](https://www.youtube.com/watch?v=KduCAN9TLlY&t=1830s)** >> Yeah, the internet. >> Yeah. Yeah. I happen to

**[32:34](https://www.youtube.com/watch?v=KduCAN9TLlY&t=1954s)** >> So, I think uh part of you has already been able to get the instance up and running, but part of you are still suffering from the network issue. So, if you're still uh having network issues, I'm going to demo it live on the TV and I'll explain it along the way so you can uh if you are still unable to work it out yourself, uh we can work it out together. >> I don't know what to do.

**[35:22](https://www.youtube.com/watch?v=KduCAN9TLlY&t=2122s)** >> 哦， 你 现在 要 问 AI >> the

**[36:48](https://www.youtube.com/watch?v=KduCAN9TLlY&t=2208s)** >> So, uh I just got a >> So uh I just got a instance myself and

**[38:51](https://www.youtube.com/watch?v=KduCAN9TLlY&t=2331s)** I'm pulling the docker image right now. And hopefully after a few minutes we can get started. >> Yeah.

**[42:01](https://www.youtube.com/watch?v=KduCAN9TLlY&t=2521s)** >> Well, I guess so. >> So, uh >> I can

**[45:03](https://www.youtube.com/watch?v=KduCAN9TLlY&t=2703s)** >> Yeah. >> Good.

**[47:26](https://www.youtube.com/watch?v=KduCAN9TLlY&t=2846s)** >> 我們 還有 兩個 >> 他們 左右 這個

**[48:57](https://www.youtube.com/watch?v=KduCAN9TLlY&t=2937s)** >> yes >> 快 快 >> 在 這

**[53:42](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3222s)** >> So uh on my side, I've already Although it's pretty slow, I've already um downloaded the Docker image for SLM, and right now it's downloading the model. The model is uh tens of gigabytes. Should finish within a few minutes. Um in the meantime, uh the code we receive from NVIDIA actually doesn't expire. So um after this workshop, when you go back home, you can still like experiment with uh local AI um using your NVIDIA account. >> So uh it has already downloaded the

**[56:53](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3413s)** quantized 4.8 27B model. And actually right now it's downloading the uh DeepSpark. Um just so you know, if you don't know what DeepSpark is, it's actually a uh So a speculative decoding method actually uh developed by DeepSeek, which can speed your model up by several times. So basically how it works is it has a draft model of a very small size, like smaller than the original model. It produces draft tokens which then later verified which is verified on the larger model. So the verification is pretty quick and the generating the draft models are pretty quick. That's why like we can use it to drastically speed up the inference. And currently we've done the two models.

**[57:45](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3465s)** There's one left to go which is the Oh, setup is done. Yeah, so the draft model Yeah, the question is do we need to set up the draft model for each model? The answer is yes. For each model, each open source model that's released, we need to train the draft model for it. And a lot of companies like Radisarc, Model, a lot of companies actually train those models so you can just use it. So now that the setup is done, we are able to just launch SGL. Um so we have this command here. It's quite long, but it's actually taken from the SGL cookbook which has basically the optimal commands

**[58:36](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3516s)** to run any model on any hardware. So that command I have is just taken from the website. Takes a while to launch, but I can explain the log on the way actually. Yeah, the question is why is downloading on cloud like like downloading models on the cloud server so slow? My suspicion is there is not actually enough GPUs in the cloud. For example, um we have like a single machine with eight GPUs on it. So maybe some of you are sharing a single machine when you uh create a bare instance and you are

**[59:25](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3565s)** sharing that that network bandwidth together. Yeah. That's the elastic computing part, right? Like uh when you buy a machine from a cloud service provider like uh um AWS, you're actually getting a slice of a server. All right. So now uh HCI is uh initializing. And it's actually um initializing all the kernels, all the configs. >> And right now, it's loading the weights

**[61:23](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3683s)** from the disk. The the question is which model is it? It's the 0.3.8 27B and uh with uh with a draft model that's trained by ReArc. So you can see it in the command here.

**[62:10](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3730s)** Um So this is the model being loaded, the uh 23.8 27B Mamba 4. It's uh it's actually the Mamba model that's quantized by BigDL. [clears throat] And uh the draft model is this speculative draft model path, which is ReArc D-Spark. So we've already um loaded this 23.8 Mamba 4 and the D-Spark model. The next thing the engine would do is to capture, basically tune the performance of the

**[62:59](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3779s)** gems. Gem is a general matrix multiplication kernel. So going to tune the performance of the gem kernel and it's going to capture CUDA graph with them. So initialize like initializing KV KV cache pool and uh tuning the 8 and 54 uh jam. So, why do we need to um warm up the jam? It's because a single jam can have a lot of conflicts. Like jam can have different block sizes. Like when when you when when you run a jam kernel, it has different conflicts that has different performance

**[63:47](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3827s)** implications on different uh jam shapes. So the tuning the jam just means um if you want to run this model, this model has a specific matrix multiplication size. You want to find the uh best configuration for the kernel that runs fastest on this hardware. Yeah, we run the open model we want it to run fastest on this hardware, right? And it's like picking a software that runs fastest. Uh yeah, the question is if you run the same model again and again on the same hardware, do you need to warm up again and again? I believe some um kernel backends actually caches the uh result

**[64:39](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3879s)** of the warmup. So next time you don't have to warm up again. But I don't know if that's true for all the backends. Oh yeah, um so the right now has completed capturing both prefill and decode uh graph. So we are ready to go. The server is fired up. So how do we test this endpoint? Because we can take a standard OpenAI chat completions um request. So this one just asks what is 1 plus 1? It's a sanity check. But we copy this um OpenAI request and uh paste it here, connecting to our model, and then just uh answers me right uh instantly.

**[65:26](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3926s)** You can see the reasoning content here is like we need to answer simple we are recalling. Answers are Oh, the answer is here, like two. And we can in order to benchmark how this model will run, like a very simple benchmark is to just let this model um solve a math problem. Um and it'll think for a while. So during the thinking, when the thinking tokens are being generated, you actually can see the live um speed on the SG language. So right now on the right side, it's streaming. And on the left

**[66:15](https://www.youtube.com/watch?v=KduCAN9TLlY&t=3975s)** side, um you can see here's the token speed. Um it's the like 187, 170, 139. And actually, if you look closely, um why why does the generation throughput vary a lot? Like there you can also see like 217 tokens. You can correlate it with the accept length um of the snapshot. Basically, accept accept length means you're generating with the draft model, right? Like the smaller draft model. But the draft model doesn't produce like as high quality as high that the quality token as high as the original model. Um so you need the you need the original model to verify the tokens that generated by the draft model. And uh this accept length is the number of

**[67:04](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4024s)** consecutive tokens on average the bigger model accepts. So sometimes on easier tokens, the draft model would produce much better results. Um so that accept length will be much higher. On some harder tokens, the draft model is not capable enough to produce that high quality token. So it'll revert back to using the full model to generate that token. That's when you see accept weight is um lower. That's what's happening here. If you can see accept weight is 4.62, you have token speed uh 208. And if you have like lower accept weight like two, you only have like 130 tokens per second. And uh now we we have fully tested this endpoint and it works. Uh we can uh kill our uh this uh streaming.

**[67:57](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4077s)** Uh the question is, why does it take so long time to generate the the the request? Yeah, so cuz uh I actually gave it a math problem that it actually needs to think for a long time. Oh, yeah. So the the question is why there is streaming printed here? Yeah, it's because um on with OpenAI API, you actually have this parameter called stream. If you set it to true, it's going to display it's going to return to you the token it has generated as it generated. So if you don't have stream equals true to true, it's going to um return the entire generated content all at once at the very end. So that's actually how like a lot of

**[68:45](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4125s)** chatbots are implemented um with a stream. So now that we have um the SG lang endpoint working, we can uh start to the next step, which is basically the scenario we have, which is uh we have some mini SG lang that has some features that's corrupted and we want to um fix them right? So firstly, we can uh where I'm going to demo like the environment one. So the broken um feature in environment one is the trunk prefill. So what does chunk prefill do? It's actually when you when you receive a request from outside world, right? Um it

**[69:34](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4174s)** the request can be long, it can be short. And if a request is too long, like hundreds of hundreds of thousands of tokens, and you try to uh prefill this long request, it's going to allocate a huge buffer in the middle. And uh it might cause like, you know, room like out of memory in the process. And another problem with that is if you already if you are already decode decoding some other um requests, and at this point, a large request come in and you have to refill it, uh prefill it, you're going to spend a lot of time prefilling that request alone. So you're not going to be able to respond to those decoding requests. So the what the user will see is like the okay, the tokens are generating, but at some point it

**[70:24](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4224s)** just stopped and for a while. And then after like a few seconds, it continues to generate. That's not good for user experience. So what chunk prefill does is it just don't um prefill the entire sequence all at once. It uh cut the requests into chunks, right, of like 496 uh 4,096 tokens. And it prefill one chunk at a time, and we can interleave um decode uh passes in between those uh prefill passes. So in that way, um we don't have that much memory consumption and we also we can also um prefill the long sequence as we decode other requests. So that's what's uh uh broken in this environment. Um and what what we see is

**[71:14](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4274s)** a long chunk runs in one oversized pass, basically using a lot of memory and uh it's stalling every request that's decoding. Um we can run this verification. I should run >> So we can Um basically what this verify does is it runs the baseline which is our um mini SGI that's not corrupted. So the normal version and test it against the corrupted version and we can see what happens. Now it's going to take a few minutes. Oh yeah, so the question is what what

**[72:33](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4353s)** does it mean to interleave prompt refill with decode? So imagine you are like decoding one sequence, like it's outputting one token at a time. And then suddenly there's another big chunk of request coming in that you need to prefill. Um you cut it into chunks like if you have for example um 16,384 tokens, you cut it into four 4,096 token chunks. And then you can do like you have chunks zero, one, three, two and three. And then you prefill chunk zero first and then you do some decode. And then you prefill chunk one. So that that way when you are prefilling, you're still decoding so you don't stall the other um

**[73:24](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4404s)** request. >> So the question is

**[74:27](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4467s)** Well, the 5% here is just like, you know, uh GPU performance depends on a lot of stuff, right? Like, um it could be even thermal. Like if your GPU runs too hot, it's going to decrease its frequency, so it runs slower. So when we do benchmark, all our conditions um affects the benchmark. So 5% is uh a range that we think is like noise. So if a benchmark is within 5% of another benchmark, we think they are kind of equivalent. Yeah, the 5% is like uh we have a lot of metrics, right? Like we have we have like token per seconds during decoding. We have like prefill, like uh time to first token, which is calculating the prefill time.

**[75:15](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4515s)** Like all of that. Yeah, so um the verification actually runs finished. Um so right here, actually you can see something weird. Um basically, when we corrupt chunked prefill, um the is spiked as expected. So like it's using like almost twice as much as memory to prefill. But you can see the uh outputs even when temperature, even when we set temperature to zero, and it's deterministically decoding the tokens, they still differ. That's because uh chunk prefill actually changes the kernel, online CUDA kernel that dispatched that's being dispatched during um prefilling. So the numerics would change. So the different kernel um

**[76:08](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4568s)** may have different like reduction size on the um in the matrix multiplication that causes the numerics to differ a little bit. But like large language models has a lot of layers, so a little bit of a difference would amplify during these layers, causing the final output to be different. That's that's where this is coming from. So now that we have this uh broken implementation, we want to fix it just by using local um models. Okay. Uh we can continue. Basically, this start in one actually starts another Docker container that's actually air-gapped. So you don't have any network. Like you if you want if you try to access the internet, it doesn't even

**[76:56](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4616s)** work. Like in this container, the only thing you can access is the SGLine server we just started. So um if you run this request And now um the network is set up so that the SGLine server is in the SGLine domain thing. And you can access this server from this um Docker container, but you cannot access the internet. So at this point, we can try to fix the chunked prefill issue. So we can open uh OMPy. This is a local agent that you can use. Um we don't sign it to any providers.

**[77:44](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4664s)** And we are using this SGI um local server. Local SGI. So what we are going to do is I'm going to handwrite a uh prompt. So so we actually have some answer keys at the bottom, but I'm not going to look at those prompts. I'm going to try to come up with a prompt myself and see if it actually works and fix the problem. So what I'm going to do is I'm going to first explain what's going on. So like we have you need to right the prompt feature feed is not working. And I can provide it with some context.

**[78:35](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4715s)** This is the symptom. I'm going to collecting memory and stalling. Yeah, and then we give it this prompt

**[79:24](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4764s)** where it says the code is all there, but it's watching so much stops it from running. Help me find the bug and That's it. And uh for the second time, uh do not launch. Let me Let's see if uh you can figure out what's going on. You can see the local model is actually uh pretty quickly doing stuff really quickly. And it's uh calling towards to see the codebase and check check the code. And funny thing, it's actually trying to call Git, right? So the model tries to

**[80:13](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4813s)** call Git, but I intentionally intentionally remove the Git binary and the Git history from the repository, so it it cannot cheat. Cannot look at what I've done to this repository. So it has to figure figure these things out all by itself. And it's actually a very important thing to do if you are trying to design your own like RL environment. [clears throat] Basically, you have to eliminate all all the opportunities that the model can cheat, like accessing the internet, accessing Git history to see what's going on and stuff. Yeah. Uh the question is, what's the

**[81:16](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4876s)** real world debug prompt that we should be writing? Like right now, I'm giving away some of the answers up front. So it actually uh depends on model capability. Some models can work out things alone, right? Um but the others, you have to give it some guide. Like it all depends on the model you use and uh you can experiment with it to see what what kind of prompt works the best. So, um actually, 1.3.8 27B is actually famous for thinking too much just like this. >> Oh. >> It actually found the it actually found the bug. So, it it thoughts for like this many tokens. And then they found the bug to call the tool to basically

**[82:06](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4926s)** fix it. >> Thank you. >> And it's actually running some tests. And after it after two failed attempts, basically its test have some issues. After two failed attempts, it write the correct test to actually uh well, it's still writing tests. But anyways, we don't actually have to let it write tests. We can uh verify

**[82:58](https://www.youtube.com/watch?v=KduCAN9TLlY&t=4978s)** again to see if uh the fix worked. Yay, it works. Like the outputs are identical right now. And uh the uh memory usage has reverted back to normal. >> So, uh

**[83:56](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5036s)** So if you guys want to also um go through environment two to four or you want to see the model write something interesting. Something interesting? Yeah, let's see what the model can do. Like after we finish this, what we can do is Oh yeah, yeah, yeah. So um So what we were skipping over. So uh the environment two is actually the broken optimization is CUDA graph. So what is CUDA graph? It is something um like basically when you do the LM inference, um

**[84:43](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5083s)** there are a set number of CUDA nodes that that you need to execute. And in most cases like when the batch size is the same, you're executing exactly the same kernels as you decode. Right? And uh is that same set of kernels like for each step because the model architecture is fixed and only the activation, input activation and the intermediate activation is different. But the CUDA kernel you call is the set of CUDA kernels you call is exactly the same. And uh you have to uh if you don't have CUDA graphs, you have to dispatch those kernels in your inference engine one by one. And because inference is memory bound and it's working on very little, for example, if you have low batch size like

**[85:32](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5132s)** one, two or four, you're working with um not a lot of data. So the kernel would finish quickly. And it might finish quicker than you can dispatch the next kernel. So um while GPU has finished the previous kernel, your CPU is busy dispatching the next kernel. That's causing GPU to idle. And we don't want that. That's bad. So, CUDA graph exists to basically you can take a snapshot of what kernels are being dispatched uh in a set amount of range, and you can replay it. And during replay, you can change the data it receives. But replay is highly efficient. You don't have to dispatch

**[86:21](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5181s)** kernels one by one. You'll just uh replay the whole sequence at a single entity. So, it'll speed up uh basically GPU decode by a lot. Um Redis cache is actually something that's invented by SGLine. So, that's basically um during agentic workflow, sometimes you have a prefix sharing. Basically, if a lot of people are using the same agents, then you have the system prompt exactly the same. Or you have some use cases where you have to basically the agent has done something dumb and you want to revert to a previous checkpoint. You need to revert. So, Redis cache is this uh data structure that organizes KV cache in a tree structure. And um each

**[87:13](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5233s)** request is like a node. And uh we retain all the KV cache from the entire history and all possible branches you have uh um basically executed. So, if you want to revert to a previous um checkpoint, you don't have to pre-fill the entire sequence again. You can just start from that uh already pre-filled KV cache. And for environment for overlap scheduling, it's actually another thing that uh SGLine uh is good at. It's basically um previously like CUDA graphs, what we are talking is like when you are generating one token, there's CPU bubbles inside it. But actually, um after you finish

**[88:02](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5282s)** generating one token, what you have to do is you have to sample the token. So basically you get a probability distribution of all possible tokens, what could be the next possible tokens. You have to sample from it, and you have to return that to the user. You have to prepare for the next batch to be run on GPU, and that causes GPU to idle as well. So we don't want that idle as well. So what overlap scheduling does is while the GPU is decoding for this specific token, CPU has already begun the work to schedule the next uh token generation on the GPU. So by the time um GPU has finished the work, CPU is already ready for the next token. So we minimize the CPU uh bubble in between. So all those um optimizations

**[88:50](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5330s)** makes the SG line basically run at like 100% GPU utilization for models. So it's the like what it takes to make the model run fast on the GPU. Yeah, so I also like create a playground on this uh environment where we can play with. And we can start the coding agent on a clean slate. So does anyone have any idea what we should build? Otherwise, I'm just going to build a

**[89:46](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5386s)** random game. Like >> I crank. Now just give it random prompts and see what it builds. It will take a while because this uh model tends to overthink, but we'll see what's going what's going to happen at the end. I already see a lot of interesting stuff

**[90:36](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5436s)** like the dungeon entities. So the question is right now it's uh executing inside the thinking mode. If we turn off thinking mode, would it uh affect the model quality? The answer is yes. Uh the whole point of thinking mode is to let the model somehow compute more before it outputs the first token. So the first token, even from the first

**[91:26](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5486s)** token, it's like a well thought up token rather than some If you just let the model starts generating immediately, then it'll kind of like the first instinct of the model being generated rather than a thought thoughtful result. And so the question is when should we turn on and off the thinking mode? That actually depends on your workload. If you think uh actually it takes a bit of experimentation for each different models because different model has different sizes, have different capabilities. Like one if if one task um requires thinking more to turn out on a smaller model to get finished, it might not require thinking model on a larger model.

**[92:12](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5532s)** So it takes a bit of experimentation to know like which whether you should turn on or off for for like each task more. Yes, yes. Uh if you turn on thinking more, what happens is before the first answer token, it's going to generate a bunch of thinking tokens. Actually, it's adaptive like uh based on how hard the problem is, it may choose to generate more or less thinking tokens. >> Thank

**[94:53](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5693s)** you. >> Yeah.

**[97:15](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5835s)** Yeah. >> So it seems that the agent has finished building the game. And uh we can see what the game is. So So called Vault on PewDiePie. I haven't looked up what it

**[98:04](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5884s)** generated, but let's just play it blindly. So uh we send the Vault of the Deep. Each floor hides a seal. Claim it to unseal the stairway, then drop deeper. Fight, loot, level up, and see how far you go before the dark takes you. It looks like a Roguelike. Uh H, J, K, L or arrows are move. Space is wait a turn. K is drink a potion. Q is quit. Oh, nice. Uh the dollar sign on the

**[98:54](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5934s)** ground is actually gold. And I picked up three gold. Eight gold. And uh then as I walk around, the map reveals itself. R It could be an enemy. Okay. Uh we hit the giant rat for six. And I don't know what this it is. It looks like a It looks like a fun game. And uh cuz I

**[99:43](https://www.youtube.com/watch?v=KduCAN9TLlY&t=5983s)** don't know like the it the but it doesn't teach you how to play it, right? Like uh I can just ask my agent like check out Vault. Tell me how to play it. >> All right. So now it tells me what all of those are, like all these giant rats. All those moths. Yeah, so kind of fun. So Oh yeah, so if you want to look at the

**[100:34](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6034s)** GPU utilization during generation. Yeah, we can definitely do that. Um Do you want to look at it within the agents being run or Oh yeah, uh we can go back to the math problem I had before. So basically what you do is you re-run this request. I'll start it in the background. And uh we'll What I would do is I would watch my media SMI. And basically you can see the kernel utilization is 99%. It's using 300 watts of power. And uh serving this model, like because I have tuned it, serving this model only

**[101:24](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6084s)** takes like half of the VRAM. Uh KV cache utilization. Yeah, KV cache utilization, I believe it is uh I believe Oh, sorry. It is um actually strict here. So full token usage. I may be wrong, but I believe this is the KV cache usage, like 4%. And uh long context is another form of KV cache for linear attention. And uh this is at 20%.

**[102:15](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6135s)** Actually, Mamba cache is related to how many requests you have. So because each request has a fixable, there's a fixed amount of Mamba cache. And uh this is the KV cache. And the question is uh actually now right now uses FP4 for the precision in inference. And how does it compare to like the quantization scheme of llama.cpp, the GGML stuff? Um That's a good question. Um GGML, how it works is it quantizes

**[103:08](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6188s)** the like basically in a LLM, we can quantize different parts to different precisions. And in SGLang's case, we are quantizing the MoE weights to FP4. It's a 4-bit format. Um and the attention is like kept in FP8 gemm. And the core like the KV cache is at FP8. In um Llama.cpp GGML, it's actually the same case, but they use a different non-standard quantization scheme. The MoE, for example, they quantize to int4 or like even int2 for aggressive quantizing. And what they do, that because the GPU doesn't natively support int4, for example, you have to in the

**[103:57](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6237s)** GPU, in the in a gem kernel, you have to dequantize it up to like BF16 or something and then do the gemm. Also, um I believe int4 like a different model is different. I believe int4 in most cases like have worse quantization error than MVP4. So that that's my take on this question. Yes, Llama 3B actually has a lot of backends, different OSs, different hardware, uh basically all of them. And they their kernels are just like deep on kernel rather than using the uh like what the hardware like they would

**[104:47](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6287s)** support the best like the MVP4 on the >> 報告。

**[108:12](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6492s)** >> 那個 >> 11

**[110:05](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6605s)** >> Yeah >> That's right. >> Okay, got it. Do you see anything else

**[111:25](https://www.youtube.com/watch?v=KduCAN9TLlY&t=6685s)** on the Oh, free throw. >> Yeah.
