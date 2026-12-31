---
id: No1o1o3FWcE
title: "Open Source Inference at Production Scale - Carlos Costa, Abdullah Gharaibeh & Stephen Watt Keynote"
slug: open-source-inference-at-production-scale-carlos-costa
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Carlos Costa"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:40:19Z
video_id: No1o1o3FWcE
url: https://www.youtube.com/watch?v=No1o1o3FWcE
youtube_url: https://www.youtube.com/watch?v=No1o1o3FWcE
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Open Source Inference at Production Scale - Carlos Costa, Abdullah Gharaibeh & Stephen Watt Keynote

**Carlos Costa**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=No1o1o3FWcE) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Keynote: Open Source Inference at Production Scale - Carlos Costa, Abdullah Gharaibeh & Stephen Watt

## Transcript

*1,707 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=No1o1o3FWcE&t=0s)** Hi folks, my name is Steve Watts. I'm excited to be here today to talk to you about a very important open source project called LLMD. Now, you might be wondering, why is Steve up here talking about a project that's not part of the PyTorch Foundation? So, let me tell you a story about some engineers building some really cool technology. Back at Neural Magic 3 years ago, large language models were exploding and it became very evident that GPUs were starting struggling to run them. And you could distill the problem down to the fact that you were trying to take the model weights that you have and fit them on the GPUs that you had. And so, Neural Magic picked the LLM and went all in on solving this problem and together with the community they did. Fast forward to January of 2025 and Neural Magic is now part of Red Hat. And

**[0:50](https://www.youtube.com/watch?v=No1o1o3FWcE&t=50s)** together with our customers, it became very evident there was a gap. And the gap was scaling from a single server to a production multi-tenant inference service. Think both development and production workloads, models of a variety of different sizes, driving token efficiency for the infrastructure you have, but also meeting the day two operational expectations of the IT and SRE teams for running production services. Now, production services, if you're a hyperscaler, a neo cloud, a telco, an enterprise running your own data center, it typically means one thing, Kubernetes. However, Kubernetes was not created in the way it thinks scale to think about distributed scale-out inference. It thinks more load balancers, spinning up containers as

**[1:40](https://www.youtube.com/watch?v=No1o1o3FWcE&t=100s)** efficiently as possible across the servers in a in a large cluster. And so, we created the LLMD project to solve this problem of teaching it AI aware inference routing, how to do wide expert parallelism, distributed key value stores, disaggregated prefill and decode, all while keeping the project in lockstep with both Kubernetes and vLLM. As the project matured, we eventually moved it to the Cloud Native Computing Foundation, and this had a sort of unifying effect where both the PyTorch Foundation and the Cloud Native Computing Foundation were able to advocate for a single path for production inference. And it also had other benefits. It actually helped us accelerate the development of LLMD because it allowed us to pick the right components for from each foundation to

**[2:28](https://www.youtube.com/watch?v=No1o1o3FWcE&t=148s)** help build the the best thing, the right tool for the right job. And all of these things came together to sort of get to the success and adoption of of LLMD today for performance, for ease, but also for the simplicity of the day-two management for production services. And in the same way that you know, Linux ushered in open platforms 20 years ago, LLMD 1.0 is here today. We have a new open-source software stack for production inference, and we hope that it will bring in a a new open agentic area in the same way that Linux did. So, first thing I just want to say, if you helped contribute to LLMD today, thank you. If you haven't used LLMD today, we'd love to have you as a new user or a new contributor.

**[3:17](https://www.youtube.com/watch?v=No1o1o3FWcE&t=197s)** And with that said, I'm going to turn it over to my colleague Carlos. >> Hi everyone, I'm Carlos Costa. So, let me tell you a little bit how LLMD came together, and especially what is next. So, scaling inference is really an orchestration problem, right? You have to get this right. The router needs to balance KV reuse and load across across multiple instances. Prefill decode is scaling as separate pools, and wide expert parallelism is spanning across many nodes. All of these have to come together to really maximize throughput. This was a common problem. So, last year we joined FOSS with a coalition of partners we founded LLMD. We did not want to reinvent the wheel. So, we built on very solid foundation on open source open standards for Kubernetes. So, taking the inference gateway, for example, we made our LLM D router really treat KV reuse as first

**[4:06](https://www.youtube.com/watch?v=No1o1o3FWcE&t=246s)** class. Building on the leader worker side, this is a disaggregated side APIs and Kubernetes, we made MOE serving production reality. What it means, it's an open source hardware agnostic stack for any model, any engine, any hardware, any cloud. We came a very long way since our launch last year with significant proof points across many domains. For example, with Google platform, a Gemini platform using LLM D with a prefix aware routing to cut the time to first token by a third. On Mistral, deploying LLM D in production for some of the large models. What else do we have example getting three times more throughput with a prefix aware routing. And then, IBM research as well, running thousands of agents in-house, cutting

**[4:55](https://www.youtube.com/watch?v=No1o1o3FWcE&t=295s)** the cost up to 10 times. And this community continues to grow. We have over 500 contributors today. 25 collaborating companies. And they not just a user LLM D, they really shape what is next. So, building everything on everything that we learned from these proof points, we are very pleased today to announce LLM D 1.0. LLM D proved performance, state of the art performance, and now it's time to sustain that performance on day two. When your traffic is competing for priority, you have to do those rollouts for updates and maintenance, all of these without your service going down. So, we have this stable V1 API today that you can build on. And we're bringing very important

**[5:43](https://www.youtube.com/watch?v=No1o1o3FWcE&t=343s)** features, again, to deliver the the the day two operations. Things like the multi-tenant QOS, when you have priority and fairness flow control, zero downtime operations, all of these really focus on agentic workflows. So, this is a state of the art distributed inference, ready for day two. Let's see it in action now. >> Thank you, Carlos. So, I was told to run a recorded demo, but I like to live on the edge. So, who would like to see a live demo? [cheering] All right. So, what you see on the screen is a demo app. We built this demo app to visualize, start, and um monitor a live Kubernetes deployment inference deployment Kubernetes. What you see at the top is in this demo is three user tiers that will be running

**[6:32](https://www.youtube.com/watch?v=No1o1o3FWcE&t=392s)** a gigantic workloads on 1,000 uh GKE agent sandboxes running on 25 Kubernetes nodes. These agents are going to be sending traffic, inference traffic to a shared service. We'll be comparing three services. Kubernetes service, this is our baseline, LMD router, and then LMD router with flow control enabled. All of this will be running on two node pools. One running VRLM on um on uh TPUs using torch TPU, which we will hear about more about about it um tomorrow at the keynote. And the other one is SG Lang on GPUs. And both of them are running uh are serving Gemma 4 model. So, let's go ahead and wake up the agents. So, here you see the agents running in green and then pausing waiting for responses.

**[7:19](https://www.youtube.com/watch?v=No1o1o3FWcE&t=439s)** Um let's look at one of the trajectories here. Um I know we're going to see like it's overwhelming, lots of requests going back and forth. About each trajectory, each session, there are multiple turns that sharing that share a lot of context. So, let's go back and see the status of our stack. So, here we see this is all running through the Kubernetes service. This is our baseline. Um here you see the number of requests being sent by the agents. And here is um the KV cache hit rate reported by each individual server. But, there's a better view. So, let's look at the throughput reported for the whole service. So, it's hovering around 900 900 uh 30 tokens per second. Again, as I mentioned, the KV cache hit rate is around 30. Remember that like for traditional um uh inference uh traditional load balancers

**[8:07](https://www.youtube.com/watch?v=No1o1o3FWcE&t=487s)** like uh Kubernetes service, they do round robin. But, as you know, identical workloads, they share a lot of context across requests. And so, there is a significant opportunity to improve the KV cache hit rate, and that's where RLMD comes in. So, let's switch the traffic to run through the RLMD router. Let's give it a minute to ramp up and switch, and crossing fingers. Hop. So, now traffic goes up significantly. Sorry, the throughput goes up significantly. This is the same hardware running same model server, same traffic. We changed nothing other than routing these requests through the RLMD router. RLMD router does prefix caching aware routing plus load aware routing. So, this is very interesting. You see the KV cache hit rate going up to 75%, so it's almost double. We also almost

**[8:56](https://www.youtube.com/watch?v=No1o1o3FWcE&t=536s)** doubled the throughput, half the latency as well. Let's go back to the stack view and see how our users are doing. So, the individual users here. So, at the lower panel, we see the uh latency, basically waiting latency of each of the three tiers. Again, like everything now is running through a single queue, so the pro tier, basically, is is waiting as long as the free tier. That's not usually what you want. What you want is to have the pro tier waiting the least. So, if we if we switch flow control in, so, let's switch it on, then we see the pro members waiting the least, the free members waiting the most, but they're still getting served. And so, we're protecting the free

**[9:43](https://www.youtube.com/watch?v=No1o1o3FWcE&t=583s)** the we're protecting the pro tier, the the the paid tier, while continuing um to fill the gaps and with with free tier um requests. So, this is this concludes our demo. But, I want to say that this only scratches the surface of what RLMD offers. There are a lot of other features that it offers. What I presented today are two of the basic, but most important features. So, this is RLMD 1.0. It's a high-performance open-source model server and accelerator neutral stack ready for day two and production. Thank you. Thanks everyone [applause].
