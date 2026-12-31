---
id: qdACUDfVaPk
title: "Agents All the Way Down: Voice AI in an Agentic World | Rissa Cao | SGLang Summit 2026"
slug: agents-all-the-way-down-voice-ai-in-an-agentic-world-rissa
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Rissa Cao"]
channel: "LMSYS Org Official"
duration_min: 11
published_at: 2026-12-10T22:36:39Z
video_id: qdACUDfVaPk
url: https://www.youtube.com/watch?v=qdACUDfVaPk
youtube_url: https://www.youtube.com/watch?v=qdACUDfVaPk
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Multimodal, vision, speech & robotics"]
transcript: true
---

# Agents All the Way Down: Voice AI in an Agentic World | Rissa Cao | SGLang Summit 2026

**Rissa Cao**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=qdACUDfVaPk) · [Conference site](https://www.lmsys.org/)

## Description

A caller pauses halfway through a phone number. Should the voice agent wait, speak, or start preparing an answer? Rissa Cao explains how Fish Audio serves speech tokens, how its full-duplex Live 3 model handles turn-taking, and how it works with a separate reasoning agent. A phone call illustrates the difference between a listener saying “yeah” and a caller actually cutting in.

Chapters
00:00 Building voice models at Fish Audio
02:16 From an open speech model to a voice platform
03:56 Serving text-to-speech models on an LLM stack
04:32 Why human turn-taking is hard to reproduce
05:40 How Live 3 listens while it speaks
07:04 A phone call with pauses and interruptions
09:28 Starting the reasoning model before a turn ends

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,728 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=qdACUDfVaPk&t=7s)** Hi everyone. Uh I'm Risa, one of the co-founder and CEO at Fish Audio. Uh we're a voice model lab. Um over the past year, uh we've actually launched uh nine models as of this week. Uh four of them in TTS, uh two of them in uh STT, uh speech to text, a voice cloning voice design model, and this week we just launched our first full duplex speech to speech model. Um yeah, so over the past year, uh we started an open source as an open source repo called Fish Speech. Uh it's actually built by my our chief scientist, my co-founder, uh her code name is Longyou. You can find him on GitHub while he was a video foundational researcher at Nvidia. And um the team of

**[0:56](https://www.youtube.com/watch?v=qdACUDfVaPk&t=56s)** three of us, like three of us are all Otaku anime fans. Um we're just really bored of the anime game voices, sounds really robotic. So we started building Fish Audio in the open source and we actually operated as a company since last summer and uh we have a more than two 20 million builders and enterprises building on our platform today. Um yeah, uh there are actually three more models that's going to be shipped this year, which I'm really excited to share with you all. Um yeah, so basically, um all of the agent does all the we use agent to do all of the war right now and agent uh and the voice is actually how you're interacting with agent now. So, um beginning of this year, probably 17% of the GitHub pull requests are are

**[1:45](https://www.youtube.com/watch?v=qdACUDfVaPk&t=105s)** drafted um using different agents and now it's like 40 uh percent plus. And um there's more than 150 million people talk to Chat GPT out loud every single week. And one of our customers retail, they running more than 100 million calls um per month starting from like about 30 million calls at the beginning of this year. So there's a huge increase in terms of um the amount of voice interaction that we're using to interact with different agents. And for us, we want to become the default voice layer for every AI. We want to enable every AI, every agent be able to speak, be able to listen, be able to understand. Uh shared a bit of our story where we started from one single compute um um as open source project and now we're

**[2:34](https://www.youtube.com/watch?v=qdACUDfVaPk&t=154s)** serving more than 20 million builders as well as enterprises. And uh most of our uh all of our model we launched so far are open weights and we're obviously very proud to share that we're number one TTS as well as TT model in the open weight uh open source uh world. And um I think uh I shared about us already. Um three co-founders, myself, Shi Jia who's our chief scientist. He's usually known for a long way in GitHub. And Jiahua, he does all the speech recognition and inference stack for us. And that's why I'm in the room because I actually don't know much about inference myself. [laughter] Um I shared the models we've launched over the past year. Um starting from Open Audio S1, that was the first model in the world be able to support open domain emotion control

**[3:23](https://www.youtube.com/watch?v=qdACUDfVaPk&t=203s)** where you are putting all of the audio text emotion um text in brackets. We're now uh we launched Drama 3 October uh 13 um of this year. This is the first one of the model you actually just using natural language direct. For example, you can see that, Lisa, can you speak more confidently? Can you speak quieter? Can you whisper? And um we also just launched Live 3, which are most proud model yet this week, um which I'm going to show everyone live demo very shortly. Um our TTS model actually we just serve them as LMs and we've been collaborating with SG Long um engine uh closely over the past year. Really appreciate the Day Zero model launch support starting from our S1 model to our S2 2.1 Pro model and

**[4:12](https://www.youtube.com/watch?v=qdACUDfVaPk&t=252s)** the recent launch of our Drama 3 model. Um so for any voice agent that we're running as of today, um they don't really feel on the word anymore, but what they're really feeling is like the timing, the pauses where I might stop talking, where I'm uh awaiting, where I'm responding. So um for people that um who most people already know about full duplex models as has been such a thing since the beginning of this year. It really came out of the research lab from beginning of the year and we just launched our full duplex model this year. What it does is actually it speaking, listen and speaking at the same time. There is a gap between um a turn in different conversations about while your LLM is like your LL is no longer

**[5:02](https://www.youtube.com/watch?v=qdACUDfVaPk&t=302s)** waiting, waiting for a speak. Your LLM is already drafting what it's about to say while the other speaker is still speaking. And the times it takes in the turns around 200 milliseconds and time it took to plan the drafting the word in the LLM is about 600 milliseconds. The only way to hit the gap is actually while we are listening the previous speaker speaking, uh you the next speaker is already preparing what you're about to say. That's actually in the real human conversation as well. You don't wait the people full stop. You actually were thinking how you going to respond before that person stop talking. Uh Life 3 uh listen speak at the same time uh and able to decide to respond in as little as 186 milliseconds. And time is what actually learns. It

**[5:50](https://www.youtube.com/watch?v=qdACUDfVaPk&t=350s)** learns like when to stop, when to await, when to recognize, when to respond, when to yield. And uh there is actually a thinking model which is the LLM model behind that's the right answer. And obviously for this one, you uh the 3 you're able to decide which uh you bring your own LLM model. So, um as one agent um um the voice agent that many platform already have it. How it works is we are using Live 3 as the first layer, which is an interaction layer. It decides when to stop talking when it's waiting and responding. And behind it is the LLM model that generates the script, writes the response, the prompt, as well as the tools, the guardrails. And behind that

**[6:38](https://www.youtube.com/watch?v=qdACUDfVaPk&t=398s)** is a tool calling like you're looking up different informations. It take longer time. The first layer is actually the fastest. It's timing in millisecond. And then your thinking model of your LLM model takes about seconds and probably takes seconds to minutes for the tool calling part. Actually, the deeper down the um in behind, the actually longer time it will take. And maybe I'll stop talking for a little bit and just show a live demo for Live 3, which we just launched. I'm going to call this number on my phone. Okay cool. Let's see if you can hear it. >> McDonald's, what can I get? Sorry, I didn't quite catch that. What would you like to order? >> Uh can I get a Big Mac with uh extra cheese? And I also want Actually, I want

**[7:29](https://www.youtube.com/watch?v=qdACUDfVaPk&t=449s)** a no cheese. Uh can I also get extra >> Okay. >> extra patty? I also want it with >> Okay. >> extra lettuce. And uh can you make it a meal with iced coffee? >> Uh-huh. One Big Mac meal coming up. One Big Mac meal with iced coffee, no cheese, extra patty, and extra lettuce. Anything else? >> Uh can you also get me a a 10 piece uh McNuggets? >> Okay. Added a 10 piece McNuggets. >> Uh actually change it to four piece. >> Okay. Changed to a four piece McNuggets. Anything else? >> Uh that's it. >> Can I get name and a callback phone number for the order? >> Uh it's Risa, 917-327-2341. >> Okay. That's 917-327-2341.

**[8:20](https://www.youtube.com/watch?v=qdACUDfVaPk&t=500s)** Is that right? >> Yes, that's correct. >> Here's your order. One Big Mac meal with fries and iced coffee, no cheese, extra patty, extra lettuce, and one four-piece McNuggets, total $14.91. Is that correct? >> Correct. >> Are you still there? >> Yeah, I'm I'm here. That's everything. >> Okay. Your order number is 638178. We'll call you back at your number when it's ready. Thank you for ordering. Goodbye. >> Yes, so basically it's a uh yeah. If any one of you want to build a voice agent, you actually can just go to fish.audio/live3

**[9:08](https://www.youtube.com/watch?v=qdACUDfVaPk&t=548s)** and you can build a voice agent in seconds. And we just did a launch this week. Uh feel free to comment on our X or LinkedIn post. See like just type in the comment what agent you want to build and we'll build a custom agent for you in few seconds and you can experience the live stream model. So um we So basically the way how this works is um while we are actually putting this together in actually call our voice agent of um interactions, the way is this is we are actually betting like the turn is over and then the LM starts early thinking. So if there's a speculation execution for all of this conversation, it start early and then it decide like when you give the

**[9:58](https://www.youtube.com/watch?v=qdACUDfVaPk&t=598s)** confirmation before it starts talking. So sometimes it actually think about how to respond, but it just never result until you stop. We actually wait for the reply tokens to confirm before it actually speak in out loud or it will just throw it away. And the callers will kept talking, the draft it might be thrown away and nobody just hear it. So the tool is never runs on the guest, it actually runs on whenever you confirm it. And this is basically um the model that it runs for live three is interactive model. And uh yeah, I've already shared about uh the live demo and feel free to try it on our platform. So for us, we really want to make voice AI be affordable and accessible for everyone. And uh feel free to break our models.

**[10:48](https://www.youtube.com/watch?v=qdACUDfVaPk&t=648s)** Yeah. [applause]
