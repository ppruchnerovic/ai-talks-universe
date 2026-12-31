---
id: _vKhE_OLvW8
title: "Beyond Multimodal: Building Full-Modal Intelligence with Open Weights | Ryan Lee"
slug: beyond-multimodal-building-full-modal-intelligence-with
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Ryan Lee"]
channel: "LMSYS Org Official"
duration_min: 13
published_at: 2026-12-08T17:39:52Z
video_id: _vKhE_OLvW8
url: https://www.youtube.com/watch?v=_vKhE_OLvW8
youtube_url: https://www.youtube.com/watch?v=_vKhE_OLvW8
tags: []
topics: ["Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: true
---

# Beyond Multimodal: Building Full-Modal Intelligence with Open Weights | Ryan Lee

**Ryan Lee**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=_vKhE_OLvW8) · [Conference site](https://www.lmsys.org/)

## Description

Ryan Lee explains what can get lost when an AI system hands a request from a language model to a separate image, audio or video model. He compares that cascade with end-to-end generation, then shows how MiniMax H3, H3-Image and SGLang fit into MiniMax’s open-model work.

Chapters
00:00 MiniMax’s approach to full-modal models
01:44 What counts as intelligence across modalities?
03:54 How the medium changes what can be expressed
05:08 Cascaded and end-to-end generation
06:30 Shared context in an any-to-any model
07:46 Inside MiniMax H3
10:26 Reasoning before image generation
11:20 MiniMax’s work with SGLang

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*1,639 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=6s)** Hello everyone. Is my voice clear? Yeah, nice to meet you. I'm Ryan and I'm from Mimesis. Today it's my really honor to be here to share who Mimesis and what we really doing. And okay, here we go. If you want one sentence to define who Mimesis and I want to show you this sentence. Mimesis is researching the next generation of AI and we are sharing understanding across modality with full model input and output. So here we go. I will show a video to Is that video Oh yeah. I am not sure if everyone is familiar with the diffusion family model, but if you know it's the S3 is today's most

**[0:56](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=56s)** popular model in the world. There are already many derivative built on the S3 and almost 1,000s of already published to the Hugging Face and all the S3 family model has more than 150 million downloads on the Hugging Face right now. And if you check on the artificial The video generation and there are seven of the top 10 model are generated from the S3. So lots of people ask me that why S3 is so popular and why the S3 is so success. I think it's a big problem to answer, but let's wait back to a very old problem.

**[1:44](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=104s)** So we always thinking about this, what is intelligence? This is an old question. There are many people have the different definition, but this one is a encyclopedia definition is intelligence is very general It's reasoning, plan, solving problems, thinking, idea, learning, and something else. So you can find in these verb there are lots there are low business with modernity. But it's the world thing is that when you find the honey face the all the model are separated from the modernity. You can find the large language model, version language model, or image generation model, video generation model.

**[2:32](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=152s)** So it's weird because when we talking about intelligence it's no business with modernity, but when we build the model it's always defined by the modernity. So let's move on to how our brain works. This is from the Roger Sperry who won the Nobel Prize and it's a experiment in 50 years ago and he found that in our brain there are different part and this part will have the different system. It just like we have a language system on our left brain and our have a image system on our left brain. But they coordinate together then it have the intelligence. So I want to talking about is that all the modernity is need if you

**[3:22](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=202s)** want to build the whole system which we create can have the intelligence. Another example is that if you ask if I ask you how you can drive from the Golden Gate Bridge to here, there are three ways that just like if I only give you test or only give you a image on the map or only give you a video, you can't understand it easily. But if I give the all modernity together it's a whole thing and you can understand only in one seconds. It's been more efficient if you can give the every modernity together. So here can come out the first conclusion is that modernity is the channel to help the intelligence to express. If we only use the language to output, the channel is the channels bandwidth is

**[4:10](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=250s)** very tight. But if we use all modality together, and the channel will express more efficient. So then the basic idea is that how we can build a system can express all modality and all modality into and a modality of output. And if and some guys will say okay, today's code agent just like that kind of drive the agent already can build this sense. Because the large language model can call some image model, video model to generate the video or image. And also the natural language model can use the code to generate the HTML code to use the blender to

**[4:59](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=299s)** generate the 3D video and something else. This can come out the different modality together. Yeah, it's true. But the key point I want to say is that this kind of system are cascaded system. It's not a end-to-end system. So different model come together, they use the human language. They use is in general it's using English. So with a large language model want to generate the video, it's will write a lots of prompt and the prompt is very long. And it's in general it will write in English. And then I will ask another system to to generate a video or generate a image. This kind of thing is very low in efficiency.

**[5:47](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=347s)** And also this kind of system will lost information if if other system can if we input something. Just like if we if I speak to a Codex today and he will turn your turn it your voice input into a into a test and let the test into put into the larger model. So it will lose the term the emotion and something other information. So the end-to-end system will work more efficient if you can build that. The the best the hardest problem here is to how to build an end-to-end model treasure. So this is the basic idea we must thinking about. We want to build this

**[6:35](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=395s)** kind of model three years ago. But it's actually it's very hard for us. We need to combine all the test image video and audio input treasure and let the model share all the context. Then we want to build a very unified transformer and let the all the modality output. So this is a very basic idea and it's three years ago. But recently when we want this system be be more detail and it can very similar into some neural network block and and recently I find this block is very similar with our brain. If you want to build a end-to-end and any-to-any architecture and the model architecture will

**[7:25](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=445s)** looks like the at the right and it has the test encoder vision encoder and the audio encoder and also it need the test all decoder image video decoder and audio decoder. So this is a very beautiful architecture we dream. We we want to build this kind of model. But it's still hard. We actually we didn't finish it. But what we finish is that is is this one. This one is a mini mass H3 which we release 100 days ago. And I I have to say this architecture is very simple elegant scalable. That's the biggest reason I think why H3 today is so success. And use this scalable architecture, we can

**[8:14](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=494s)** trains very efficiently and make the different modality input together and share the context which can gain the most information into the model itself. So with this beautiful architecture, we will have the H3 and the H3 can do lots of jobs which we didn't design at first. Just like it can generate the video re reference and also [laughter] can add the video and generate some the game and film and something else. And this kind of thing is come true very smoothly if at if we first design the architecture and scale with the plenty of data.

**[9:03](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=543s)** I think this beautiful architecture also the reason why H3 is so popular adopted by other company and other lab to fan tune their self model. And also this model works very good well and you can find on the artificial there are seven of ten. And also at the Monday of this week we release the image model which also post a trains by our H3 video model. And we can find this image model has lots of reasoning capability which we didn't know at first. It can draw a whole HTML

**[9:54](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=594s)** still like image. And also can running just like to finish exam and if you input a examining image and it's and it can fill the answer on the image. So >> this kind of a capability we didn't know at first. So it's all control very smoothly and just by very small step poster training. And as I said before, it's three image have a good at the reasoning and the engineering and the physics. And you can find if you open the hunting face today and X3 is on the leaderboard and at the first position today.

**[10:44](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=644s)** Also our model is open source. That's the main reason we grows very fast because for me mass our only has the only nearly 1% compute compete compete with the US frontier labs and we only So for us what we want to do is to just open our full stack and let all the world the researcher and work with us and then we can build we we can make our model grow small faster. And that's why I'm here and we also co-work with and actually long has already supports the minimize several times to help us at the day zero to do good very deep the code optimization on the inference. And

**[11:37](https://www.youtube.com/watch?v=_vKhE_OLvW8&t=697s)** today you you will have the Astrilong's version and you you can inference two K image just in one seconds. That's all I want to talking about today and really sense the Astrilong for host this event. And at the first I mentioned that is the beyond the multi-model and we in me mass we think that the intelligence is actually is beyond the multi-model and it the only need the multi-model can get the final way to arrive the AGI. And that's why we also make our model be open. And the last sentence is our slogan, intelligence with everyone. Thank you guys. [music]
