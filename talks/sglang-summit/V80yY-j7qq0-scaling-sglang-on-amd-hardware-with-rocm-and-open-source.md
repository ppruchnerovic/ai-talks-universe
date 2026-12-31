---
id: V80yY-j7qq0
title: "Scaling SGLang on AMD Hardware with ROCm and Open Source | Hai Xiao | SGLang Summit 2026"
slug: scaling-sglang-on-amd-hardware-with-rocm-and-open-source
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Hai Xiao"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-08T00:41:58Z
video_id: V80yY-j7qq0
url: https://www.youtube.com/watch?v=V80yY-j7qq0
youtube_url: https://www.youtube.com/watch?v=V80yY-j7qq0
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Scaling SGLang on AMD Hardware with ROCm and Open Source | Hai Xiao | SGLang Summit 2026

**Hai Xiao**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=V80yY-j7qq0) · [Conference site](https://www.lmsys.org/)

## Description

Hai Xiao traces the development of SGLang on AMD Instinct, from initial model support to distributed inference with ROCm. He explains how the team tackles KV cache sharing, layout-sensitive kernels and small-batch decode latency, then shows where Miles and automated optimization fit into the stack.

Chapters
00:00 SGLang on AMD hardware
01:42 SGLang’s ROCm backend
03:22 Model and hardware coverage
05:48 Performance at model launch
06:36 Distributed inference on AMD
08:56 Writing kernels with FlyDSL
10:50 Monokernels for small-batch decode
12:36 FP4 KV caching and Miles on Instinct
13:42 Automated inference optimization

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*1,098 words · source: supa (en, exact timings)*

**[0:13](https://www.youtube.com/watch?v=V80yY-j7qq0&t=13s)** So basically, it's actually very native to our native. So we are doing the first, uh, some of our staff. Also we, very We don't any private. We are not far, we.

**[1:10](https://www.youtube.com/watch?v=V80yY-j7qq0&t=70s)** And we are excited hardware. On the collaboration side, we are very open. And ongoing. So here's to give you a very high level view of the timeline, how it started, and what we have achieved along the way. So basically, we >> Along the way we still or we catalyze

**[2:32](https://www.youtube.com/watch?v=V80yY-j7qq0&t=152s)** the So that that's something we And most important As one example on the 25th March we enabled our go live within three months after This year March Yeah.

**[3:23](https://www.youtube.com/watch?v=V80yY-j7qq0&t=203s)** Back to the major hardware As you see right now we're excited So back to the ecosystem I think We actually >> or or something from the collaborators. Everything is open source. And also, sometimes from time to time in the interest of the market or or

**[4:13](https://www.youtube.com/watch?v=V80yY-j7qq0&t=253s)** competitive of the performance, we also do entry extensions. For example, if you look at you see there be kernels, different kernels. Even we have assembly assembly kernels for it uh just in time. So you will find a lot of from all the community So what other things are very important open open way, right? So we we support all the data types for ways. Now you see different company they they go out with different data type hardware like Even if we start with we're not How we run the right? So we, we, we kind of wanted to

**[5:04](https://www.youtube.com/watch?v=V80yY-j7qq0&t=304s)** address the problems to, to normalize scaling factor different than. Maybe not many people know, like. So we run basically hardware speed with, with the like a way or checkpoint, totally, totally compatible with, with the, with the target. Same story happens. So when we today many model, we just know from. So at the user level, you pretty much... Okay, back to, um, performance on,

**[5:54](https://www.youtube.com/watch?v=V80yY-j7qq0&t=354s)** I just, uh, I cannot cover most. I just give you a very very few examples. Uh this is two Like this is uh uh from The red line >> As you see, even without much effort, on day zero, we support a functional accuracy and performance is like pretty decent. More than 80 Some some even on the like with over 100% So So now back to the technical technical highlights.

**[6:41](https://www.youtube.com/watch?v=V80yY-j7qq0&t=401s)** So this 350 series to the next generation rack scale I think the first technical highlight is and the So Beyond the rack scale, extending the rack scale fabric.

**[7:34](https://www.youtube.com/watch?v=V80yY-j7qq0&t=454s)** right? So one thing very importantly is So what it does is actually it's not just transfer It's heavy cache management. Yeah, I will cover soon later. It helps solve a lot of of the standard Today option already had in place, which is you don't need to worry about this. You have to have everything here is already ready for the code. Yeah. So this is where we talk about There are two caches And there are three caches

**[8:23](https://www.youtube.com/watch?v=V80yY-j7qq0&t=503s)** Without like you have duplication of Also, So that break layer one to layer You don't have a way to Other thing is like which every single process of your of your When the when the It's very efficient. So, address all these three problems. So, I just need to speed up So, at results, Now, you actually you you achieve more than

**[9:18](https://www.youtube.com/watch?v=V80yY-j7qq0&t=558s)** So, pretty pretty pretty cool stuff. Yeah. The hardware highlight I want to introduce is We We actually put a lot of effort invest a lot actually already use highly like for example almost all the models models Also, very very But there is open source and beautiful not only at tonic level. This This provide you

**[10:05](https://www.youtube.com/watch?v=V80yY-j7qq0&t=605s)** programmer better control for the hardware. So, you look at the way to control >> Okay. So we also I mean this is our version So we call them It just highlights what is real technical right? And this extreme we need to also You have like

**[11:00](https://www.youtube.com/watch?v=V80yY-j7qq0&t=660s)** So for you to achieve better better you need to be aware right? So basically we are we are performance. So we start with the right? So 4.1

**[11:48](https://www.youtube.com/watch?v=V80yY-j7qq0&t=708s)** We actually have right? So we lower the >> Okay. So at next level I try to access you know it is is Singapore other boxes therefore is before support these So we are working very And for these are open today

**[12:37](https://www.youtube.com/watch?v=V80yY-j7qq0&t=757s)** from the bottom design So side to make that This is against very Right. So So now this is for videos for the customer reviews our marketing marketing 70 to you we have So very very Not but not least we also Here just I know some

**[13:25](https://www.youtube.com/watch?v=V80yY-j7qq0&t=805s)** We have a lot of our post training not just for speed right we maintain the same level So pretty cool. And now I just give you one On the AI assistant we we actually collaborate a lot more in internal AI system. This is one project from. This is called It is continuous. Right, basically it is a of. And it was working on several lot of work. And we have chip chats

**[14:13](https://www.youtube.com/watch?v=V80yY-j7qq0&t=853s)** here most. down with a long way a proper position and the Just in keeping the most proper final benchmarks and give feedback to the chip checks so those are being forced your free ride Just involving a long way. And with this and we dramatically improve the speed for for playing the data Uh this is useful. What is public data from the right side So now just trying to complete. So we talk about a system not talk about a system Imagine we have very big rack you have a lot of CPU power class of CPUs you run a team of engineers you have new service providing the real-time something for

**[15:01](https://www.youtube.com/watch?v=V80yY-j7qq0&t=901s)** the customer traffic. You also can spare a little bit of CPU for doing by the side aging work to to find better solutions. Once you find that you have a way to putting new kernels swapping engine and ordering new engine codes swapping the engine is now engine result. I think that's the fishing we see on the performance because you have this thing in your your data center improve the performance day by day right? You might need a very minimal I think that's that's how and our staff to the team and most importantly the bigger station of the community to make the engine great and to make the engine upgrade. Thank you everybody. [applause]

**[15:54](https://www.youtube.com/watch?v=V80yY-j7qq0&t=954s)** [music]
