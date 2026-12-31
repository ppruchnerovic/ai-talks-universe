---
id: 8T-8bbcDyCo
title: "Lightning Talk: Running ExecuTorch Applications With Silicon Accelera... George Gekov & Aki Makkonen"
slug: lightning-talk-running-executorch-applications-with-silicon
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 13
published_at: 2026-04-20T20:22:20Z
video_id: 8T-8bbcDyCo
url: https://www.youtube.com/watch?v=8T-8bbcDyCo
youtube_url: https://www.youtube.com/watch?v=8T-8bbcDyCo
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Lightning Talk: Running ExecuTorch Applications With Silicon Accelera... George Gekov & Aki Makkonen

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=8T-8bbcDyCo) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightning Talk: Running ExecuTorch Applications With Silicon Acceleration, in Ultra-low Power - George Gekov, Arm; Aki Makkonen, Alif Semiconductor

Efficient deployment of ML models on low-power embedded systems has been a significant challenge for a number of years. At the same time, these embedded SoCs are all around us—from everyday appliances to the latest smart glasses.

ExecuTorch is a PyTorch-native framework for deploying neural networks on resource-constrained systems. In this session, we show how to build an end-to-end speech recognition application using PyTorch and ExecuTorch—from training a Transformer-based neural network in PyTorch, through quantization, all the way to deployment on a low-power embedded device.

We will introduce the key ExecuTorch APIs for quantization and explain how models are transformed and lowered into a form that can run efficiently on a device. The application is running on the Alif Ensemble E8 SoC, the first implementation of the leading Arm® Ethos-U85 NPU which brings native support for Transformer models to the ultra-low power domain.

Join the experts from Arm and Alif Semiconductor to see how we are bridging the gap between PyTorch and embedded deployment—and how you can bring PyTorch models to silicon-accelerated, ultra-low-power systems.

## Transcript

*1,855 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=0s)** Very good afternoon, everyone. My name is George Geckos and I work as a software engineer in arms executor team and I'm here today with my colleague With Aki Makinen, I work as a staff application engineer at Alif Semi. And we're going to speak to you today about running executor applications with silicon acceleration in ultra low power. So, running speech to text no transformer model on a battery power device, you know, running it very very fast um it's a very hard problem. So, why is that hard? Well, first, how can we run transformer model with silicon acceleration and in low power? Second of all, how do we develop the

**[0:49](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=49s)** end-to-end speech recognition application and how do we deploy the application on real silicon? Well, we're here today to tell you that we basically have answers to all of those questions and we're going to give you the key things that you need to know in order to reproduce this on your own device. So, how can we run transformer model with silicon acceleration with in low power? The Alif Ensemble E8 platform allows you to do just that. Uh Aki obviously works for Alif. Um how can we develop an end-to-end end-to-end application with PyTorch and executor and of course running executor provides the benefit that you no longer need to be passing via any kind of version tools. You can stay fully within the PyTorch ecosystem. Um and how do we deploy the application

**[1:37](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=97s)** on real silicon? We already have an example application that is available on github that anyone from you can just, you know, clone and play with. So, what we do is that we take a PyTorch trained model, a transformer model, we deploy it on the Alif E8 SOC and under the hood the Alif E8 SOC is actually relying on the Ethos-U 85 NPU to do all of the heavy lifting. So, at the high level, uh the speech to text is done by the conformer model. This is a transformer neural network. The training code is available on github. It is just a standard PyTorch training. We haven't had to do anything special in the training code in order to run this on an edge device. We obtain a FP33 FP32 model, we quantize with executor, then we run it with the

**[2:25](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=145s)** executor runtime. Um yeah, so it's a fairly standard pipeline where you have a microphone, you're having a pre-processing, inference, post-processing, and text. And Alif is having a slide where you can see that from this overall pipeline, in fact, the part that takes the most compute is inference and luckily this is exactly the part that we're accelerating with the Ethos-U 85 and with executor. So, what do you need to know from executor standpoint? The first part point part The first part is obviously that you need to have your PyTorch FP32 weights. You can find such weights pretty much all over the place online. And then the first step is going to be to export the model. When you export the model, what you're going to obtain is a trace graph. Then you quantize the neural network, you quantize it to 8-bit

**[3:14](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=194s)** weights and 8-bit activations or 8-bit weights and 16-bit activations. Of course, you need to compile for the target NPU. In this case, we're going to compile for the Ethos-U 85 256 MAC configuration because that's what the Alif E8 SOC has on the on the on the in in hardware. And the result of this compilation step is a PTE file. The PTE file is what you take and you then basically place it usually into the external memory of your device, for example, into the external flash and then the NPU is going to read the command stream and is basically going to perform inference on this PTE file. So, looking into a little bit more detail at the key stages from executor, the tracing uh sorry, the export is happening with the torch exporter API.

**[4:02](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=242s)** Of course, you need to pass the model as well as the example input and you need to pass this in order to deduce the shapes for all the different layers. That's the first key step and this is the entry point for executor. And the second key step is the quantization where you're going to be using the Ethos-U quantizer that is already available by arm is already available within executor and you also need to use the torch IO prepare PTE and convert PTE uh functions. The actual post-training quantization is fairly standard, I'd say. You have to pass representative data set in order to know the quantization scale and zero point for each activation for each weight. You need to know how you're going to quantize the different layers. So, you need to you need to show some real data for that. And last but not least, the API where

**[4:50](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=290s)** we're doing a lot of the a lot of the intelligence, so to say, is the torch transformer lower. So, we partition the graph then we uh lower the NPU part of the graph into an intermediate representation and finally we compile for the target NPU. Thank you, George. Thank you also for rest of the arm team who has been may making this possible this demonstration. Okay, so here is an overall block diagram of our latest generation SOC. It is It is the flagship Ensemble E8 and as the bullet point says here, it's a versatile in ML model deployment. We have three different NPUs there and and

**[5:36](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=336s)** as George put it, uh this is the Ethos-U 85 is now the main main workhorse because uh it has all the all the operators which the conformer model needs. Uh so and and also one thing to note is that the Ethos-U 55s are connected [snorts] to the processor subsystems so that the Ethos-U 85 is actually more free to use. It can be directly used from any of of the cores on the chip. So, in that sense, the NPU choice is easy in this this use case. We initially chose the high performance Cortex-M55 as as the CPU core for this

**[6:26](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=386s)** for this use case. We also measured M55 high efficiency core. Um the conformer model itself in this case uses 11 million parameters. So, when it's quantized to integer eights it cannot be put to the SOC's internal MRAM. So, we used external flash memory for that purpose. This is the development kit that we are offering and I wanted to highlight that we have all the necessary bells and whistles here for this kind of demonstration. There's two different kind of microphones on board and the external OSPI flash is there and you don't even need a debugger probe

**[7:18](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=438s)** because that's also available on board and you can you can flash the the on board on board flash memory with that debugger. So, here we have more like development details. I'm not going to go through each and every every bullet point, but I want to highlight here the first one uh that we ended up into a lot of different kind of problems when we wanted to deploy a PyTorch model before executor torch was existing and and mature enough and and this demonstration proved that we we can now do it natively without all these steps and and concentrate really on the on the

**[8:07](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=487s)** performance and deployment details more. We did an experiment because I mentioned all the already the number of NPUs. We did experiment also with noise reduction model on HE core running the Ethos-U on on Ethos-U 55 NPU. Uh so, we utilized two NPUs of the uh of the full SOC, but we don't have like power power results here for that one. I just wanted to mention it. I I thought it was cool. So, here we have the inference time which is measured in in real hardware in Ensemble E8 dev kits and we run the model uh with the pre-processing and post-processing steps. So, HP core and HE core, there is difference. HE core

**[8:55](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=535s)** runs at 160 MHz and HE core runs at 400 MHz. So, definitely the the pre-processing step is as you can see, it's almost two and a half times uh on on the slower CPU. But, the overall inference time doesn't differ much because because the NPU is is doing the doing the most of the work. And here, last but not least, slide we have power figures. This is measured from from the HP core use case. As I mentioned, there there was also the HE. It's Oh oh yeah, I actually mentioned it

**[9:45](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=585s)** there. So, it's slightly less even though it's only a a bit longer time per inference. So, it uses a bit less energy per inference. There is some some small optimizations probably because we see that the pre-processing step is the the small one one bit in the lower lower line. There's all the pre-processing happening. So and and you can see from the spiking where the NPU actually works. So so there there might be still something something to optimize. But again if we have I I put put a question here that how long would a battery last with such an energy usage. Let's say we take a typical 3-V battery

**[10:35](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=635s)** with a 1,500 mA hours then it would means means something like 16,000 J and then you can do the maths from that 104 4 mJ so I got 43 hours and that would be constant inferencing and there's a duty cycle to take into account because it was something like 700 ms per each 15 seconds of audio. So it would be 36 days of constant audio speech recognition running on this on this platform and then you could still estimate something about the about the use case that probably someone is not pushing the button and speaking all the time with speech recognition on. But anyway as I said there's some

**[11:22](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=682s)** optimization possibilities. I would still conclude that we are quite amazed of these results already. After all we're running a transformer model and just a while ago this kind of device class couldn't have done it at all. So thank you. >> [applause] [applause] >> Anyone has a Thank you. It is fundamentally a very brilliant idea. How do you manage the compiler stack for the same? Yeah. Besides comp PyTorch and Arm side compiler. Yeah. So

**[12:11](https://www.youtube.com/watch?v=8T-8bbcDyCo&t=731s)** very quickly the question is how do we manage the compiler stack here? What is happening is that effectively the compilation happens under the hood. We already support all the operators from this transformer model from the conformer and then under the hood we generate it's called Tosa flat buffer and then under the hood again there is a compiler that is going to take this Tosa flat buffer and is basically going to schedule all the tensors to run on the Mac Blaze Mac based units of the NPU.
