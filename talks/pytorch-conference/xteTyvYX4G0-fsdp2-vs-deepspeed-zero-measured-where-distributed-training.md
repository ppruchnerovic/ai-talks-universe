---
id: xteTyvYX4G0
title: "FSDP2 vs DeepSpeed ZeRO, Measured: Where Distributed Training Memory and Throughput... - S. Tanaka"
slug: fsdp2-vs-deepspeed-zero-measured-where-distributed-training
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["S. Tanaka"]
channel: "PyTorch Foundation"
duration_min: 18
published_at: 2026-12-14T00:14:58Z
video_id: xteTyvYX4G0
url: https://www.youtube.com/watch?v=xteTyvYX4G0
youtube_url: https://www.youtube.com/watch?v=xteTyvYX4G0
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# FSDP2 vs DeepSpeed ZeRO, Measured: Where Distributed Training Memory and Throughput... - S. Tanaka

**S. Tanaka**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `18 min`

[Watch the recording](https://www.youtube.com/watch?v=xteTyvYX4G0) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

FSDP2 vs DeepSpeed ZeRO, Measured: Where Distributed Training Memory and Throughput Actually Go - Sho Tanaka, ML/AI Engineer

Sovereign AI starts with a practical question: can you train and adapt models on infrastructure you control? This talk answers the systems half of that question — with measurements.

We added PyTorch-native FSDP2 (fully_shard) to an open benchmark harness alongside DeepSpeed ZeRO stages 0-3 and ran both under identical conditions — same 3B model, same data — on A100x4 (NVLink) and L4x4 (PCIe) Kubernetes clusters.

Three results reshape the usual advice:
- ZeRO-0 OOMs a 3B model on 40 GB GPUs; stage 1 runs it in 22 GB. Sharding is not an optimization — it is the entry ticket.
- FSDP2 delivers 1.8x the throughput of equivalent ZeRO-3 (14.9k vs 8.2k tokens/s) at lower peak memory (13.3 vs 18.2 GB).
- The interconnect decides what sharding costs: FSDP2 resharding spends 28% of GPU time inside NCCL on NVLink — 51% on PCIe.

We will also cover what the tables hide: NCCL watchdog timeouts that look like preemptions, memory fragmentation cured by one environment variable, and why ZeRO-3 beats ZeRO-2 on 24 GB GPUs but not on 40 GB.

You will leave knowing which strategy fits your model size, memory budget, and interconnect — and how to verify it with an open Apache-2.0 harness.

## Transcript

*2,843 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=xteTyvYX4G0&t=0s)** Uh thank you for introduction. So I'm Sho. I'll talk about I'm yeah, today I'll talk talk about the FSDP2 versus DeepSpeed Zero. So the my name is Sho Tanaka, but uh yeah, so I'm honored to be here the before the Tanaka-san is the DeepSpeed committer so the last speaker. But so that we are not the family or not brothers so that but so that I'm really respect to the Tanaka-san is the commitment DeepSpeed committer. So that I'm honored to be here to present before he speak, yeah. Okay, let's get started. So my uh let me introduction myself. So like the uh I'm uh Google Developer Expert, AITP builder. Maybe the there's a few uh Google Developer Expert in the here so that I'm happy to see the uh in person uh for um seeing the Google Developer Expert in the world. And also the

**[0:48](https://www.youtube.com/watch?v=xteTyvYX4G0&t=48s)** Googler is I join I I was a Google Googler in the Google Japan office so is the GTech as department in the customer solution engineer. And recently the uh I was uh I am the full-time employee and also technical advisor AIGML data. And also the I I am organizer is the ML Ops, LLM Ops, the Japan community uh is the founding organizer. And also the OSS enthusiast like the Devoxx Poland, PyCon Greece, Taiwan, SciPy conference. I this week this year I had a lot of talk in the OSS developer OSS or developer conference uh in the world. And also the recently started about recently started to contribute to the PyTorch itself. [snorts] Okay, uh let's deep dive into the uh detail of the my session. So the maybe

**[1:37](https://www.youtube.com/watch?v=xteTyvYX4G0&t=97s)** the a lot of people, yeah, Japanese people also the uh outside of the Japan the people know the about this situation. So like the for example the in Japan, so uh yeah, a lot of organization so maybe the uh caring about like the sovereign AI, so like the uh creating not uh outside of the country, like the in in case like the uh they uh lot of lot of companies are thinking about like the creating the own models or own country model. So for example the Abeja. Abeja is the one of the top AI company in Japan. So that they adopted the Q and 3 to the search internal documents. The uh goal was to the return uh our agent search again when it first result was incomplete. So the Abeja use the continued

**[2:25](https://www.youtube.com/watch?v=xteTyvYX4G0&t=145s)** pretraining, the supervised fine tuning and reinforcement learning. So that uh yeah some uh organization so yeah. So that ultimately so that we we we can create uh uh ultimately so that we can uh if if if we can create it like the uh build or the original the LLM in our country but so that it is difficult. So that uh but so that a lot of the organization or something so that allow us to the pretraining the post training the partially the adapted to the existing model. So that uh uh today I will talk about like the post training part of the for the sovereign AI. Yeah. And also the Geniac. Geniac is a one of the uh top project of the in Japan. So like the this is governed uh

**[3:14](https://www.youtube.com/watch?v=xteTyvYX4G0&t=194s)** uh managed by the uh uh Japan governance. So that uh Geniac also the some project is adopted like like the Geniac uh pretraining the model so that like a queen or GPT or something. Yeah. And also the yeah, maybe the there are you you are already the Pytorch engineer so that uh so a lot of people know already know about it but so that let me introduce the uh brief about it. So that uh 440 GB gigabyte GPU is sound generous but so like the it is difficult to the uh yeah. So managing the these uh GPU something. Uh so like the uh for how to distribute, how to manage them so that uh we think about like the uh

**[4:03](https://www.youtube.com/watch?v=xteTyvYX4G0&t=243s)** distributed training so like the using the FSDP2 or DeepSpeed or something. So, so that uh this is a starting point for my presentation. So that uh without without thinking about it like the I just put the uh uh Q 25 the 3 billion model uh in the uh in this GPU card but so like the run exhausts the memory. So that uh we have to think thinking about so like the post training uh with the distributed the library or OSS. So in my experiments, so that uh we will use like the uh this uh machine so like the four four four NVIDIA A100 the Google Kubernetes Engine job and also

**[4:51](https://www.youtube.com/watch?v=xteTyvYX4G0&t=291s)** the memory is the 40 gigabyte. The GPU interconnect the NVLink is a high performance this. And also the uh comparing it it uh comparing it so that I will also the represent the result of the NVIDIA A100 the 24 gigabyte is a interconnect is a PCIB. So that uh yeah, as you as you may predict so like the PCI is a low performances but so that let me share the uh uh benchmarking the score uh between the these output of the throughput token throughput so the between the these results in the and also the FSDP2 later. And also as as I mentioned earlier like the in this session like the we I talk about like the two libraries comparison

**[5:40](https://www.youtube.com/watch?v=xteTyvYX4G0&t=340s)** so the PyTorch FSDP2 and also DeepSpeed Zero. So that maybe a lot of people already know about it the PyTorch FSDP2 so the uh PyTorch uh or maybe originally originally the yeah PyTorch uh library supported the fully shared data parallel a parallel splits weights the gradients and optimize the state across GPUs. So maybe it's a very simple to use them. So because the PyTorch documentation also uh share providing this documentation in the PyTorch uh official documentation documentation site website. Yep. And also the deep speed is zero is also the popular in the world, I think. So the DPC is a training library like uh it's zero redundancy is the optimizer let you choose to the like the stage. So the deep 0 0 1 2 3. So not this is a

**[6:31](https://www.youtube.com/watch?v=xteTyvYX4G0&t=391s)** not versioning name, so like the stage name. So stage one is the optimizer state uh plus the stage two is a gradient is a shouting and also the weights uh plus weights at the stage through. So that uh uh later I will I will share the results benchmark score in the each stages of stage one, two, three. So the Nvidia uh uh distribute training uh benchmark. Okay, so let's dive into the results. So this is the results about like the uh zero one, two, three and also the uh yeah, zero one, two, three in the queen uh post training score. So that zero one is a peak memory allocation is a 22 gigabyte. Uh but so that yeah, so adding so like the uh shards uh item like the zero two, zero

**[7:21](https://www.youtube.com/watch?v=xteTyvYX4G0&t=441s)** three is uh yeah, also gradients in the zero two is a peak memory is a 20 gigabyte and zero three is also parameters so the shouting in the uh each uh GPU card. So the peak memory is uh 18. So the it's a very uh ideal uh score in uh in the benchmarking. So because uh so that uh adding the increasing the level of the stage in the zero, so that decreasing the peak allocation the each GPU card. So that uh it is a very ideal result. And next is uh let's uh compare the between the SSDP two and also the uh zero three uh about the throughput. But so that before uh before explaining it so that uh I have the uh uh I have to add the noting about

**[8:11](https://www.youtube.com/watch?v=xteTyvYX4G0&t=491s)** the leaf module in the 02 uh 03 because uh honestly the this is uh pointed out by the uh Tanaka san is the last speaker so last week because uh I I I was not sure about this module in the 03 deep speed 03. So that uh I forgot about putting this optional in the 03 but so the performance is a little low but so that if I if we add this optional so leaf module so that performance is throughput performance is uh dramatically the increase. So that if you know the uh this module or something so that I I strongly recommend to the putting it in the post training so the distribute the training in the uh deep speed if you use. So that uh if if you use so this deep module or option uh in the post training

**[9:03](https://www.youtube.com/watch?v=xteTyvYX4G0&t=543s)** so that you can uh gather the uh child modules the weights together with uh enter the this layer. So all five the leaf when the trial the record is a 36 record layer at leaves. So that in my experience so that just uh it shows the 36 decoded layer and also increasing the performance to the throughput. So this is output of the uh output of the throughput the between the uh 03 and 03 with a leap option and also FFP Richard the output throughput. So that yeah so that as I mentioned earlier like the 03 is uh yeah original version is a 8 8k throughput. Uh so that but the no it it maybe the it shows the like the it shows the like the uh not uh

**[9:51](https://www.youtube.com/watch?v=xteTyvYX4G0&t=591s)** good performance in the 03 but so that I just forgot the about adding the like the leaf module option. So if you add the leaf module option so like the 03 is a leaf is a uh 14 uh 14 14 the kilo throughput and also the FFP to the Richard is also the 14 944. So that's almost yeah, same. So that like the uh just uh including just it within the also elabor. So that's all I think that it's almost the same the uh number. So that that I want to say is so that uh we should not for if we uh we don't forget about like the adding so the leaf module option in the 03. So the performance is a total uh tremendously different between them like the 03 and 03 with a leaf output. So almost the uh

**[10:41](https://www.youtube.com/watch?v=xteTyvYX4G0&t=641s)** two times the gap between them. And also the Tanaka san is share the result about it. So the through throughput ranking is flipped on the AWS. So uh from by the this uh uh slide uh since the this slide like I I share the is a Google Cloud the Google Kubernetes engine the output sharing the A100 the four four GPU card, four GPU machine. But so like the uh so yeah, as I shared the earlier uh previous slide so that FSDP2 the shared the performance is a little higher than the 03 with the uh decoder layer, decoder leaf uh layer leaves. But so the Tanaka san shared like the AWS re-launch output. So that uh it shows that like the 03 with a decoded

**[11:31](https://www.youtube.com/watch?v=xteTyvYX4G0&t=691s)** layer leaves is a higher performance it. So that like the I want uh I want to say that so that depending on the environment a little uh little difference between the uh uh performance is in the uh between the 03 with a leaf module and also the FSDP2 the recharge something. So that uh I want to say that so depending on the environment is a uh result is a different. So that if you if you think about it like uh so I recommend so that you think about it like the which so the before starting so that the production environment uh please check so the uh so uh performance on the each environment like the uh 03 is a decoded uh layer, a leaf module and also the FDP to reshard it.

**[12:18](https://www.youtube.com/watch?v=xteTyvYX4G0&t=738s)** Uh next is the results, another results. So that this is the uh peak allocation and also the uh global tokens uh between the 03 with leaf and also FSDP to reshard and no reshard. So interesting thing is uh FSDP to reshard is the peak allocation in the 13 34 gigabyte memory. Uh but so the FSDP to no reshard uh reshard case, so it shows the 13 the 99 gigabyte. Uh just adding so like the 0.65 gigabyte, but so the performance is uh uh approximately the 70% is increasing. So that it's very interesting point. So the just adding so like the 0.65 gigabyte, so that performance is performance uh increase the by 70%. So that if you have any the additional

**[13:07](https://www.youtube.com/watch?v=xteTyvYX4G0&t=787s)** memory the capacity for the memory case, so I recommend it to like the uh so no reshard so that in the FSDP2 so that uh increasing the performance of the uh slow throughput. Uh next is the like the L4 profile. So the between the uh FSDP2 the resharding. So that yeah, maybe as you imaginary easily imaginary like the L4 is also the uh not good performance in the uh GPU interconnect because the just a PCIe. So the uh GPU to GPU communication is a high performance is in the A100 NVLink and also global token is a high performance A100 so the 14 uh 40 kilo tokens. So that's very yeah, yeah,

**[13:57](https://www.youtube.com/watch?v=xteTyvYX4G0&t=837s)** ideally results and also that's not not surprising you, but so like the it's important results to the checking the actual environment. So that how how many the difference between the A100 L4 the uh environment in actual the Google Kubernetes and in the GPU massains. And the last part is a just adding the TPU environment. So not all all not all same the uh parameters the condition or something, but so the just uh yeah, sharing the this result with you. So with the SDD, SDD, so like the replicated the way it's uh faster and use the less memory. So that this is a 3.27 uh billion parameters on the TPU V6E uh for chips. So that SDP SDT peak memory per chip is a 13 gigabyte, but so

**[14:49](https://www.youtube.com/watch?v=xteTyvYX4G0&t=889s)** the SDT SDT throughput across all four chips are 41 tokens per second. So that's just a checking so like the uh throughput uh output is uh high higher than the like the FSDP2 or something. But so like the uh condition is a totally different. So like the this experiment you just using the 3.27 the parameters and also the uh previously the I shared like the FSDP2 result is a a little difference. But so like the uh from this uh example, the results is the TPU is has a high potential to the uh throughput output so the in the SDD throughput all four chips. So that uh I totally so so that if you are interested so protect so that uh TPU performance in your environment.

**[15:38](https://www.youtube.com/watch?v=xteTyvYX4G0&t=938s)** And also the yeah, so maybe the next uh future task so I will I will compare with the between so like a GPU and TPU the same environment and same the parameters the same model uh in the my private work. All right, that is a wrap up. Key takeaway is the first one is a similar speed different memory the peaks on our GKE so the A100 03 the leaf uh leaf reaches so that uh 14 tokens per second and also the memory peak is a 18s. So that but so like the FSDP2 is a 14 the kilo uh throughput and so the 13 gigabyte. pretty on the clipping are deferred but so like that this is a uh interesting the output for the benchmarking in the between the FCTP2

**[16:26](https://www.youtube.com/watch?v=xteTyvYX4G0&t=986s)** and also the uh deep speeds uh 03 leave. And also keeping with uh after four save time. So the FCTP2 the no shared gained the 30 uh 70% in the throughput for the 0.65 gigabyte memory peak memory. So that's very interesting topic about like the if you if you are thinking about like the uh high performance in the throughput so that with the uh high memory so that uh please keep in mind it if you fit your case business case. And also the far last thing is a ranking changing the second node like the yeah depending on the environment like the AWS or GCP or something so that uh little difference between the output of performance. So that uh last thing so like the I want to say like the uh depending on the

**[17:14](https://www.youtube.com/watch?v=xteTyvYX4G0&t=1034s)** environment so the little uh performance is a little difference. So that uh before starting the project the production environment, please check the uh performance on your environment like the AWS or GCP or something. So that's it. Thank you for listening my presentation. Thank you.
