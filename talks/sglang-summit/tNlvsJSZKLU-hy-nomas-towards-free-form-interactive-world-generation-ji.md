---
id: tNlvsJSZKLU
title: "Hy-Nomas: Towards Free-Form Interactive World Generation | Ji Hou, Weizhi Wang | SGLang Summit 2026"
slug: hy-nomas-towards-free-form-interactive-world-generation-ji
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Ji Hou"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-10T22:41:27Z
video_id: tNlvsJSZKLU
url: https://www.youtube.com/watch?v=tNlvsJSZKLU
youtube_url: https://www.youtube.com/watch?v=tNlvsJSZKLU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Hy-Nomas: Towards Free-Form Interactive World Generation | Ji Hou, Weizhi Wang | SGLang Summit 2026

**Ji Hou**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=tNlvsJSZKLU) · [Conference site](https://www.lmsys.org/)

## Description

Can a generated world remember what was behind the camera a few seconds ago? Ji Hou and Weizhi Wang present Tencent’s Hy-Nomas, a model that accepts new text and camera commands as a scene unfolds. They explain how training data distinguishes persistent attributes from actions that should end, demonstrate inference on consumer and data-center GPUs, and test what the model remembers when a camera returns to a previous position.

Chapters
00:00 Controlling an evolving scene
01:40 One backbone for text, camera, and history
03:28 Training for continuous interaction
05:08 Turning user intent into the next video segment
06:12 Running Hy-Nomas on an RTX 4090 and B300 GPUs
08:28 Evaluating camera control, prompt following, and spatial memory
11:20 Adapting the model to new styles and tasks
13:32 Community integrations for inference and storytelling

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,020 words · source: supa (en, exact timings)*

**[0:09](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=9s)** Hello. Hello. >> Yeah, definitely. >> So, good afternoon. Uh we are the last talk, so we will present something different from previous one. Uh uh this is G. I will present HighDreamer, a video gen based world model designed for free form control. Um in this talk, we will cover five sections. Uh I will introduce the first three, uh interactive interactive capabilities, core methods, inference and deployment. My colleague Weizhi will introduce the next two, experiment results, adoption and community contribution. Okay, uh let me first play the demo video. So, in this demo video, you can see uh the world is generating segment

**[0:59](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=59s)** by segment uh with interleave the prompt and camera control. Uh this is our core capability of free form control. Uh the user can The user can uh prompt arbitrarily and move the camera freely uh to create a new world. For example, this one on the moon, which is quite impressive. Okay, to achieve this capability, uh we specifically designed our model architecture, uh our structure caption and our training curriculum. So, the model architecture is just 8 billion parameter MMDIT. Uh we additionally add the cross attention for camera control and this uh

**[1:49](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=109s)** segment wise causal attention will enable the prompt control. All together, it will enable interleave prompt and camera control. We also maintain a KV cache. the segment-wise causal attention will attend to the KV cache and generate the world segment by segment but with consistency. Uh we also carefully design our caption. Uh we designed it to be a structured JSON format. It has global information, for example, the environment description, uh the subject uh subject attribute. It also has local information such as the action description and also the scene change. Uh instead of captioning the whole video all at once, we caption one segment at

**[2:38](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=158s)** one time. This match the pro process how we uh roll out our world uh segment by segment. So therefore give us more accurate caption with uh fewer hallucination. Uh uh in order to roll out the world segment by segment, we leverage the segment-wise causal attention as I I introduced before. And now, uh building on this one, we further uh propose the action-aware attention. In this attention, the action token can only see itself in the same segment. This prevent the intra-segment action leakage and therefore produce uh way less artifacts in the generation uh such as the repeated action. Uh we have many training stages, uh but

**[3:29](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=209s)** in summary, there are three uh three curriculum that we think very important. The first one is causality. Uh we start from a bidirectional T2V model and we gradually uh transform the bidirectional attention into the segment-wise causal attention, the action-wire uh causal attention uh as I introduced before. And we also propose so-called segment forcing. So this will simulate the inference causality in the training time to improve the video quality. And uh the end, we do the distillation. This will reduce the inference step from 50 to 8 or even four. This is really important to our real-time application. Uh second interaction, uh we inject a prompt control in every training stage,

**[4:18](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=258s)** and in the middle train, we inject the camera control. All together will give us the free form control. Uh the third one is the context length. Our training video are mixed resolution and duration. We gradually uh extend the context length from 180k tokens to 360k. So therefore, eventually, we can generate minute long video with high resolution. Uh I really uh highly recommend you to read our paper for more details. You can Google search Hunyuan-Video archive to get the technical report. Uh the third section is about the inference optimization and and deployment. In this section, I will introduce the prompt enhancer uh and our optimization on the consumer GPU and more advanced GPU, as well as the SGLang

**[5:07](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=307s)** deployment. So first, the prompt enhancer. Uh as I said before, it's a a vision language model. We fine-tune a new vision language model for prompt enhancer. You can see the figure, it's uh autoregressive as well. So basically, the prompt enhancer will take the previous history, all the generated video, and based on current user prompt to generate the prompt for the next segment uh to guide the next segment generation. And our model have uh three components. Uh first is the Hunyuan-Large PE. Uh as I said, it's a vision language model we hosted on the SGLang. And we also have a diffusion model, Hunyuan-DiT. And there's also a VAE decoder, which is actually also a one-step diffusion model. We host those

**[5:56](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=356s)** two diffusion models both on on the SGLang diffusion. Oh, the the VAE decoder is actually a one-step diffusion model. It's very efficient. Not this. Uh okay. We also optimize our model on consumer GPU and advanced GPU with different purpose. So on consumer GPU, uh we want it to run on your local computer. So what we do is we do history uh window with which will cut off the KV cache to save memory. And we use CPU offload to reduce the peak time memory usage. And we also uh quantize the uh the model weights and KV cache with int8. We also reduce the memory. So basically you can see we trade the time for space.

**[6:44](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=404s)** Uh so that we can make uh 10 seconds of video in 85 seconds. I know it's slow, but it make it possible to run the model on your local computer even on a single RTX 4090 with only 24 uh 24 gigabytes memory. Uh on the other hand, we also optimize our model uh on uh B300 for real-time purpose. So we run with tensor parallelism on four B300 so that we can generate a 10 seconds video with only 8.8 seconds. Uh there is 1.2 seconds buffer time, so eventually it's real time. Uh here I show a demo of our real-time application. So you can see we can prompt the monkey like to control it to do the housework.

**[7:33](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=453s)** And also uh it's interleave the prompt and the camera control. If you look carefully it's it's very similar to recently released Genie 4, but it's open sourced. I highly recommend you to download the weights from Hugging Face and try it on your local computer uh instead of, you know, spending dollars or in the waiting list for Genie 4. It's more convenient and and fully open sourced. Uh the next I will uh hand over to my colleague Weizhi for the next two sections. >> Uh in the next chapter, I will introduce how we build up our benchmark and show some experimental results. We build up a 280 test case benchmark. It contains four sub benchmarks. The first one is about segment level monitor and text

**[8:22](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=502s)** control. It use pure prompt to control the model to generate segment by segment word. It evaluates the instruction following and the physical plausibility of the model. The second is about the camera navigation. It use pure key events to control the camera of the word. It evaluates the camera control capability. The third is the most interesting and new. Uh we evaluate the interleaved text or camera control capability of the model and it focuses on the instruction following physical possibility and the camera control capability of the model in one continuous word generation session. And the fourth one is about spatial memory. It evaluates the memory consistency of the model. Here is the way we evaluate the special memory. We just select a static anchor object in

**[9:11](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=551s)** the whole space and then we perform some symmetric movements. For example, we first move left and then move right. If we can see the anchor object like the record player in this space will disappear and reappear again without any change to its shape and appearance of this. We will regard the model has very good spatial memory. In the prompt following capability evaluation of the first benchmark, the multi-turn text control benchmark, we achieve strongest gains over the two competitors. These are also open source models like the Happy Oyster from uh Alibaba and Limbo World from Ant Group. The second thing is about the evaluating of the multi-turn interleaved text

**[9:59](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=599s)** camera control capability. And this is the most pioneer feature of our model and we can achieve a much larger win rate over the competitor, the word, for example, 75 percent win rate in the instruction following for this benchmark. For the spatial memory evaluation, Gen 3 achieved the best. It is because that it adopts a lot of training data like the street view data from Google Map, and these data are commercial and confidential which we don't have access to. Uh but our model is still the best among all open source models. We are a little bit better than Happy Oyster and much better than Limbo Word. 3 days after the release of our model, the Gen 4 is also released. Since we

**[10:46](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=646s)** don't have the access to its API, and we just select some official demos and perform the side-by-side comparison from our open source model to the Gen 4. And in this hot air balloon scenario, it's clear that both the two models can perform very high quality camera control as well as the on-par visual quality. The next chapter is about the adaptation for our model to the downstream tasks and some community contributions. Firstly, we just perform the support for the training free image to video or

**[11:33](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=693s)** image to word generation mode. The way is like we have a reference image as an input, we repeat it for 120 times as the first video segment. And after that, starting from the second segment, we can take the input from the user's camera or text input and then roll out the whole word generation segment by segment. Here is an example. Uh this is we take a picture of the QQ penguin mascot in our entrance of the Palato office. And then we perform a lot of interesting prompt control like make the QQ penguin jump or wave his hands. And it just leads to this very interesting demo video. Uh the way we perform the adaptation

**[12:27](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=747s)** from our model to the downstream task is to perform the LoRA fine-tuning on the non-distilled base checkpoint, and then we will have this LoRA weights to be merged with the distilled four-step checkpoint to perform very efficient inference. Here is an example like we collect 128 robotic control data samples from real source world, which is a DaArm robotics control data set, and it's clear that adapted model can control the DaArm to complete the robotic control task of split two cups. We also collect a data set of cinematic

**[13:20](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=800s)** style adaptation data like films and movies to perform this cinematic style adaptation. The video quality of the checkpoint will be significantly improved. We thank for the community contributions from a lot of our contributors, uh and especially thankful as you long for supporting the inference engine. Our model is originally designed for GPU inference like the commercial GPU of 4090 or some enterprise level B300, but there are some uh community contributors which help us support the TPU inference and the video quality has no drop. Uh Prelulu is a startup focusing on

**[14:10](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=850s)** interactive micro dramas and use our model to support this inference. And you can talk to the characters and explore different story passes through the text based control. Since our model don't have the audio output, some contributors add LTX 2.5 audio to our output video to support the audio video output. We open source everything including the inference and fine tuning code and the technical report on archive as well as the model checkpoints on the hugging face. Our second URL is our free and no wait list demo URL and if you're

**[14:58](https://www.youtube.com/watch?v=tNlvsJSZKLU&t=898s)** interested in it, please give it a try. And that's all for today. Thank you all for listening.
