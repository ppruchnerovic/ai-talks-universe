---
id: IiDWxTFrZN8
title: "Building Portable, Composable Local Agents with ExecuTorch - Mergen Nachin & Digant Desai"
slug: building-portable-composable-local-agents-with-executorch
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Building Portable", "Mergen Nachin", "Digant Desai"]
channel: "PyTorch Foundation"
duration_min: 14
published_at: 2026-11-12T15:41:28Z
video_id: IiDWxTFrZN8
url: https://www.youtube.com/watch?v=IiDWxTFrZN8
youtube_url: https://www.youtube.com/watch?v=IiDWxTFrZN8
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Multimodal, vision, speech & robotics"]
transcript: true
---

# Building Portable, Composable Local Agents with ExecuTorch - Mergen Nachin & Digant Desai

**Building Portable, Mergen Nachin, Digant Desai**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `14 min`

[Watch the recording](https://www.youtube.com/watch?v=IiDWxTFrZN8) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Building Portable, Composable Local Agents with ExecuTorch - Mergen Nachin & Digant Desai

Models are reaching an inflection point where local agents can provide genuinely useful on-device experiences, driven by privacy, cost, latency, and offline needs. At the same time, the ecosystem will not be won by one closed stack. Useful agents will be composed from open standards and open frameworks: agent harnesses, tool protocols, real-time voice interfaces, local model servers, memory systems, and sandboxed execution environments.

In this talk, we show how ExecuTorch can be a vital runtime substrate in this ecosystem: fast large-context execution, memory-efficient multi-session serving, and portability across models, hardware, and deployment targets. The value proposition is broader than running one chat model on a laptop. ExecuTorch is designed to support many model types, including multimodal experiences, across consumer devices, mobile phones, workstations, embedded systems, and future private agent appliances. The goal is to make local agents efficient, composable, and portable.

## Transcript

*2,029 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=0s)** Hello everyone. My name is Mergen Nachin. And I'm here with my colleague Diganta Sai. Oh yeah. And we are software engineers at PyTorch team at Meta. And it's our pleasure to talk about local agents using ExecuTorch. Specifically, we're going to talk about portability in the sense that you want to run everywhere. But also easily composable just like PyTorch. So, I would say today, you know, throughout the keynote speaking, you know, we can actually get a sense that you we are already in an agentic era, right? So, instead of just using chatbots now, in the agents AI is AI agents is able to

**[0:49](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=49s)** do actions on our behalf now. For example, you know, if you look into the coding agents, you know, Codex and Claude are not only coding, but in fact doing all the things that software engineers would normally do, right? Again, investigate, debug, look at CI. Um And about a year ago, we all all have seen Open Claw, you know, that actually showcased what's possible. And today we have Muse, which is a consumer products, personalized consumer product, which is helping consumers manage their finances, lifestyle, and, you know, health. Um but the thing is these are all running in AI models are running in data centers somewhere, right?

**[1:38](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=98s)** And I would say we want to talk about uh local agents, right? So, personalized agents that can run fully locally on your hardware. Um it's still nascent, but you know, it's starting to proliferate. And then there are reasons why this is very important. You know, people do want enhanced privacy and also low latency if you want to interact with like let's say, you know, voice models. Um and uh cost, right? It is quite still expensive to, you know, pay for token cost and you want to utilize some of your existing hardware directly. And uh on the other hand, uh the expectations are quite high. You know, people want to manage really

**[2:27](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=147s)** large contexts as contexts, you know, be able to look into the large code bases. Uh run tool calls and then look at the large documents. And uh moreover, you want to do long horizon tasks, right? Like you want to explore many different paths, explore for many days. You know, these are, you know, the kind of typical flow and people would want to want to do that. And, you know, there are people who also don't want to type all the time, just you know, talk uh talk with their agent through voice uh only and then then and hear back speech to text, text to speech. And, you know, today these kind of local agents uh are [clears throat] running uh in like a local desktop laptop

**[3:15](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=195s)** environments, but we think that we will see soon uh diffuse into IoT space and mobile, right? So, the world is we believe that in the future it will be a cascade head of uh models right running on IoT, phone, personalized laptops and data centers and, you know, there's going to be this kind of orchestration that needs to happen. Um there are really core challenges here, like the available compute on your hardware is very limited compared to server data centers. It has limited compute and you know, memory. And people mitigate or like work around this solution today with inefficient um context management or compaction or KV cache management. Um decode is still memory bandwidth

**[4:04](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=244s)** bound, right? So, you know, if you see like the VLM for in the case of like the speculative decoding and batching is like a table stakes, so we you have to do this nowadays. And on the software side, there's lack of programmability and I would say and uh [clears throat] really if you look into like the local AI, we are basically emulating a running this kind of local server on your computer and you're almost like handicapping yourself to conforming into this kind of existing open AI like APIs. And you know, there's evidences today like Jev and Jev-like uh things are popping up and because this is so hard to program and inefficient, right? So, um you can you you probably are seeing

**[4:54](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=294s)** more and more this kind of needs to be able to embed things embed AI capabilities directly into your AI uh in into your app. And you know, if you once you build it for your laptop, be able to like uh do in different form factors such as phones and IoT, so they really need want this kind of portability. Uh so, I would like to talk a little bit about, you know, we would like to talk about what um how what are the core foundations we are building and executor, how it can be used for local agents. So um for people who needs a quick primer or quick refresher on executor, you know, you know, what this is a framework for deploying

**[5:41](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=341s)** PyTorch NN module PyTorch models into your, you know, into your um edge devices. The way it works is that you you do torch.export to get canonical graph representation of your model and then ahead of time you do completion and resource transformation and generate a um program that can be later on deployed into your runtime and then run on the edge uh, for inference. And uh, really we want to make sure it has like a wide variety of uh, back-end support heterogeneously. We have 15 plus uh, back-end supports and we have our partners in this room and thank you for great partnership everyone. Um, and the the the the main value one of the main value propositions is really

**[6:31](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=391s)** we want to have a consistent authoring like research and deployment uh, um, uh, flow so you don't have get this kind of weird numerics uh, differences uh, and then natively enable right? So embed embed into your app and uh, um, uh, you know, a lot of the the models are written in PyTorch right? So you in so you want to start from you know, let's say PyTorch or model definitions in your hugging face transformers and be able to kind of directly deploy it into uh, into your edge devices easily. So it's natively exportable from hugging face. And uh, I would like to pass now to Digant who will talk more on on what we are doing on the LLM serving part. >> Yeah.

**[7:17](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=437s)** Um, so to facilitate local agents as a framework executor needs to be efficient at serving LLMs um, and have must have state-of-the-art runtime features. So to that we have made some improvements and introduced new new modes in executor to make it more uh, agent friendly. So starting with an example, here is Meta's News Glimmer 30 billion parameter running on uh, M4. Now with continuous batching and speculative decoding which we introduced, it can squeeze out more out of the same device. Those are new features. Um, we have also introduced K quant support and other standard features like prefix caching

**[8:05](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=485s)** uh Uh and KV cash management. Being PyTorch native, which is a DSL first, we also embrace Triton and Helium and other DSLs, allowing us to push performance um for a model on a given device. Uh, you can see on top we have NVIDIA 5090 performance, uh, which is we we use Triton for that. Okay, so how fast are we? So, Silicon Bench is a benchmark designed to evaluate large language models on serving engines for laptop, desktop, on especially on Apple silicon. So, the graphs are the time to first token, lower is better, end-to-end latency, um and output token uh throughput.

**[8:53](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=533s)** Uh, you can see Executor is on par uh with most competitive framework. Um, there is a gap on first token. Uh, we are working on that. But, for the same GGML file, it is on par with llama.cpp on all these metrics. But, this is just Silicon Bench. What about absolute truth? Um, so this is another way to look at the same story. This chart shows various batch mixes, um for example single decode or just decode or mix of prefill and decode for Apple M5. Uh, and you can see all the frameworks tracks kind of the roof line. Um, the takeaway is Executor is keeping up with other framework and being competitive. It is utilizing all the available hardware resources efficiently

**[9:41](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=581s)** under different workload characteristics. Okay. Uh, now after performance comes portability as our title says. Um, this another dimension Executor uh can push more. Um Towards that, we are introducing a new mode in Executor. It's called Executor native. Um This is So, Executor as a PTE is the standard um artifact. It is ahead of time specialized versus PTN is back end agnostic artifact. So, native runtime is a new runtime. It is model agnostic. And it has graph manipulation capabilities. Uh we also leverage some of the leading

**[10:29](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=629s)** on device ecosystem libraries like GGML, MLX, and XNNPACK. We thank them for open sourcing them and making them uh first class library pushing local AI boundaries. So, where are we today? We can run LLM efficiently vanilla LLM. Uh the goal is to run not just LLM but any PyTorch model including multi-modality with with decent performance and full portability. So, towards that I'll show you a quick quick demo. Um So, this is NVIDIA uh NeMo two on three diarization model. The model detects who speaks when in a audio clip. So, here is I ran with eight this is a 100 second audio. I ran with eight

**[11:17](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=677s)** speakers and you can see the for reference the quantized and FP32 matches. And this is the executor PTE. This is quite mature back ends. Um it runs 800 times faster than real time on NVIDIA GPU and 1500 times faster on metal. Uh now for PTN, this is a work in progress but as you can see now for PTE we have multiple different artifacts one per back end. Uh PTN is the same artifact you can use on different back end and it's not as fast as PTE because no ahead of time specialization. But it is decent. Um we we hope to get this in a usable state by the end of the year. Um so, I'll pass it on to Morgan to conclude. Um

**[12:05](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=725s)** >> Yeah, well, this is the last slide I promise I am. We're standing in the way from you and the party flare party. so Anyway, I think that we talked about performance, squeezing out the best performance from the LLM engine, and we also talked about the portability. And I like to like leave one kind of food for thought for future research direction. And you know, we've been talking about tokens, like raw tokens per second, but I do think the next one is like: how can you co-design the model, the harness, and then the LLM engine so that you can optimize for, like, end-to-end latency and end-to-end success rate for a specific task or the eval's? And you want to be subject to available compute,

**[12:54](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=774s)** local compute, and memory. And you know, I do think there's like a three the LLM engine needs to be able to give you a budget information of how much you know, memory you have, how much compute you need to have. The model can reason about plan different sub parallel exploration. And then the harness should be able to do this kind of resource aware scheduling and admission of you know, when to batch, when to do KV cache compaction, when to do eviction rate. So, these are the things that needs to kind of work together. And I think this is probably the future where you want to squeeze even more things because locally it's still very hard today and

**[13:40](https://www.youtube.com/watch?v=IiDWxTFrZN8&t=820s)** I would like to uh thank everyone for coming to our talk and would like to let us know if you would like to discuss more on this front. Thank you. [applause]
