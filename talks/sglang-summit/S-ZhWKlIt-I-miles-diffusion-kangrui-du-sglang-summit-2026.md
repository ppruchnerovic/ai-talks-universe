---
id: S-ZhWKlIt-I
title: "Miles-Diffusion | Kangrui Du | SGLang Summit 2026"
slug: miles-diffusion-kangrui-du-sglang-summit-2026
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Kangrui Du"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-10T22:29:30Z
video_id: S-ZhWKlIt-I
url: https://www.youtube.com/watch?v=S-ZhWKlIt-I
youtube_url: https://www.youtube.com/watch?v=S-ZhWKlIt-I
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Miles-Diffusion | Kangrui Du | SGLang Summit 2026

**Kangrui Du**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=S-ZhWKlIt-I) · [Conference site](https://www.lmsys.org/)

## Description

A diffusion rollout can return an image, video, or trajectory tensor instead of a short list of tokens. Kangrui Du explains what that changes in Miles. He shows how to share a prompt across a group of samples, move tensors directly to the consumer, place reward computation on different devices, and adapt the training loop for Flow-GRPO, NFT, and distillation.

Chapters
00:00 From language-model rollouts to diffusion
01:42 Why diffusion produces larger payloads
03:22 Sharing a prompt across a micro-group
04:48 Moving tensors through the Mooncake data plane
05:50 Adapting the loop to different training algorithms
07:16 Placing and streaming reward computation
09:00 Early stopping in DMD2 and asynchronous NFT
10:38 Score centering and nightly quality checks
13:54 Extending Miles to new algorithms and modalities

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,167 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=6s)** to introduce Miles Diffusion, the diffusion post-training framework built upon SGLang Diffusion and Miles. And for today's agenda, uh we'll first introduce the shared Miles loop between LLM and diffusion, and then I'll introduce some of the latest updates of Miles Diffusion. And finally, we'll together look ahead to the future of diffusion post-training framework. So let's start with the Miles loop. Uh we've we've already witnessed the Miles loop in the like Zhicheng's talk, but uh just in case I just recap it here. And um so this is actually the Miles Diffusion's loop, and it's actually

**[0:53](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=53s)** pretty similar to the Miles one, except that for the prompt dataset, you will have medias and images as the references. And everything is then sent to SGLang rollout, but here we use SGLang Diffusion as our rollout engine. [clears throat] And because we use this rollout engine, we can take full leverage of the problem with them and the optimization stack of SGLang Diffusion to like uh accelerate our inference. And finally, uh all the samples are sent to the reward pools. Um the reward pool are acting uh in a in a streaming manner, so it can overlap with the rollout. And finally, the sample will be trained at FSDB2 trainer and using weight update to update the SGLang diffusion weight. And now let's take a closer look at the

**[1:43](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=103s)** differences between LLM and Diffusion RL. I'll put like these two loops together so we can clearly see the difference. And in Diffusion RL, we're actually meeting two specific challenges. The first is we have pretty large payloads. Just as an example, uh in a RL scenario, uh we have to pass by we have to return the trajectories in latent and the conditions and the result output as well because we have to score for the reward. And this for a video generation task, this can reach like gigabytes per sample, which is crazy. And another another challenge is the diffusion RL is actually still developing in a high speed and not everything is converged as LM did. So we have to consider

**[2:31](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=151s)** flexibility when we're designing the framework. So out of these two challenges, here's what we did in Mars Diffusion. For the big payloads, we we we we let them generate and transfer in a cheapest way. And for the unconverged models and algorithms, we make everything as customizable as we could. And we just put plug everything in and you can just DIY your own pipeline. But on top of that, we also uh we also post the quality control by strict it end-to-end CIs so that we can ship every recipe safely. Okay, so let's now dive deeper into like the highlights I mentioned just now.

**[3:22](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=202s)** Let's first let have a look at our input side of the external diffusion. So uh here's um so here's here's the here's here's what what what we're sending to external diffusion engine. And uh no I I I would like to note that the prompt here although it's it's it's called prompt, it can contain multiple multiple medias because we have to use video and images as references when we're generating them when we're generating the trajectories. So uh uh all the all the mainstream algorithm now for diffusion RL, for example, the flow GRPO and NFT both requires grouped uh sampling for a single prompt. And here uh to like reduce the overhead

**[4:12](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=252s)** of the prompt transferring and also the the encoder stage, we just split the group into micro groups so that for each micro group we can send one prompt to uh to a single engine and the prompt is transferred and encoded only once. And all the all the latents within the single prompt can be denoised together um in a batch. We reached like up to 4.6 times of acceleration in small images for a image using this acceleration technique. And after we generated all the payloads, how are we going to transfer them? As I mentioned like the payload can be gigabytes right? So our default set is just we we do the IO streaming uh and

**[5:01](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=301s)** let them overlap with the GPU loads. Although the streaming can be actually quite useful and can unlock uh the training scales under 100 GPUs, but it can still be a blocker when we scale beyond like 100 GPUs. So uh to tackle that problem, we introduced Mooncake and this is actually together we we introduced it together with Miles, so it's shared between Miles and Miles Diffusion. And with this Mooncake transfer uh we can easily transfer of like gigabytes in just a few milliseconds. [clears throat] And this actually uh enable uh enable unlocks our scaling up to hundreds, even thousands of GPUs. Okay uh

**[5:50](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=350s)** uh the second challenge now comes. So I mentioned that Diffusion RL and Diffusion Post Training are have not like fully converged yet and there are actually many algorithms uh in the market. So how how are the model diffusion support all those algorithms? Let's first look at the rollout side, which is on the top. Uh this diagram actually shows what we did in diffusion for our post-training support. Actually, you have to do generally two things. The first is you have to do some you have to assign some steps to do SD rollout, which is stochastic differential equation other than the normal flow matching ODE. And the second thing is uh and and actually the SD step here are like

**[6:38](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=398s)** marked in orange window. And for and also we have to pass the latent back. Uh that's what you use for diffusion RL. That's your actions in diffusion RL. So on uh the the for other dots in the orange that's the latent we have to pass back. And on the trainer side, we make we make everything just as a plug-in. Uh for each of the algorithm, you just choose your loss type, your batch preparation pipeline, and your SD kernel, and then you can build your own algorithm. And the and the rollout can plug in just as the algorithms. So for the rollout side, we actually supported many forms of rollouts because uh in diffusion RL, which is another difference,

**[7:27](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=447s)** um we we we we usually mix every rollout together. And in a single training, you may have like peak score, OCR, and HPS, and and many many of the rollout. And you have to score like all the samples with this rollout together. [clears throat] And here uh and here we also make a weighted mixture mechanism where where we can mix all the uh reward at at any weights you like. So you can customize your mixture strategy. And as I mentioned, we have a lot of reward here. So actually we have to consider for the scattering of the rewards. Uh each of the rewards are placed separately and either in a they can either be chosen to collect co-located with a trainer or engine

**[8:17](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=497s)** or it can be like directly placed on a standalone GPUs. You you use like this standalone strategy for large reward models like NVM preview. And and actually all the roads here operate at a streaming manner. I also mentioned several slides ago so that it can overlap with the road. Now most diffusion already supported a huge a large like amount of models and this matrix will only like expand in the future and we'll soon see some of the new models join them. So we've talked about what what can be plugged in, the models, the algorithms

**[9:05](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=545s)** and also the rewards. And let's see what can this flexibility unlock. I'd first like to present our DMD case study where we distill minimax H3 into your four-step student. So here in a distribution matching distillation uh we have to sample random random time step to stop. And this is also what we make in the SGL diffusion at the support. We do the early stop and skip the decode stage so that the road process can be accelerated by twice. And here's a mini demo of our like of the video generated by our student. And apart from DMD another work we're currently focusing is async training.

**[9:54](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=594s)** Uh like the diffusion NFT is less is actually less sensitive to the staleness compared to flow GRPO, so we did experiment on that first. So when we're doing the training there actually can be overhead switching models. And we we eliminated those overhead by just doing rollouts for the next batch while we're training this batch and we do it in disaggregated manner. All the weights are transferred by nickel. And by doing this, we successfully cut the overall time step by from 94% 94 second to 75 seconds. For async flow GRPO, the things can be even trickier because

**[10:41](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=641s)** the flow GRPO is very sensitive. But like besides of like supporting existing algorithms, we also developed our own and try some latest [clears throat] fancy algorithm on diffusion as well. So here we actually tried score centering on FP8 rollout for diffusion and with a a step one step async. And surprisingly, the score centering also stabilized the diffusion training. And by doing this, we actually stabilized the FP8 rollout for flow GRPO, which is impossible in the past. And this actually unlocked 16% of the step time acceleration. And finally,

**[11:31](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=691s)** apart from all the like flexibility and all the benefits we mentioned, a very a very critical point about training is like is it is it reliable? Are are your recipe reliable? And and you have to make and you have to make sure your framework can train your model correctly. This is where we like do the quality control. And actually we did a lot of design on the like the recipe control for the for mouse diffusion. First, all the recipes are like divided into like several groups. The first tier of recipes is valid verified. Like they are published with curves like run with like a long run. And for the second tier, we call it proxy gated where the

**[12:20](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=740s)** recipe is like you know is a large scale training and you don't don't want to waste too much GPU on that. So you cut the scale down and do it in a proxy manner. And the final is the fully gated. So for fully gated recipes, they are like they are they are they are run and actually in the CI they are in like they are they are exactly the same as like we published a curve. And note that we actually enabled deterministic mode for all of our CIs. So we do exact bit like bit wise check so that we can ensure none of the so we can ensure none of the not none of the

**[13:11](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=791s)** like the logic mismatch happens in our training engine for all the models. Notably we also do like like param parameter granularity de type control for FSDP 2 which we where we find like actually even BF16 mismatch in a layer norm can like collapse all the training. So we did a patch on FSDP 2 but I just noticed that maybe PyTorch will add this feature in like 2.15 so that's a good news. And finally what's next for model diffusion and the general like post training framework for diffusion. [snorts] So we have done a lot of stuff in like our main main main branch and

**[14:00](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=840s)** some some of the some of the algorithm are working progress. For example the parallel decode distillation the unpolicy distillation for diffusion and diffusion ART which is actually a very popular algorithm we already some of us have already tried and find it works pretty good. [snorts] And also a brand new modality that is the action is actually opening PR on Miles Diffusion and we're like hopefully we'll like do the robotic supports very soon. And looking further ahead, diffusion model actually now train like quite relies on the multimodal LLMs, not only for them to be the reward models, but also be the prompt enhancer like before the

**[14:48](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=888s)** diffusion model. And this prompt like rewrite rewrite mechanism can actually be more effective in proving the DIT performance than the DIT itself according to some of our experiments. So that's what we're heading. Miles Diffusion is first split from the Miles just for like fast iteration and I think it now it's time for Miles Diffusion to come home and merge into Miles. And train with the trainers and roads fully merged will enable any kind of joint training between LLM and diffusion and unlock the full multimodal training in Miles. The repo and the docs are here and thanks for everyone joining us and thanks for your listening. And you can

**[15:35](https://www.youtube.com/watch?v=S-ZhWKlIt-I&t=935s)** trust Miles Diffusion with just like 2 H 100 for the SD 3 recipe. Thanks. [applause]
