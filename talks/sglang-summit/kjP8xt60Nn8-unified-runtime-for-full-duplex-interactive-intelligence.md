---
id: kjP8xt60Nn8
title: "Unified Runtime for Full-Duplex Interactive Intelligence with SGLang Omni | Chenyang Zhao, Jintao Qu"
slug: unified-runtime-for-full-duplex-interactive-intelligence
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Chenyang Zhao"]
channel: "LMSYS Org Official"
duration_min: 14
published_at: 2026-12-10T22:36:22Z
video_id: kjP8xt60Nn8
url: https://www.youtube.com/watch?v=kjP8xt60Nn8
youtube_url: https://www.youtube.com/watch?v=kjP8xt60Nn8
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Unified Runtime for Full-Duplex Interactive Intelligence with SGLang Omni | Chenyang Zhao, Jintao Qu

**Chenyang Zhao**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=kjP8xt60Nn8) · [Conference site](https://www.lmsys.org/)

## Description

When someone interrupts a voice assistant mid-sentence, what should the model remember saying? Chenyang Zhao and Jintao Qu explain how SGLang Omni represents a conversation as a session and connects streaming components in a graph. They compare native full-duplex, turn-based, and cascaded models, then demonstrate interruption handling in a conversation about what to eat.

Chapters
00:00 What a full-duplex voice interaction needs
02:36 Three ways to build an interactive model
04:40 One serving interface across model designs
06:08 Sessions, graphs, and streaming data
07:40 Native full-duplex, turn-based, and cascaded execution
10:08 Cancelling an interrupted response and tracking what was heard
12:20 Demo of a conversation with interruptions

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,385 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=6s)** Then uh thanks everyone for coming and uh I'm here. I'm not late because today is raining, so coming is such a difficult thing for everyone. And yeah, again, thanks everyone for coming in such a rainy day. And today is our first discussion on interactive intelligence model. So, as a lot of you may probably know, we have been working on Astronaut Omni for over a whole year. Uh Omni is like a I mean a random word, but in my definition, Omni is carrying about interactive intelligence in multi-modality model. There's a lot of difficult words like interactive intelligency. And what is interactive intelligence? Uh yeah, we can think about how human minds are connected. Uh I use I used like to define human mind as a 200

**[0:55](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=55s)** million second thinking machine. So we discuss, we stop, we pause, we continue to ask new question and we think. This is not like you chat with ChatGPT because if you send message to GPT, then if you want to stop it, you have to touch the stop stop pause and that is not natural. So in this sense, uh we have seen a lot of interactive systems as products and models coming out. Uh recently we see of course Muse, GPT Live and Thinking Machine Labs, their interactive model. And today, uh I mean Mu is also here. He he will possibly discuss about their interactive intelligence model and which is also pretty great. And we want to share off how we are actually building towards an interactive intelligence in the OSSS world by three definitions and architecture and we have redefined one

**[1:44](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=104s)** time for that. And by the following parts, Jeffro will be the speaker for discussion. Thanks. >> Uh >> Uh Uh hello everyone. I'm Jeffrey from Omni team. And today I want to show you how we build AI that can uh speak and listen at the same time just like a real-time conversation with you. And so firstly Uh so firstly, I will show three ways to build such kind of interactive AI. And based on that, I will show how our Omni team to define and design a unified runtime for such kind of three architectures and based on our Omni

**[2:33](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=153s)** infrastructure. Uh the first slide I show Uh Sorry, how to close this? Uh yeah, the the first slide, uh I show three main ways to uh build such kind of interactive AI. They are full duplex, turn based and cascaded system. And let's go through them one by one. The first one is native full duplex. You can see the input as user's audio, video or any modalities user can input into the end-to-end model. And compare with the turn based, the turn based more flexible because we add external controller to decide when to start and when to console on top of the end-to-end model. So this means if you only want to fine tune the behavior of the turn controller policy, you don't need to retrain everything end to end again. But for two duplex, the advantage of it is that it uh it can hear the emotion

**[3:22](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=202s)** and reason better, but everything is coupled. Like if you want a a more powerful backbone or just fine tune the interactive behaviors, you need to retrain everything end to end. And this comes to the the third one, the most flexible one. It is the cascade system. Uh the cascade system, the cascade means that you can just wear up a serious model one after another. Like the user audio can go through the ASR to transcript into text and text as the input of the large language model to generate a response and uh the response goes through the text to speech to convert back into the audio and send this audio back into the user's client. And for this architecture, the advantage of that it is pretty flexible like you can swap any module with a more powerful one, like the ASR, LLM or any use even

**[4:13](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=253s)** use some external powerful APIs. And but the downside is that for our service side, it's pretty complex to coordinate and schedule. And I will come back to this later. And so in this slide, what do we want to say that we have a open question here? It is how much of the interaction should the model learn by itself, like the full duplex? And we also don't know how much should the system handle around it like our Astra Omni did. So uh as a serving system, what we want to provide is a higher level abstraction to define a unified runtime to serve all of the three architectures. And even for the design that maybe in the future there are some more complex design we haven't seen yet. So here I put a diagram to show our design of our unified runtime. Uh but this still complex in this

**[5:00](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=300s)** diagram, I will we will break down them one by one later. And in this slide, you only need to focus on is that whatever you are serving using our runtime, uh the user input are always the same, the user's audio, the user's modalities. And the array output will go through the delivery pacer and we have this module because uh the model usually generating faster than the real time speed. So with this pacer, we can stream the audio at a real time speed to the user's client. And this brings multiple benefits here and the first one is like the the user interrupt the conversation and at this time our runtime can know exactly what we have delivered to the user. So the next time if the user cuts in, uh we can just evict everything we haven't sent out yet. And we can even use this information to optimize the scheduling

**[5:48](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=348s)** staff. And one more thing is that uh one more benefits because all exact architecture share the same runtime, they share the same interface. So we can easily benchmarking all of them as a black box from the client side and we we have well defined a unified benchmarking system for them. Uh and the next slide, let's show our architecture design and we designed the our uh architecture based on three uh concept we say session, graph and model execution. Uh let's go from top to down. From the user side, the session means it's equals to a real-time conversation. It it lives as long as the conversation. Uh so I'm just a logic concept. So inside the session, uh we define the work as a

**[6:36](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=396s)** graph and the nodes of a graph are capabilities like ASR, LLM, TTS and uh even for the dialogue turn controller often are nodes. And we also design edges to connect between the nodes to carry data and control signals between them. And the third thing is a model execution. The model execution is uh what our Omni already have before we uh launch this full duplex feature. And the stages in the model execution defines how a model are split up and how running on the GPUs. Uh for example, the the current three Omni model can be split into a encoder, thinker, talker and vocoder. And the stages inside the model execution can decide uh exactly how each parts are running on the GPUs and how the requests are batching through the

**[7:24](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=444s)** pipelines. And so the key inside of this slide is that whatever you are serving user on runtime, uh our interactive design is fully separate separate from the model execution, separate from the GPU placement. So next, let's break down one by one to show how our unified runtime to serve all the three architectures. The first one is a network full duplex. Uh let's use the mini-ception dash O as example. The entire model is just one node. So for our serving side, what we need to do is just to like the audio comes in one second chunks and each chunks will update the model state and the model decide by itself whether to keep listening or start talking or interrupt or keep silence. So for our server side, we just need to feed the input and

**[8:12](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=492s)** scheduling the compute. And the next thing is the turn based system. And it's pretty the same with the full duplex designs because uh the Crin Sri Omni is a still uh end-to-end model. And what we did is just to add an external runtime controller node on top of the Crin Sri Omni to decide how each turn should start and when to stop. And for example, when the user is speaking, uh the input audio will keep buffering in the session and when the controller said, okay, the user is done, we can start this turn. And it will send a special signal to the Crin Sri Omni and with the buffered audio as an input of the model and the Crin Sri Omni can start to generate the response. And at this time, if the user cuts in, the controller can send another signal to console the reply.

**[9:02](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=542s)** Um the last one is the most complex one, the cascade system. Uh as we mentioned about and each capabilities like ASR, TTS and LLM are separate nodes. And as a streaming system, each part I start as soon as the input is ready. For example, the user audio goes through the Crin Sri ASR in a streaming way. And also this audio will also streaming into the turn detection and when the it detect that uh uh this turn is ready, it will send the signal to the Crin Sri LLM to start generating and the response goes through the text to speech convert back into the audio and send back to the user's client. Uh so the biggest advantage of this model is that um it's uh very flexible like you can swap any part inside the model independently. Like in practice,

**[9:50](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=590s)** we use the smart turn. It is the more clever semantic VAD to replace the simple VAD as a turn detection. Um so to provide a uh to enhance the user experience. And next, I want to continue use the cascade system as an to show some details, some engineering tradeoff uh when we design such kind of system. The first one is the interruption problem. Uh the problem is when the user cuts in the turn, uh the first thing we need to do is to from the client side, we need to clean up the queue, but this is not enough because uh some audio, some artifacts, some data are already in our pipeline. They are still in in the in on the image way out. So, if we keep interrupt the conversation, such kind of garbage data will stack the pipeline and even bring

**[10:39](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=639s)** some performance issue. So, the solutions of that, we take a turn ID on every piece of data and also add a uh rules through a whole of our pipeline like when the turn is interrupt and any output with that old ID will be rejected immediately. And the next interesting scenario is that uh this is the context management problem. Uh let's think about this scenario like the LLM is generating a long sentence, like you ask the AI to count from 0 to 100. Uh and at this time, the LLM finish the generation, but it's still in the progress that the TTS convert back into audio and send to the user. And now the user interrupt halfway. Uh so the problem is if we put the whole sentence the model generated into the

**[11:26](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=686s)** context, into the dialogue manager, uh this will be a problem that in the next turn, the LLM will think, oh, the user have already know everything I have said to him. And this is pretty strange. Uh so the solutions of that, we just let the client side to send out the plate progress to our uh special node. The special node we name it is a false aligner. And the function of this false aligner is that it can make the progress back into works. So our history is actually only what the user have already heard. Uh so next time if you try our latest demo and you ask the the cascade demo the AI to come from zero to turn and you cut it halfway and you ask it to continue and it can just start where it where it left off last turn and instead

**[12:14](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=734s)** of continue from 11. And the next one is the demo. Actually, we prepare a demo to show our cascade system design the performance of the turn taking and interrupt behavior. >> Hey, can you hear me? >> Yes, I can hear you perfectly. I'm here and ready to help. What's on your mind? >> Uh I'm thinking about go out for food. I'm thinking about some Cantonese cuisine. Do you got any recommendations for that? >> That sounds like a great idea. Cantonese cuisine is renowned for its fresh ingredients. >> Okay, so I'm thinking about something spicy. What about that? >> Actually, the traditional Cantonese cuisine is not typically spicy.

**[13:05](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=785s)** It is famous for highlighting the natural flavors of fresh ingredients. >> What do you think of the Mexican food? Is it spicy? >> Mexican food is definitely known for being spicy, but it's much more complex than just heat. It's all about a balance of flavors, smoky, earthy, tangy, and yes, spicy. The spice usually comes from chilies. >> Right. So, I'll just show the demo tell you. >> So, anyway, we have launched this launched this feature about one month ago and since then we have made a bunch of PRs, a bunch of issues to uh further polish the user experience and to polish the performance of that. So, if you interested in our work, so

**[13:54](https://www.youtube.com/watch?v=kjP8xt60Nn8&t=834s)** feel free to scan the QR code, give us star and give us some support. And even you can make some contributions and try our latest demos. Okay, that's all for today's presentation. Thank you very much. Thank you everybody's attention.
