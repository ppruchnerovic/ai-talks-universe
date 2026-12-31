---
id: 2jweAgKcT8w
title: "De-mystifying PyTorch for ASICs: When (and Why) To Move Your Development To AI A... Alpha Romer Coma"
slug: de-mystifying-pytorch-for-asics-when-and-why-to-move-your
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 16
published_at: 2026-04-20T20:21:41Z
video_id: 2jweAgKcT8w
url: https://www.youtube.com/watch?v=2jweAgKcT8w
youtube_url: https://www.youtube.com/watch?v=2jweAgKcT8w
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# De-mystifying PyTorch for ASICs: When (and Why) To Move Your Development To AI A... Alpha Romer Coma

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=2jweAgKcT8w) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

De-mystifying PyTorch for ASICs: When (and Why) To Move Your Development To AI Accelerators - Alpha Romer Coma, Kollab Philippines

GPU availability and cost are squeezing ML teams, making ASICs like Google TPUs and AWS Trainium attractive alternatives. But does the software stack hold up? This session moves beyond the datasheets to provide a practical, code-first reality check on migrating PyTorch workloads to ASICs.

We will de-mystify the underlying compiler stacks, comparing PyTorch/XLA (TPU) and TorchNeuron (Trainium), and analyze the 'Compiler Tax' that often surprises developers. Through side-by-side code diffs and real-world benchmarks on fine-tuning Llama 4, Gemma 3, Qwen 3, and training CNNs and ViTs, we will answer:

1. The Code: How much rewriting is actually required?
2. The Performance: Which model architectures thrive on ASICs, and which ones fail due to dynamic shapes?
3. The Debugging: What happens when you hit an OOM or a compilation hang?

Attendees will leave with a clear 'Migration Decision Matrix' to determine if their specific workload is ready for the ASIC leap.

## Transcript

*2,512 words · source: supa (fil, exact timings)*

**[0:00](https://www.youtube.com/watch?v=2jweAgKcT8w&t=0s)** Hello, Ron. Good day good afternoon. Apologies for the for the delay. I was not able to get uh my presentation to work on Linux screen mirroring. Right. So today we'll be talking about demifying py torch for A6. Um this is a fun one. So you have you you already know GPUs you al you have CPUs. Now you may have heard of A6, right? Of TPUs AWS tranium inferencia. So we have all those kind of A6. So what are um they are basically purpose built chips. It stands for application specific integrated circuits. Basically chips for doing specific things. Now these are not limited to AI we can we have chips on for blockchain. We have chips for quantum computing. Uh suppose uh we're just talking about uh AI for now because

**[0:48](https://www.youtube.com/watch?v=2jweAgKcT8w&t=48s)** this this is a pyarch talk. Uh my name is Alpha. I'm from the Philippines. Um uh I'm a senior data engineer. So um I do machine learning on the side as a as a individual endeavor but uh I do I do build data engineering uh data pipelines for my main job. So what we'll be talking about is is actually very quick. So uh we'll be talking about TPUs and its framework by Torcheck salay which is now becoming the torch torch new torch torch TPU as announced yesterday by the Google team. We be also talking about AWS tranium with with its with their framework torch neuronex. We we'll be doing a performance analysis on various machines and uh let's tackle the thing called compiler tax which you might you

**[1:39](https://www.youtube.com/watch?v=2jweAgKcT8w&t=99s)** might not know and then uh talk about common as errors and then some future updates in regards to in general. So, so these are the companies and these are the AI6 and these are the frameworks. So, the main ones being AW Stranium and inferenti purpose built for training and inference and there's Google TPUs with several generations from 1 to 7. There's the Maya uh from Microsoft 100 and 200 that uh never saw the light of day I believe or will see the life of day soon. uh and there's IBM Spire and Intel Gaudi. So it's not um so in the GPU space we have Nvidia and uh AMD and Intel. So for the A6 space we also have these companies and their specific chips. Now what you can see here is most of them target the POCH framework

**[2:28](https://www.youtube.com/watch?v=2jweAgKcT8w&t=148s)** directly. So you you don't need to hook up or maybe you just need to change the device device to uh model to device um configuration and hook up to to just configure TPUs or trainum uh on specific chips. Uh but in their in this in the case of AWS and Google um they have their own framework which is fighter checklurx. So GPUs this is how GPUs work in general. Again, this is a fundamental talk first that's uh so GPUs have arithmetic logic units ALUS that you can they have so many of those that they can do this in parallel compared to CPUs and then that's basically how it goes. They process data in parallel the black is the black and red represents the model parameters and then the white and black

**[3:16](https://www.youtube.com/watch?v=2jweAgKcT8w&t=196s)** represents data and then they process those in ALU in parallel. So you have very fast training. However, compared to GPUs which is actually quite broken now. So there we go. So GPUs TPUs load the model parameters into the chips first and then the data they stream in just like that. So even if it's the mem even if the data doesn't come in in order it can still handle it and then as you can see it's quite fast. Um and why is it fast? Well let's tackle it. Um what are what did I show you? What are they called? So let's begin with the let's begin with you first. you the developer you the machine

**[4:02](https://www.youtube.com/watch?v=2jweAgKcT8w&t=242s)** learning engineer you you do your source code in these machine learning frameworks for in this example it starts neuronex and then it gets comp uh it's it gets compiled by the neuron compiler and then the you provision the trum machine on AWS uh the tranium x tranium 1 x2 x large 32x large has 16 tranium chips and then it has neuron cores and then the sensor engine which does the heavy lifting which I mean Um uh the tensor engine and the for the matrix multiplication of the on the Google side it is in a specialized architecture called the systolic array which you have seen over here this is a systolic array and this is what basically what makes TPUs fast on the hardware side so um that systolic array

**[4:52](https://www.youtube.com/watch?v=2jweAgKcT8w&t=292s)** processes matrix and and matrix multiplication on tensors and then you have these optimized data types um so On the proprietary part, um you have the TPUVM we cannot uh buy those unfortunately. And then they have these proprietary um connections called the ICI interp uh inter uh interp connect interconnect I forgot sorry. So the ICI and the OCS they are basically connecting the chips together and then it they are in the 2D touris topology and then you have um bigger machines uh for the TPUs and then for the AWS side you have the E2 ultra clust cluster you have the same 2D topology and then they have their proprietary um chip connections. So yes. So what you what you notice here is

**[5:43](https://www.youtube.com/watch?v=2jweAgKcT8w&t=343s)** basically they have the same fundamentally the same architecture. I mean this is a high level uh simplification of what they do on the side. Of course they do specialize on different things then they have their own extensions. However, as you can notice uh it's they're basically the same. Uh AWS tranium and TPUs are fundamentally the same. They are built on the same systolic array architecture. They have the same MXQS or matrix multiplication. Uh on the AWS side they have their called tensor engines and then they have neuron course on the TPU side you have tensor course and then TPU chips premium chips right so fundamentally they are the same. So going out to the Pch so you the developer let's go back again and then you develop your source code in their

**[6:30](https://www.youtube.com/watch?v=2jweAgKcT8w&t=390s)** own uh P torch uh framework the PH xray and torch neuronx then that gets compiled down to lazy tensors which I'll show you in a bit um and then once you hit a trigger you convert convert them to high level codes and then uh if if it sees that it already exists and uh it doesn't it doesn't need to um execute them again and then goes to the XLA compiler and then sends them to the device. Basically this is on the py torch side uh what uh pch x side what differentiates py torch x from the regular py torch is that we have this thing called lazy tensor and then you have this um you have this code right so you build z plus uh you assign z to the

**[7:21](https://www.youtube.com/watch?v=2jweAgKcT8w&t=441s)** x + y which which which uh as you can imagine grows over time as you train your model however However, on the on the XLA side you have this thing called vidark step which actually sees like this thing already exist and we see this in the cash already so we execute this we reuse this three times and that's on the pyorch XLA side uh what makes them fast. So in terms of benchmarks um I've gone with a economic machine and then I've gone with the heavy machines um for the uh and I also did multiple providers runpod for the 1XH1 Nebus with the 8XH1 TPU. So the last three are mostly priceed the same.

**[8:09](https://www.youtube.com/watch?v=2jweAgKcT8w&t=489s)** However, because of that fundamental architecture of systolic arrays um you know um because of uh sorry I'm I'm going to go back. So because of these um architecture right of systolic arrays uh how do they compare to the GPUs basically uh within the same price? So for this use case I'll be training or I or I train the restnet 50 on the image nate 1K uh very the industry benchmark for image recognition and then um vision transformer S16 and then find tuned uh on SFT and DPO on these three models GEMA3 Quentry a ministral tree. So this I mean this represents the US these are this is the Chinese models and then this

**[8:57](https://www.youtube.com/watch?v=2jweAgKcT8w&t=537s)** is the French model. So given those models and those training sets um and I'm being unbiased here that I train this on my own. So on H100s you can see the uh the it take it took multiple hours and then on the H each uh 8x H1s it took 2 hours and then the it's kind of close um it's kind of close in performance to the restnet 50 uh to the H100 the V68E and then that's basically it uh I I trained the models so you have this thing called the compiler tax the compiler tax So we have this compile step right um the GPUs themselves, the PORCH has the uh compile um method. So what sets what sets the

**[9:48](https://www.youtube.com/watch?v=2jweAgKcT8w&t=588s)** compiler tax apart is that this is for TPUs and trenium. Um so on you notice on the first epoc or on the first step uh of the epoc um it's it took quite a while. So on the second step and the third step and why does it why does it take so long? It's because it's recomiling. It's building the intermediate representation building the graph that it can reuse later. So it's it's doing this operation sorry it's doing this operation and then once it already has the graph and once you hit the trigger then it goes blazingly fast so that's the compiler

**[10:37](https://www.youtube.com/watch?v=2jweAgKcT8w&t=637s)** tax basically so uh on the first epoc on the first step it's it will basically take a while because it's still compiling and then once uh you proceed to the next step set it goes fast. So for the difference between the step 20 and step 10 it's only around um 3 7 and then it reuses the same uh it reuses the compile uh the graph basically. So now we have that now we know how uh TPUs and trenium are so fast because of their architecture and then um so what are the common basic errors that we encounter? So um so in this case this is a very common error. Um it it's basically once you run your

**[11:25](https://www.youtube.com/watch?v=2jweAgKcT8w&t=685s)** code right and then you try to run it again and then it's uh well the one one is already running you didn't kill it. So you have to stop it and then you basically have to do this Linux command. So have to kill that existing process. This is a very common as error. Then there's the ASIC error of out of memory. So in this case, I'm trying to run on a TPU V4 machine and it has around 32 gigs of um memory and uh I'm trying to allocate 33 gigs and so that's out of memory. So what did I do? I basically set the maximum length from 248 and 124. And that basically reduced the um memory required for the uh training. So some simple migration notes. I know this is kind of fundamental. I know this

**[12:13](https://www.youtube.com/watch?v=2jweAgKcT8w&t=733s)** kind of basic but uh how do you actually migrate from KUDA to Google TPUs and are they viable in the first place? So for if you're going to migrate from KUDA to Google TPU of course you're going to uh encounter XLA compile semantics. some uh operations in um XLA and Google TPUs and trenium that doesn't uh that are not actually implemented yet uh going from KUDA and then what if you want to migrate from TPUs to trenium well those are two separate XLA based compiler tax so that will take um I mean the engineering tax of that will be enormous so the way forward and what to expect um PORCH will still be the standard framework despite the Despite the custom frameworks of PH XLA and torch torch TPU and the AWS torch

**[13:04](https://www.youtube.com/watch?v=2jweAgKcT8w&t=784s)** neuron X P torch will still be their base and then A6 will build will need to build on top of them um for uh for the developers to leverage their ASIC chips right so and and then some very cool stuff coming in the future Torch TPU announce uh that will be released this year and then the 200 um will be in general availability I hope this year as well. And then this is what I'll be doing and I hope you find exciting will be the TPU V7 which is the latest and greatest TPU um version uh and then Tranium 3 which was announced 2025 AWS reinvent versus the uh very powerful Nvidia GB 200 and 300 which I'll be doing that soon on uh so please

**[13:51](https://www.youtube.com/watch?v=2jweAgKcT8w&t=831s)** look forward and I'd like to if you want yourself to try out these TPUs because they are paid you know, um so there's there are three ways as I've heard from Google yester from yesterday's talk and I do owe them a a grat uh a gr I do owe them gratitude because they have um provided me with these powerful machines for free and how you can do them how can you how you can obtain them as well is basically through uh the TPU research cloud so it's a very simple application and then you they literally you know give you free machines for 1 month, 2 months, 3 months, you just have to ask and uh so first way is to go to Kaggle or Google collab to get TPUs. Unfortunately for AWS trenium, you can only provision them

**[14:39](https://www.youtube.com/watch?v=2jweAgKcT8w&t=879s)** on um AWS and uh I don't know if you saw but I didn't have a torch neuron or AWS 32X large um benchmark because I haven't been you know they haven't given me a quota yet. So that's for you as an individual developer. You have to request a quote of first unfortunately and that will take weeks. So uh for the TPU research cloud um do apply to them and then you'll basically receive these powerful TPUs TPU V4 V5 V6 and then if you want the slides and the code on Gitub that I used for the benchmark free to scan the QR codes or type the link. and then I'll be adding so unfortunately

**[15:28](https://www.youtube.com/watch?v=2jweAgKcT8w&t=928s)** because I didn't have quota, I'll be following up on the uh on the GitHub code to basically update it and do the tranium inferenti uh comparison. So these are the references and that's it for me. Thank you so much for listening and hope you have a very nicech conference. Yeah.
