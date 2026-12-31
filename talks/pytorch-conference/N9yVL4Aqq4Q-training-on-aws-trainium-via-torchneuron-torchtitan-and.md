---
id: N9yVL4Aqq4Q
title: "Training on AWS Trainium via TorchNeuron: TorchTitan and... - Maen Suleiman & Michael Benayoun"
slug: training-on-aws-trainium-via-torchneuron-torchtitan-and
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Maen Suleiman", "Michael Benayoun"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:40:49Z
video_id: N9yVL4Aqq4Q
url: https://www.youtube.com/watch?v=N9yVL4Aqq4Q
youtube_url: https://www.youtube.com/watch?v=N9yVL4Aqq4Q
tags: []
topics: ["Training, fine-tuning & model building"]
transcript: true
---

# Training on AWS Trainium via TorchNeuron: TorchTitan and... - Maen Suleiman & Michael Benayoun

**Maen Suleiman, Michael Benayoun**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=N9yVL4Aqq4Q) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Training on AWS Trainium via TorchNeuron: TorchTitan and Hugging Face Transformers v5 - Maen Suleiman & Michael Benayoun

TorchNeuron, the native PyTorch backend for AWS Trainium, makes Trainium a PyTorch device, so PyTorch training libraries run on it.

TorchTitan, PyTorch's native distributed training framework, runs on Trainium through TorchNeuron. We show how TorchNeuron enabled that integration and the work it took to enable TorchTitan on Trainium. We then cover what TorchTitan supports there today (eager mode and torch.compile, FSDP, tensor parallelism, distributed checkpointing) and the training use cases it enables, from pre-training to post-training.

Hugging Face Transformers v5 trains on Trainium through its standard APIs. We show how to fine-tune a Hub model with Transformers, TRL and PEFT, and how kernels from the Hugging Face kernel hub apply through kernelize().

We close on what hardware-portable training means when you actually try it.

## Transcript

*1,410 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=0s)** Good afternoon, everybody. Uh, my name is Maen Suleiman. I'm a product manager at AWS. I lead the AWS Neuron. The Neuron is the software stack for Trainium. With me is Michael Benayoun, uh, machine learning engineer from Hugging Face. We will go over Torch Titan and Hugging Face integration and, uh, native integration into Trainium. Thank you. Uh, Okay. So, today in the keynote, we have introduced uh Torch Neuron, which is the native PyTorch backend for, uh, Trainium, which support uh eager mode and torch.compile. Eager mode through a private use one and, uh,

**[0:48](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=48s)** torch.compile through Dynamo backend connected to the Neuron compiler, supporting also our Nikki kernels. For those who are not familiar, uh, with Trainium, Trainium is the family of AI chips that, uh, the Torch Neuron is running on. Uh, uh, Trainium three is the latest generation. It's the fourth generation. And it scales up to 100,000 chips in the AWS cloud. Many frontier models that you are familiar with or using already, uh, run on those chips. So, going back to Torch Neuron,

**[1:36](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=96s)** um, so, Torch Neuron, uh, what it does make, it makes Trainium as a standard PyTorch device. And, uh, the only thing that you need to do in your code, in your PyTorch code, is to change the device, uh, string into Neuron. And then your code will run not changed, uh, without changes, and will support both compile and eager mode in this code. In this code, you see the encoder decoder are compiled and the rest of the code are running in eager mode. And what does that give us? It give us that standard PyTorch ecosystem code and libraries. The same training and serving libraries that you are using

**[2:25](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=145s)** today will run natively on Trainium. And this include libraries like Hugging Face, Torch Titan vLLM Neuron SGLang and more. And today, I will talk about Torch Titan. So, Torch Titan is PyTorch official framework for distributed training. The good thing about Torch Titan that the latest API and features from PyTorch are supported in the Torch Titan. Our goal in for Trainium is to support it without changes in the code. So, especially the models code, we have no changes. How we do this?

**[3:14](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=194s)** We do this by putting all of our changes or specific Neuron code into a Neuron package. And this include recipes of models that are optimized for Neuron Neuron, include optimized sharding, it include our documentation, test suite code and also kernels that are used for example for models that support MoE. In addition to that, we upstream all of our changes to Torch Titan and work with the Torch Titan meta team directly and make sure that the Torch Titan is device agnostic, support Trainium without changes. And as you see here we

**[4:02](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=242s)** have about 10 PRs and RFCs that are still in flight in addition to what was merged already. Uh those will make sure that you don't change anything inside torch titan. And torch titan uses and leverages the same distributed APIs that are used or implemented by torch neuron. Torch neuron support all the distributed APIs supported today by torch by pytorch. And what you see here in the slide is the list of supported APIs and their combination from distributed APIs what supported, including FSDP, FSDP2, simple FSDP, tensor parallelism, expert parallelism

**[4:53](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=293s)** all of that supported. And the bottom line bottoms part of the of the slide as you see here, is example of some of the models that are supported today in torch titan and using those distributed APIs today already. And to run training workloads in torch titan, all you need is just to use a standard script of torch titan setting the core the number of cores and the back end that you you need to use in this case for the llama 3 8B. And you just run your workload without changes. And by this I finish my part of torch titan and I move to Michael to move forward the hugging face

**[5:41](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=341s)** >> Thanks man. So yeah, I will talk about the work we've done at hugging face to make training chips native on all of our collaborators. So to do that first I will focus on the transition we've made from optimum neuron to torch neuron and then I would give examples on transformers, diffusers and the new kind of library. So, before when we started collaborating with the AWS, uh the neuron SDK was based on torch SLA. And because of this, um we had to develop a parallel ecosystem that we put into a library called optimum neuron. And it mostly involved uh writing custom modeling classes to enable Megatron style parallelism, but also custom trainers to uh handle uh

**[6:32](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=392s)** actually. So, we had a neuron trainer, neuron safety trainer, and a lot of reinventing the wheel was um involved. But today, it's not the case anymore because uh Trainium just became a PyTorch device. Uh as long as you install torch neuron X, um the neuron device is automatically registered, and you don't need any extra layer from now on because it supports um eager execution, uh D tensor API for parallelism, and torch compile. And because all of these uh the core features in uh I can face libraries are built on top of this, we also support uh this natively natively uh on Trainium chips. So, here you what you see is the difference between what you needed

**[7:20](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=440s)** before to what you need now. And it mostly consists in uh not importing custom classes anymore and using native uh transformers and TRL code to run on uh Trainium chips. Um also we we support now native parallelism. So, if you want to shard your model on Trainium chips, it's very easy. You just have to load your model with a distributed config, and depending on the parameters you use, you can either use tensor parallelism, or you can also use FSDP, which was not uh supported before. It's a new feature compared to optimum neuron, I mean. And uh you can also combine both. Of course, sometimes you you don't want to do full fine tuning, you want to fine

**[8:08](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=488s)** tune adapters and it's it's also supported. So you just use regular code that you would use on any other hardware and it works on neuron. You just load transformers and PEFT and the good the good the good feature here is that if you shard your model with TP, you can still inject adapters and it will work out of the box. So that's for transformers but you can also you also want to um after you train, you also want to run inference and you can do it. What you just need to do here is in blue. You need to specify that you want a static cache for better performance and to use the neuron backend to use the optimized kernels and fused kernels

**[8:57](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=537s)** for better inference as well. So that's for text. But you can also um generate other things with the HF libraries. Among these, you have images with diffusers. So it's the same story as before. You can specify a parallel config and it will shard the model and then generate the image you want. You can also do do this this with videos. So here we use the minimax H3 to generate a Pikachu on a boat. So that's cool and as you can see here, it's the regular pipelines that you would use with diffusers on GPUs for instance. It's the same code but it runs on tranium chips. Finally, sometimes you want to be able to have better performance. So you can load optimize kernels from the hub and

**[9:47](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=587s)** use them in your model by just specifying a kernel config. So what's next is day zero support for new models, compile cache, more parallelism and more RL fine tuning techniques. If you want more information, you can check this blog post where you can find more details. Thank you. [applause] >> Yeah, thank you very much. Thank you, Michael. Uh and you see in the session as well uh you the QR code for accessing our repo. You can you are welcome to go and try it. And uh visit us at the booth and we have additional sessions here that you can attend as

**[10:35](https://www.youtube.com/watch?v=N9yVL4Aqq4Q&t=635s)** well today and tomorrow.
