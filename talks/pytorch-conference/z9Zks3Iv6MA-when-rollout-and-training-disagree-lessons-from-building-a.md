---
id: z9Zks3Iv6MA
title: "When Rollout and Training Disagree: Lessons from Building a... - Neiwen Ling & Tianle Zhong"
slug: when-rollout-and-training-disagree-lessons-from-building-a
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Neiwen Ling", "Tianle Zhong"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:43:26Z
video_id: z9Zks3Iv6MA
url: https://www.youtube.com/watch?v=z9Zks3Iv6MA
youtube_url: https://www.youtube.com/watch?v=z9Zks3Iv6MA
tags: []
topics: ["Enterprise adoption & strategy", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# When Rollout and Training Disagree: Lessons from Building a... - Neiwen Ling & Tianle Zhong

**Neiwen Ling, Tianle Zhong**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=z9Zks3Iv6MA) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

When Rollout and Training Disagree: Lessons from Building a Mismatch-Free RL Engine - Neiwen Ling & Tianle Zhong

Modern LLM reinforcement learning systems often split rollout generation and policy optimization across different execution stacks: inference engines generate samples, while training stacks such as FSDP recompute log-probabilities and update the policy. This separation improves throughput, but it can introduce Training–Inference Mismatch (TIM), where rollout and training paths assign different token probabilities to the same sequence under the same model weights.

In this talk, we share lessons from building VeXact, an open-source, a mismatch-free rollout backend used by verl-based LLM RL training to align rollout log-probabilities with the training path. Using VeXact as a diagnostic baseline, we show that small token-level numerical disagreements are not benign: they can independently destabilize LLM RL, alter the effective PPO/GRPO optimization objective. We will discuss practical takeaways for developers building RL post-training systems, including how to reason about numerical consistency, batch-invariant kernels, rollout/training alignment, and the limits of post-hoc algorithmic fixes.

## Transcript

*1,490 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=0s)** Hello everyone. Yeah, thank you for coming. So, uh we are talking about uh so By the way, do you know VRL? I think if you do RL, then you must have heard of VRL. So, which is Yeah, most adopted uh reinforcement learning open source project. And so, this is This is This talk we will share some experience from like this is a subproject of VRL about how to build a training and inference mismatch free RL engine inside VRL. So, yeah, let's get started. So, yeah, I think you have heard of this times four times and and you Yeah, you may get tired of this, but yeah, it's very actually very important to make sure that your numerical from RL engine like VRAM and align with your

**[0:49](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=49s)** training engine like FSDP. So, because the algorithm assumption like GRPO or PPO, they have a assumption that the policy no matter evaluated on which side, they should have the same performance. So, if you break side, then this breaks the most basic algorithm assumption in the reinforcement learning algorithm. So, which will of course degrade your performance. So, yeah, this is the example. So, uh so, in typical FSDP engine and the VRAM RL engine, you will even for the same prompt, you will get end of this different log probs for each token. So, which basically means even for the same model weight, you evaluate on different engines, then it will have different performance. And

**[1:36](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=96s)** which is not expected in the basic reinforcement learning setup. So, yeah. So, I actually this can be quite because your training batch is quite large. Like you may say, "Okay, this is a small. Maybe I Maybe the reinforcement learning algorithm can tolerate that." But it turns out during the training because your model update is cumulative and it turns out that for some tokens the token probability the token probability difference between two side can even reach one. So, basically which means for training engine it may think okay this token must be selected but on the rods side is seems that this token is impossible to be selected. And we have shown that

**[2:24](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=144s)** so by fixing this we can improve your out and stability by a lot. So, you can see that if we do not if you use if you use the traditional real arm rod engine and then the your training will collapse in like 200 or 300 steps but with V exact uh your training will not collapse at all. So, actually, this is quite amazing because this model is a MOE model, which you know has many things to train, like the top K or things like that, but we just that we don't actually, we do not employ any of the rotary play technique because, because our numerical for every token at every layer is the same. So, the top K results is always the same. And actually this QN 30B 83B model is quite large and

**[3:13](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=193s)** um and actually this continues weeks and and it just doesn't collapse at all if you if you fix the numerical problem. Yeah, and one insight is that why why directly using real arm log probs will fail is that uh from the training or from the learning algorithm perspective if we so for the positive advantage trajectories we expect all the tokens from the trajectory would have increased their probability in the updated policy right? And vice versa in the negative advantage trajectory. But if we verify that with our updated policy in the real arm, then we will find that actually some token has reversed their token

**[4:02](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=242s)** probability update direction. And uh, during the collapsing of the VM, can see that the reverse rate of the the token update direction is climbing very fast, and then around 200 steps, the model just uh collapsed. Yeah, so the Yeah, I will quickly go through the details. So, basically we build a very minimal thing uh to have the same numerical performance with the FFDP and uh yeah, less for the details, I'm going to hand to Naman. >> Thank you, Tianlong. Uh now I'm going to introduce our design of V-Exact and uh why you might find it useful. As introduced by Tianlong, the problem V-Exact uh aim to solve is training

**[4:51](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=291s)** inference mismatch. And uh this mismatch can come from different kernel implementation and uh batching behavior between training and inference. So, the core idea of V-Exact is very example. It's very simple. We just use the same Hugging Face model and uh the same batch environment kernels for both inference and the training side. This kind of kernel implementation keeps the tiling and the reduction order consistent across different batch size. And uh with the same weights and the token, we can get identical token log probability. We achieve it with very lightweight implementation, only about 8,000 lines of Python code.

**[5:43](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=343s)** And uh now let's see how V-Exact perform in practice. We use KL Divergence to quantify the mismatch between training and inference. The blue line represents the VOM baseline and the orange line is our V-Exact. As you can see, VOM start with a small mismatch, but it increase when the training progress. But V-Exact stays at zero all the time. So the V-Exact removes the training inference mismatch totally from the IO training procedure. Uh now who would have found the V-Exact useful? I think there are two groups of research. First, the research working on

**[6:33](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=393s)** mismatch correction like TISMIS. For this researcher, V-Exact provide a clean mismatch free reference. You can compare your method against the V-Exact using the same model, data, and IO objective. And from the learning curve, you can see how close it get to the zero mismatch baseline. Most importantly, you can also check whether you introduce any bias into the learning procedure. Second, researchers developing the general IO algorithm. Even if you are not a researcher working on mismatch correction, you might still wonder

**[7:19](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=439s)** how much is the training inference mismatch influences performance of your IO algorithm or recipe. With V-Exact, you can test your algorithm in a totally mismatch free environment. And you do not need to modify or change your IO algorithm. You just need to simply use V-Exact as your inference engine and compare the results with the BOM baseline. This help you to helps you to understand how much mismatch influence your algorithm. Getting started with V-Exact is pretty straightforward. We integrate V-Exact in the world and you only need to run two commands. One for environment setup and

**[8:10](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=490s)** one for example recipe running. And if you want to try your own IO algorithm, you can build on top of our examples. You can find more details in our GitHub repo. So, to summary, our goal of V executor is to provide a clean zero mismatch reference for IO research. Whether you are working on mismatch correction or developing new IO algorithm, we hope you find it useful. V executor is open source and you can find our code on the GitHub and our paper on the archive. Feel free to have a try. Thank you. [applause]

**[8:59](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=539s)** >> Yeah, by the way, uh we are collaborating with the VM guys to ship more models and for zero carrots training in inside the VRL. So, yeah, just keep tuning on the GitHub PRs and yeah, and the VM blog. Yeah, thank you very much. Anyone has a question? [laughter] Yeah, if we got as we got one or two minutes. Yeah. >> So, you mentioned that you are using a batch invariant kernel to um you know, um to to

**[9:47](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=587s)** to uh reduce the um you know, numerical um instability. Uh I was wondering if this change of kernel does introduce additional um like run time. Does it make it slower? >> Uh not at all, actually, because uh in FP8, the deep jam kernel is battery environment out of box. So, you can just use it. So, actually, the most uh how to say, uh challenging part is about attention and but it's still we can implement fixed split size KVA for attention to speed up the decoding. So, in general, even in very large scale, we have tested inside we only have around 7%of end-to-end performance loss. So, yeah that's very acceptable, I think. >> Uh where does those 7%come from if the, you know, kernel is like out of box?

**[10:38](https://www.youtube.com/watch?v=z9Zks3Iv6MA&t=638s)** >> Uh so, because when they are implementing the deep jam kernel, they they do not have any like they do not have any reduction along the K dimension in the jam kernel. So, typically if you avoid like split K or stream K things like that and also avoid twinning your K size for your jam kernels, then you just get a void of the batch matters thing. Yeah.
