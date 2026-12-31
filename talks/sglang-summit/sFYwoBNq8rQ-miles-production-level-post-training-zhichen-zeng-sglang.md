---
id: sFYwoBNq8rQ
title: "Miles: Production-Level Post-Training | Zhichen Zeng | SGLang Summit 2026"
slug: miles-production-level-post-training-zhichen-zeng-sglang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Zhichen Zeng"]
channel: "LMSYS Org Official"
duration_min: 19
published_at: 2026-12-10T22:29:21Z
video_id: sFYwoBNq8rQ
url: https://www.youtube.com/watch?v=sFYwoBNq8rQ
youtube_url: https://www.youtube.com/watch?v=sFYwoBNq8rQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Miles: Production-Level Post-Training | Zhichen Zeng | SGLang Summit 2026

**Zhichen Zeng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=sFYwoBNq8rQ) · [Conference site](https://www.lmsys.org/)

## Description

Zhichen Zeng follows one reinforcement learning run through Miles, from an agent’s first request to the next model-weight update. He shows how session affinity reuses KV cache across turns and how rollout workers can scale and recover separately from training. Examples with different chips, LoRA adapters, and image and video rewards illustrate where training and rollout can disagree and how Miles handles it.

Chapters
00:00 The Miles reinforcement learning loop
02:06 Choosing an environment or bringing an agent harness
04:46 Reusing cached history across agent turns
06:06 Synchronizing weights and managing worker groups
08:38 Decoupling asynchronous rollouts from training
09:46 Model, training backend, and hardware support
12:06 Recovering from failure and correcting numerical mismatch
17:02 Multi-LoRA and multimodal workloads

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,643 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=8s)** Okay, uh we are ready and Yeah, uh thanks everyone for attending our Epsilon summit. There's a lot of like friends from communities and companies. Yeah, welcome. And yeah, I'm Zhicheng. I'm from Reincarn. And today I will be introduce Miles, our Epsilon relative post training uh RF framework designed for production level post training. And I will sharing uh like how Miles work for the uh latest agentic RL task and what new challenges we are faced in past few months. So, uh I will first walk through the agentic RL loop and then the supported frontier models and hardwares. And then we will see uh what changes at the loop

**[0:56](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=56s)** grows, how to scale it, how to keep it stable. And uh we also have some demos for uh diverse workloads. So let's start with the loop first. Uh here is the Miles loop and we can see that the Epsilon engine. So firstly, Epsilon engine generates uh trajectories and then the agentic environment will based on these observations from trajectories and return the action. So this combined uh trajectories and rewards from Epsilon rollout engine uh will be go into the buffer, the data buffer. And then when the buffer is full, uh those batches will send to the trainer. Uh it has three parts, uh Metron, FCDP or Thor Titan. And this one

**[1:47](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=107s)** will compute the loss and also updates the weights by using these batches. So after that, uh you can see the uh the weights from the train uh from the trainer will be sent the epsilon engine for the next round of rot. Okay, and uh the model's response is only one part of the trajectory and the agent also need to uh like run tools, observe the results and also reserve uh receive rewards. So different environment frameworks manage different parts of the uh the loop. And Miles gave the three levels of the integration depending on how much control you need. Uh we can see we have the three levels. It includes the agent loop function. So

**[2:37](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=157s)** here you can design your uh agent loop by using Harbor or OpenA. And on top of that, you can also like do some token recording by the generation function. And uh in the in the last level of that, you can also design some customized rewards or verifier to design your reward function. So this environment combined with Miles uh can be uh deployed uh with the sandbox like provided by Daytona, uh E2B or Modus and app etc. So uh here is the setting server introduced by Miles. So the setting server uh is want to collect Miles training loop with an existing agent harness like Cloud Code, Open Code and a

**[3:29](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=209s)** mini-suite agent. So uh this agent turns uh model outputs into the message uh based on the OpenAI or Anthropic API uh template and then send the conversation back. But when the text is tokenized uh again, this token ID can be changed. So the trainer would then uh be learned from a different token sequence that uh is is totally different uh than the model actually generated. So that's why this session server is very important and the tokenization. And for every turn, we just keep the exact token IDs and the log probabilities and also the expert routing decision. So we just reuse the token IDs from the earlier turns and do the append only to

**[4:19](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=259s)** uh for the following turns. Um besides besides of that, we also support like the agent uh do the forks or retries or compact. So we track this history as a tree and each leaf become a training sample. So those all of these things will be sent to the Miles trainer to uh build the Miles batches. After that, we can also move into the generation size of the agent loop. So generally we based on the epsilon engine uh like like the agentic route is a multi-turn route, right? So on each turn, the agentic will the agent will send the conversation history back to the model. And the engine that handled the previous turn already has

**[5:09](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=309s)** the history in uh in the KV cache. So if we send the next turn to another engine, it has to recompute the whole history and and do the prefill again. So to avoid that, we attach a section ID to every turn and the epsilon router will use it to uh keep the section on the same engine. Uh with the data parallelism, we also keep the section on the same rank uh so that the KV cache can be fully used and improve the prefix cache hit rate. But for the new session, we just choose the least loaded engine to make sure the engine uh KV cache be balanced. So those things we we developed to keep the prefix cache history around uh 96 percentage for the identical task uh

**[6:00](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=360s)** like in the terminal bank training. Uh after the training and the raw size, we also need to consider the collections between them is the weight sync. So after each training step, we also need to send the updated ways to the inference engine. So how we transfer the engine depends on the deployment. Uh the first thing is the collocated. Collocated means that your training engine and the SN engine are uh are deployed and served in the same GPU or same devices. So here we use the CUDA IPC in NVIDIA GPUs. So there's no networking copy. Uh we just uh shuffle the epsilon ways and the max on or other trainer ways in that in that engine. And for the second part, we can also use

**[6:52](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=412s)** some uh like like communications for the uh for for the high speed networking. So it supports the Nico and P2P RDMA transfer by the Mooncake. Uh but if there is no uh fast networking Rubik, you can also use the delta weight update because you know like the RL training is a very fragrant uh model waste change. So we can just use the delta updates to send only the changed bytes through the shared storage. Um and the the figure shows that the uh comparison between the Nico broadcast and the P2P uh RDMA. Yeah. Uh and this is the uh concept in the mouse is a cells. So under the whole

**[7:42](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=462s)** loop, the workers are managed as a cells. So the cells is a group of workers that started. Uh it will be checked for the health. Uh a trainer cell is a is one model parallelism training group like a DP group or EP group. And the server cell is one epsilon engine like a TP engine or DP engine. And controllers get their cells from a worker provider. You can use Ray, uh Kubernetes or any register uh carb you need. So, uh based on that, you can scale out by adding engines or trainer engines, plugging like in some external route or external trainer. Also, when the cell crash, we can survive the failures for one cell at one time. Uh we

**[8:31](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=511s)** can talk the failure uh for tolerance later. So, uh based on all the loop we built, we can give a a very small example for the fully sync training. Uh in the distributed models, the engines and the trainer engines are uh deployed into different devices. So, the road and the training runs in separate GPUs or other devices at the same time. And the data buffer collects them. Uh firstly, road generates like complete groups of the trajectories and then the trainer pulls the ready groups whenever the uh it needs a batch. So, uh with the default scheduler, a new group starts once enough slots for the

**[9:21](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=561s)** group be be free and the concurrency is almost consist. We also support the collocated uh fully sync mode uh on all the share GPUs and the trainer and road uh take take turns. Okay, and then we can move into the supported models and the hardware. Uh like community people and some other companies wants to uh post train a new model the day it comes out. So, there are some models from every major lab uh across the world, like DeepSeek, Thinking Machine, GRM, Kimi and etc. So, we supported together with as you on on the day zero to make sure that people can post train and serve it on their own

**[10:11](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=611s)** devices. Uh and we also do the same thing for the video and diffusion families. And currently we're like introduce this later. Also, we have uh three training backends mentioned before. Uh we use the Megatron by default and FSDP2 for Hugging Face models and TorchTitan, which is a a torch-native training framework introduced by PyTorch team. And this one also gets us uh into TPU and Trainium training. So, on the right, we also like have some uh fast kernels to improve the training efficiency. And like previously, we are mostly based on the NVIDIA or AMD GPUs. And the new

**[11:00](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=660s)** ones are Trainium and TPU. So, here is a Queen 3 MOE module on Trainium 3 and launched by fully async reading tasks. So, uh on the left, we can see the reward climb climbs in 40 steps and the KL diff between the trainer and the rollout engine is also very stable. So, which means that the learning uh goes up and the mismatch doesn't drift. So, on the TPU is the same for uh you can see the same loop for that and uh the performance and the results are very stable for that. Um and based on the TPU, we also support the ICI communications with sync on TPU V7 chips. So, this can reduce the with

**[11:48](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=708s)** sync updates time, which uh is is much faster than the host copy. Thank you. And yeah, we can move to the third part is the stabilities we want to uh build in the mouse. So, based on the sales we introduced before, we can handle some unexpected failure. So, you you like the training time is very long then uh the inference time it can continue a few weeks or few months. So uh we we we actually meet some unexpected failure. Uh on the road side, if one engine fails, uh it helps check, we just send the request to another engines. Uh at the same time, that engine like

**[12:39](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=759s)** restarts, pulls the latest uh ways and join the as long router again. For the training side, it we can do the same thing. Like the step retries on the replica, we uh we are still alive and when when the failure replica comes back, it copies its states from one of them by some uh P2P RDMA uh think from the alive uh chips or those, yeah. And this is the like besides the cell level failure, we also have some other place like the raw engine and the training may disagree. So to solve it, uh firstly we introduced the sexy server to keep the TITO like towing to out. And for the MOE routing

**[13:29](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=809s)** and sparse tension, we have some replay strategies like R3 replay uh to make sure that the MOE routing choose the same experts. And the sparse attention we also have some index replay to make sure that the top K selector select the same index. And for the kernels, we also supported some batch environment kernels uh that's align the forward and back uh forward in and trainer. So this KRD should be zero. Uh we supporting some specific models like Queen and GRM. Uh and the last thing is the acyclic on steel list. So this one uh so uh this one is is introduced by the different that uh training use and the route use.

**[14:20](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=860s)** So, even if the numeric difference is stable and it is uh reduced, it we can also like set a limit for the sample stylus and use some algorithm level corrections when the training on some uh older samples. Um here are two examples for the corrections. So, the first one uh is the score centering introduced some uh external researchers. And uh like even the like in general the score centering just reduce the uh the difference between the training and the rollout engine. And uh in general, it will push the policy uh it it will push the policy in the same uh distributions

**[15:10](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=910s)** and subtract the expected score under the raw distribution. So, that drift will uh go go away. And the second one is also is another one is the top P mask replay. Uh it is very similar with uh some like you can normalize some uh vocabulary uh the the the rollout engine use. So, yeah, we can just skip it. And we also have some other supported like TIS, MIS, maybe you are heard before and just free feel free to try it. So, this is a great example uh introduced for model to show the score centering and other corrections. Uh they use miles to train Queen 3.6 on uh agentic coding task.

**[15:59](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=959s)** And the rollout run across eight rollout groups like a Hopper, uh Empire and Blackwell hardwares and use MP4, IP8 and BF16 to generate the raw trajectories. But for the training, they just use the B200 uh BF uh BF16 training. So, uh this one uh combines different hardware, different precision, and the policy version that could diff uh at once. So, we can see the green uh green curve, the training uh stays stable. And we can see the improvement for this three bench uh Pro V2 improvement for those very uh very still training and it's very

**[16:50](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=1010s)** awesome for uh model team, yeah. Okay, uh the the last part we can look into some diverse workloads that mouse supported. And the first one is Multinora and the idea is very simple. So like lot of users want to train their own adapter and on top of the one shared based the base model. So, every user gets their uh own slot and their own optimizer and we batch the request from different user together. So the GPU, we keep it GPU stay uh busy. And when it's time to sample, just pick up the adapters and the servers many of them in one single batch. We also supported in a tinker API

**[17:39](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=1059s)** for the IO loop and you can just deploy the mouse in your uh chips or devices and just compatible with the tinker API. We also supported IR across like all the modality like image, video, audio in one loop. And uh the trainer shares the SC media uh processor and processor cache, so it can reduce the road mismatch and be very faster than like previous CPU process. And uh we can see some like some examples here. We can see uh the very uh improvement for those tasks. last, besides like coding agent task, we also look into the multimodal agentic

**[18:27](https://www.youtube.com/watch?v=sFYwoBNq8rQ&t=1107s)** task is the computer use. Uh so this this one is like uh one screenshot in and one action out. So it's want to build the rocket on open rocket. So you can see like before RL, we can uh check out the the reward is zero, it fails. But after RL is increased to 0.8 and the model actually get the rocket built. So we also improve that across like the OS world and the COA world to make sure that uh they can be uh finished in those tasks. Yeah, uh thanks everyone. And uh Miles is open source and the code and doc are on the GitHub. And yeah. Yeah, thank you.
