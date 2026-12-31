---
id: TD2LpQsuZv8
title: "Serving Small Language Models with SGLang for Malicious Traffic Detection"
slug: serving-small-language-models-with-sglang-for-malicious
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-09T18:30:35Z
video_id: TD2LpQsuZv8
url: https://www.youtube.com/watch?v=TD2LpQsuZv8
youtube_url: https://www.youtube.com/watch?v=TD2LpQsuZv8
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Serving Small Language Models with SGLang for Malicious Traffic Detection

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=TD2LpQsuZv8) · [Conference site](https://www.lmsys.org/)

## Description

Zhemin Su and Matthew Schulz of Palo Alto Networks explain why their traffic classifier returns a single token and why tail latency matters more than a long generation benchmark for that workload. They trace requests through a regional inference gateway to SGLang workers on Kubernetes.

The team compares serving configurations for a quantized model on one GPU, using p99 end-to-end latency and throughput to judge how many requests it can handle concurrently.

Chapters
00:00 A small model for traffic classification
01:14 Why a single decision needs a latency target
03:32 Real-time and asynchronous inference
05:56 Regional Kubernetes deployments
07:50 Designing a single-token benchmark
10:48 Comparing serving configurations
12:50 Measuring tail latency and throughput

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,414 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=7s)** Hello everyone. Thanks for joining us today. Yeah. Yeah. My name is Jeremy. I'm software engineer from Palo Alto Networks. Today we're going to share our experience how we serving the small language models for malicious traffic detection. We will be covering why we choosing small language models, how we design our overall system architecture, and some interesting findings during our collaborations with Red Hat team. Here's a quick view of today's our agenda. First Yeah. First I will explain why small language models is good use case for security detections and then we'll walk through our overall system architecture and how we deployed with Kubernetes. And

**[0:56](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=56s)** next that Matthew will be talking about our performance benchmark setup, performance testing result, and some interesting bugs we identified from the S G LAN reports. And in the finals we'll be introducing the teams behind this collaboration. Okay. Why we particularly interested in small language models? There are three main reasons. First our use case is decision specific inference. Unlike the traditional transport or identical workflows, we don't need to generate a wrong response context for the reasoning part. We are mainly leveraging the language models to analysis the network traffic and the classifier request we received is belong to benign or malicious. And this turns out our input

**[1:44](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=104s)** input was typically fixed the assistant prompt which tells models what kind of threat you want to detect followed by dynamic network traffic received. And this turns out our workload was mainly focus on the prompt Since we only generate one output tokens for the cafe kitchen result. And the second is low latencies. In the real-time security detection, every millisecond matters. Our service SLA requires to meet the end-to-end latency P99 below than 15 milliseconds. To achieve this, we need to first minimize the prompt prompt preview overheads, scheduling bottleneck, and also maintain a stable and predictable latencies under traffic spike.

**[2:31](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=151s)** Uh third, the compute efficiencies. Currently in our production environment, we are targeting to serving around 70,000 requests per second. At this scale compute uh cost and also the hardware abilities are our major considerations. Usually we are thinking about the smaller models, which means model have the less model parameters. It will turns out it will require less GPU powers and GPU memories to for the inference. So that we have the flexibilities to choose lower tiers of CPUs for the inference. And usually those uh type of GPUs is easier to reserve in the cloud providers. If we can uh make our workload with maximum load and maximum output with lower type of GPUs

**[3:20](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=200s)** which can reduce our compute cost for the well for the cloud operations. Okay. There's missing one slide. Yeah. Uh okay. Uh there's missing one slide that we'll be talking about the system architecture. I can give a brief overview how is our system architecture is designed. We want to build a unified model serving platform to uh to support the various inference framework and the different base model architectures. So uh so mainly our workload in our inference workload have types. One is for the real-time inline inference for the

**[4:07](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=247s)** for security cloud and the cloud services which would need immediate immediate detection decisions. Second which will be the offline inference which will be mainly used for the batch processing, data pipeline and analytics. Both inference workload will go through a unified inference gateways which will be handling the request request routing, rate limiting, preprocessing and post processings. Then followed by our inference gateway will be our our will be our reserver orchestration layers. We will be leveraging reserver orchestration layers for the multiple model deployment replica schedulings and resource allocations. The key ideas we want to of these designs we want to separate

**[4:56](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=296s)** [snorts] we want to having various inference framework based on different base model architecture selections. For example, for decoder-based models we can leverage for the inference. For the encoder-based models currently we are mainly rely on the PyTorch for the model training and we can we can using NVIDIA for the inference. For the traditional machine learning deep learning models and we will be reusing the Onyx runtime for the inference. And in the we have diagram. In the bottom we do have the heterogeneous hardware resources. We can leverage in the NVIDIA and or AMD GPUs or Google TPUs or Intel CPUs for the inference. The key ideas of these designs we want to have give us flexibilities for each different base

**[5:45](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=345s)** model architectures. We can leverage different inference framework for the for the running and also we have different type of hardware selections for us to use. And in order to serving that kind of architecture with Kubernetes here is the diagram. And because our cloud service is deployed across multiple cloud regions, therefore each therefore our model serving platform can be scaled independently in each regions is very important for us. For there we have two examples. First one is we have US Central one and the European West four as two examples. Both regions have its own inference gateway and reserve deployment separated. Within the reserve deployment we had would be cooperators

**[6:35](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=395s)** there there will be we had cooperators requesters and also host re-service control plan reserve control plan. Underneath the reserve control plan we have various dynamic work groups. Those work groups can be provisioned with different hardware resources such as GPU and TPUs. So the key important over there is we want want to have more that flexible model placement. For for example on the left bottom side for model A which can be deployed on either GPU or TPU worker node. For model B it can be deployed on GPU worker nodes only. Because usually in cloud environments GPU and TPU is very hard to reserve and

**[7:24](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=444s)** in some specific regions those resources are not available to use. So we will try if we want to sell specific models we want to try we want to find all the available hardware options we can support this model inference. Okay, next I will be hand over to Matthew to cover the rest. Thank you. >> Thanks Shimin. Cool so yeah, so in this presentation I guess just give some background. So we did test some other model serving frameworks. Obviously since this is SGLang conference want to focus on SGLang. So in this slide I'm just going to introduce the testing set we used to serve our small language model using SGLang. So first at the model infrastructure. So specifically we were serving a 7 billion parameter small language model which our research team had fine-tuned for binary classification task where each data point is

**[8:11](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=491s)** essentially a network payload that we want to label as benign or malicious, zero or one. From that, after we fine-tuned the small language model, we then AWQ 4-bit quantized the model just to make it a little bit more lightweight for a serving workload. And specifically, the compute hardware which we utilized for actually testing out serving our small language model with SGLang was a single NVIDIA RTX Pro 6000 GPU, which as Emmy had mentioned, we had deployed within an isolated Kubernetes pod environment. And then now looking at the inference dynamics tile. So in our testing, we tried to basically model the same request type that we fine-tuned our model on. So we're providing a network payload that we're trying to label as benign or malicious. So we're we're essentially asking the model to generate a single token, which is the classification token, so zero or

**[8:58](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=538s)** one. So just due to this kind of dynamic, it's a very pre-fill dominated workload where the model essentially will just process the input and generate that single token in the pre-fill stage and it won't have to do any like auto-regressive decoding, so we won't have to generate a lot of new tokens. So that's a kind of I guess special case for our workload that we tested. Looking at the token geometry, so specifically each request comprised of 596 tokens which were split evenly between a 298 token static kind of prefix, which is kind of like a system prompt that we fed the model. And this is obviously cache eligible because all requests share that same prefix. And then each request had a 298 token unique payload which obviously differed per request. Finally looking at that last tile there. So to actually run our testing, we

**[9:48](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=588s)** utilize SGLang's built-in bench serving suite. So for these those of you not aware, SGLang actually provides this bench serving client which you can use to run different types of testing on on your SGLang servers. You can run like concurrency testing or saturation testing. Specifically in this presentation, we're going over the concurrency testing results that we that we tested the model. And specifically we tested from one to 8 concurrent clients. So real quick, also for the user you're not aware, concurrency testing is where you have multiple clients sending requests to your server at the same exact time. So it's a good way to kind of determine the capacity of your server since you can kind of see where the throughput starts to level off as you start to increase the number of parallel clients. And then finally looking at the volume. So we actually tested different server configurations,

**[10:35](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=635s)** which for each server configuration, we ran across the 1 through 8 concurrent clients. And for each concurrent client value, we sent 6,000 requests. So in total, each configuration received a total of 48,000 requests. Now looking at the actual server configurations which we tested. So to start off, we kind of did a survey over all the SG Lang flags and settings to kind of see empirically which ones were going to give us the best results and we could do some more comprehensive testing on. So we kind of focused on two flags which are the first being the quantization flag and the second being the attention back end flag. I'm going to explain a little bit more about those coming up, but I'm first going to introduce the specific configurations which we tested, which are the four listed above. So first being the S0, that's basically the default configuration of SG Lang with no additional arguments set. So that's

**[11:24](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=684s)** going to be like the model path, the host, the port number. Just to get like a baseline that we can compare to. Second configuration, the S4 configuration was basically that same default configuration, but this time adding the attention back end with the FA4 setting. Third configuration we tested was the S15, which is setting the quantization with the humming setting. And then finally we combined both those flags into a configuration in the S28 config. And now what do these flags actually do? So on the quantization side, this is essentially controlling the general matrix multiplication back end that SG Lang is running. In other words, this is the low-level software engine responsible for executing the matrix multiplication directly on the physical hardware. And actually by default, SG Lang selects AWQ Marlin for the quantization setting, which is the default for our specific

**[12:12](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=732s)** quantized model. Uh but again through empirical testing, we found that this humming setting, which is humming's compiled general general matrix multiplication engine gave us the best results and hence that's what we went with that setting for. And then second, the attention back end, it's similar. It's controlling the now the attention compute back end. So this is the low level software responsible for executing the dot product attention directly on physical hardware. And again, the default setting the SG line would typically select would be flash infer. But for again through empirical test, we found that the FA4, which is the fourth generation of flash attention, gave us the best results there. Now to actually show some actual results from our testing. So first looking at the P99 and 10 latency across the concurrent client values. So just

**[13:00](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=780s)** looking at this graph, you can see all here a lower number is going to be better, right? So at the very top graph line, you can see that's the default latency values across our concurrent client values. And as we start to add those two flags, which I introduced on the previous slide, you can see that the latencies begins to drop and actually becomes lowest across all concurrent client values when we enable both the flags on the S28 configuration of the SG line. And also in the bottom right, you can see the specific millisecond values. P99 latency values for the C equal to three, those three concurrent clients sending all requests at the same time to our SG line server. And then also looking at from a throughput perspective, so it's kind of a similar trend as in the previous slide. The default and also here the higher the

**[13:48](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=828s)** value right is the better because you want more requests to serve more requests per second. So you can see on the bottom again, the lowest throughput is from our default configuration and it just continues to rise as we add those additional flags. So I think the main takeaway for us is it definitely helps to do a survey of the different flags and different settings that you can set on SG lang. As you can see, sometimes the baseline settings aren't the most optimal and if you play around and do a survey, you can improve the performance. Oh okay. Yeah, so I'm going to go ahead and wrap it up because it looks like we're out of time, but I just wanted to mention throughout our process we found some bugs in SG-Lang engine as well as the bench serving clients, so we were able to contribute back to open source community. I wanted to shout out a few people from Radix Arc who we collaborated with as part of this work Ziche Lingyan, Banghua, and Minji. And then finally I just want to shout

**[14:38](https://www.youtube.com/watch?v=TD2LpQsuZv8&t=878s)** out the people at Palo Alto Networks who are involved in this process, Iris, Shimin myself Qian Haoshe You Mickey, and Shu. So thank you all for your collaboration in the project. Couldn't have done it without you guys. Yeah, thank you guys for listening. Have a great rest of the conference. >> Thank you.
