---
id: 1DvV2hAhRpU
title: "Ultrafast Inference on SGL | Tri Dao, Alexander Korte | SGLang Summit 2026"
slug: ultrafast-inference-on-sgl-tri-dao-alexander-korte-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Tri Dao"]
channel: "LMSYS Org Official"
duration_min: 11
published_at: 2026-12-17T22:24:55Z
video_id: 1DvV2hAhRpU
url: https://www.youtube.com/watch?v=1DvV2hAhRpU
youtube_url: https://www.youtube.com/watch?v=1DvV2hAhRpU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Ultrafast Inference on SGL | Tri Dao, Alexander Korte | SGLang Summit 2026

**Tri Dao**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=1DvV2hAhRpU) · [Conference site](https://www.lmsys.org/)

## Description

Tri Dao and Alexander Korte explain how Baseten reduced latency for DeepSeek V4.1 Flash at batch size one on GB300 GPUs. They report about 43 microseconds per layer with a chain of smaller kernels and explain why they chose that design over a single persistent kernel. They also show how they check generated kernels for numerical accuracy and keep model-specific changes in an SGLang plugin.

Chapters
00:00 DeepSeek V4.1 Flash at batch size one on GB300
01:46 Kernel fusion, overlap and speculative decoding
02:28 Profiling bottlenecks and optimizing kernels with Claude Code
03:14 Checking numerical accuracy and stability
04:02 Model-specific optimizations in an SGLang plugin
04:43 A chain of smaller kernels versus a single megakernel
06:54 Synchronization and memory on Vera Rubin
07:50 Tetris demo with DeepSeek V4.1 Flash on VR200
08:15 Serving the model in production at Baseten
09:35 Q&A on choosing the DSpark draft model

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,875 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=6s)** Hello everyone. Uh I'm Alex Kordy and this is TreeDAO. Uh we're both model performance engineers from BaseTen. Um and today we're going to talk to you guys about how we made our ultra fast endpoint for DeepSeek V4 1 powered by the XLA inference engine. [clears throat] >> Uh first thing off, we want to get the request rate. I do believe that tokens per second is a vanity metric. It's uh the worst thing you can optimize against uh for this type of like workloads. So the better thing to optimize for is like decode duration time. So after various round optimization, we were able to get to 2.2 milliseconds on TP8 and 2.7 on TP4. Uh compared to stock XLA, it's [clears throat] like 1.8 times faster. >> Yeah. Um and to kind of put our money where our mouth is, uh as you can see, we have this endpoint public. So any of you guys can hit it. Um we're currently

**[0:53](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=53s)** at the top of the artificial intelligence uh leaderboard. Um and we have a quick little demo just on our actual endpoint. Uh if you go to the BaseTen website today, you can see this. Um and if you hit it, I just have a simple like snake game prompt. If you work it, it's pretty quick. Uh let's see, that was 1,300 tokens a second. So I don't know what you're doing with that, but if you want it, we have it. Um So how do we how do we kind of do this? >> Yeah, so model here is like unleashing the sloth. Um we want agents to fully drive this optimization work. Cuz like uh sometimes you get lucky and you get like an optimization that's worth like 100, 200 microsecond. Um but most of the times the optimizations are like 50 to 30 microseconds. But when but like when you stack a lot of them

**[1:43](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=103s)** together, you get like quite a bit of improvement. Um yeah, for what we optimize, we focus on four things. So first thing off was like launch elimination. So that's like fusing kernels together. Uh for overlap, we use features like PDL uh to make sure to that kernel launch can like bubble up together. And then for we also look at optimizing the communication pattern. So uh we try to do better gem epilogues and then uh more like bandwidth efficiently or reduce. And for strict encoding and memory, uh we try to do uh like basically run the draft loop in in one CUDA graph. And then for we also look at waste streaming with L2. And then we also rewrite a low batch persistent LMA kernel. >> Yeah, so what harness should we use? I

**[2:30](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=150s)** know you guys have heard a lot about recursive improvement in kernel harnesses. We use good old Opus 55 and Claude code, um and a little bit of engineering know-how. Um, to be a little more direct, the specific loop we used was: we first profile the model, then, uh, we pulled into Nsight or whatever you preferred trace viewers, kind of identify all of the bottlenecks, so all the bubbles, all the kernels that are taking long, um, anything that could be PDL'd. And then we just tell Opus to rip on it, essentially optimize these kernels, uh get rid of this bubble, um or PDL the crap out of everything. Um and then we we run bitwise checks to make sure that we're not regressing the accuracy in any way. Um [clears throat] so now you have a pretty fast endpoint. >> Yeah, so that's great, but now you also have 100,000 line codebase more that no

**[3:20](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=200s)** humans can review. So how do you deal with that like quality wise and stability wise? So first off, we want to prioritize the bitwise changes. So if the kernels like are bitwise identical to the previous kernel, we don't have to do too much there. Um for quality wise, uh so so but for changes that are that are sorry, for changes that are not bit identical, we do try to do like KL on the log props. And then for we try to stack a bunch of them and then run like reasoning GMM AK. We also try to make sure that grid outputs are identical. And then for stability, we do like very rigorous like hang and stress tests. Um yeah, so that's uh about code management wise. So a very new feature SG Lang released recently is the plugin

**[4:09](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=249s)** system. So this is how also like the recent like uh mega kernels that's been merged to upstream like uh the Mixtral kernel. Uh basically it allows you to override the entire SG Lang model runner forward pass and then everything else can be kept intact. Um for us, this means like for though this is no final means like a a sort of list list, but like you get the idea of like model specific code can live in the in the plugin and then for more general optimization, that will have to be live with SG Lang. >> Yeah. Um so probably quite a few of you are thinking, why don't you guys just make a layer-wise mega kernel? Um that's what everyone's doing. That's what Miuse did. Um and it's practically what the SG Lang plugin system is built around. Um and my answer to that is we

**[4:56](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=296s)** considered it. Um we we essentially ran uh what we thought would be the the best possible mega kernel uh with our optimizations, how fast layer-wise uh it could get. And so we estimated roughly around 50 to 57 microseconds. Um this is with a rough estimation at least for this model that the grid barriers through um that that you have to run at various points throughout the mega kernel uh to pull everything in sync would be like 1.2 to 1.6 microseconds. Um and just [clears throat] doing PDL, you get the easy Nvidia hardware win, at least on Blackwell GPUs and beyond. Um of the 0.9 uh it that roughly takes like 0.9 microseconds on this model. Um and so our PDL kernel change our our chain is roughly [clears throat]

**[5:44](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=344s)** 43 microseconds per layer. Um and the other benefit is it's a lot easier to optimize with agents because writing a mega kernel takes a lot of context that at least at the current state of the world, agents don't really have. And they're much better at making these small fusions and optimizations with PDL um that just don't really extend into the mega kernel realm just yet. Um and so kind of for some of the uninitiated, uh if you've been doing it for a while, this is pretty obvious graph, but uh this is what our trace would roughly look like if you pulled it from the model. Obviously, this is more decorative. Um but essentially if you pull stock SH lang, you're going to see uh pretty standard CUDA graph. Um you're probably going to have some gaps, some bubbles. Um but overall, it's going to be pretty contiguous and uh you'll have a lot of

**[6:33](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=393s)** kernel launches one after the other. This, all things considered, is pretty slow. A mega kernel improves on this a lot. Um but you are still paying these grid sinks through software. Unless you really, really, really optimize it, it's not going to be as fast as just fusing everything that you would be functionally fusing in a mega kernel and then just using PDL for the overlaps. So what's next? >> Well, the next chip in the NVIDIA family is Rubin. Uh it introduced a couple new very great features for low latency workloads. First off is like fine grain synchronization. So this like new feature on top of that works in combination with the PDL. So basically it allows the teammate to start earlier uh by looking at the sentinel from the previous kernel.

**[7:21](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=441s)** Um and then other the other important thing is like a faster HBM. So HBM 4 is like is recorded as like 30 terabytes uh per second compared to 8 terabytes per second on HBM 3. So this makes uh the waste stream floor like much lower. Um and then big thanks to NVIDIA that we did do this work on uh via Rubin and we got a pretty nice uh uplift. >> So hopefully this video plays. There we go. Sorry, bear with this with the Wi-Fi. It's just it's pretty. So you it is pretty fast. I don't know what you're doing with that. [laughter] I cannot think of a workload that needs 2.5 thousand tokens a second, but again,

**[8:10](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=490s)** if you want it, you can serve it. Um and and now I just want to talk briefly about how do you actually like get this into production, right? Cuz we have this really fast engine and uh it's really good, but functionally it only works on, you know, a single node. Um and there's no actual serving architecture around it. So for there we use basically inference stack. This is where kind of all the other sauce comes in. Um ours uses Dynamo. We have KV cache for routing. We have P2P uh KV cache sharing. We have PD Dyssag. And all this comes together to build a really nice serving stack that allows us to not just have this locally and have really cool demos, but actually put this into production as an endpoint that any of you guys can go today and hit and get really fast inference um if you want. And uh yeah, I just want to say thank

**[8:58](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=538s)** you for coming to the talk. Um [applause] We do have one quick question for y'all cuz we went back and forth on this a lot. Who here, just a show of hands, thinks if we had a really well optimized mega kernel, it would be faster than what we did? All right, I guess we made the right decision. [laughter] Uh if you have any questions, also feel free to ask in this rider time. >> All right. Thank you. I guess uh like it seems like there's a lot of headroom in like better drafters compared to like squeezing a half a microsecond off of layers. Like why DSpark? Why uh >> I think without doing like a ton of

**[9:48](https://www.youtube.com/watch?v=1DvV2hAhRpU&t=588s)** research, DSpark is like without us trying to, you know, design an entirely new drafter, DSpark you can squeeze a lot of perf out of, right? Um it's a really efficient drafter. You can train it to be uh to get quite high acceptance rates. Um and functionally yeah, kind of if it ain't broke, don't fix it. Um at least for for right now, uh it's >> Yeah, everyone >> opinions on >> To add on this, like all this work is like we we want something that's like reproducible and we use like open source like uh what's out there in open source, right? So this broadcast like provided by DeepSeek. We didn't do We didn't train anything custom. >> Yeah.
