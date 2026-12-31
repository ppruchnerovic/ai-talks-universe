---
id: SQ0t-cThdGQ
title: "Find the waste hiding in your accelerator fleet"
slug: find-the-waste-hiding-in-your-accelerator-fleet
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 16
published_at: 2026-12-14T10:52:47Z
video_id: SQ0t-cThdGQ
url: https://www.youtube.com/watch?v=SQ0t-cThdGQ
youtube_url: https://www.youtube.com/watch?v=SQ0t-cThdGQ
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "agentic ai", "amazon cloudwatch", "cloud operations", "cop361", "developer / engineer", "devops engineer", "generative ai", "monitoring & observability", "solution / systems architect", "steve mccurry"]
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# Find the waste hiding in your accelerator fleet

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `16 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#agentic ai` `#amazon cloudwatch` `#cloud operations` `#cop361` `#developer / engineer` `#devops engineer` `#generative ai` `#monitoring & observability` `#solution / systems architect` `#steve mccurry`

[Watch the recording](https://www.youtube.com/watch?v=SQ0t-cThdGQ) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

GPU and AI accelerators are the most expensive resources your teams run — and the hardest to observe when shared across teams. Most platform owners can't tell which workload is using which device, whether it's working or idle, or what a stalled run is costing per hour. When something degrades, teams find out after a crash or a surprise bill. This lightning talk explores how to spot what's sitting idle, pinpoint a failing device without sacrificing the healthy ones around it, and prioritize fixes by how much spend you can recover.

## Transcript

*1,828 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=0s)** Hi everybody, my name's Steve. I'm a principal product manager with CloudWatch. I'm going to talk to you about finding waste in your accelerator workloads, GPUs. Because of the time we have available, I'm going to talk quite narrowly around the inference workload. And we're going to focus on running on Kubernetes EKS. So here's the scenario. Your latency is above your SLO. It's too high. Your GPU bill keeps growing. What is the right action to take? Number one, add GPUs. Number two, add GPU memory. Number three, batch more requests.

**[0:49](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=49s)** And number four, lower the back size. Anybody know the answer? Okay let's find out. So to answer this question you really have to know something about the anatomy of an inference request and in general the request can be thought of as two separate processes. The first process is the pre-fill, and this is where the context and the prompt is processed. This first step is bound by compute, tensor calls in this example. The second phase is the decode phase, and the decode phase works in steps to produce the result,

**[1:41](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=101s)** the response, and this is limited by memory. So for example on an 8 billion parameter model that's 16 gigabytes of memory on every step so it's really important to measure from an observability perspective these two steps independently have SLOs around each and to look at the metrics associated with each independently so on the first the pre-fill the time to first token is important and on the decode the insert token latency. Okay so let's find the waste.

**[2:30](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=150s)** So we're looking at our dashboard and we see the GPU utilizations already a hundred percent. However the compute that what's happening inside the GPU is down at six percent. So this is the tensor core activity. It's really important to look at what's actually happening on the GPU rather than just looking at the GPU utilization. It's not going to give you the full picture. So the gap in the middle, the 96%, is waste. It's your GPU not performing to the max. So let's look at the queue. So typically the inference workload is hosted by an inference framework, VLLM, for example,

**[3:23](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=203s)** SGLang, and there are multiple components in that inference workload, and you need to look at the metrics from each of those components to get the full picture. So in this case, we're looking at the queue. The queue is telling us that, on average, the decode step is processing eight requests. There are no requests waiting in the queue, and the cache is lightly used. The other important thing in terms of analyzing the waste is to tie the waste back to a specific owner. So, for the Kubernetes inference workload, that means a labeling strategy.

**[4:14](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=254s)** Often customers are using the namespace to represent ownership, and in the tool I'm going to show you, if you have a labeling strategy in place, you can leverage this to aggregate, slice and dice your metrics, and understand utilization of waste by the teams or the labels that you've implemented. There are some differences between NVIDIA GPU and Amazon Neuron. There's a couple called out here, but there are differences in the metrics and it's important to do your homework on the specific hardware, the models that you're using to understand the

**[5:02](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=302s)** specific metrics, but the concepts that we're showing you can be applied across all workloads. Okay, so first step that we've just gone through is measure everything, get visibility. The next step is fix the issue. So I've created this simple two-by-two matrix to understand where our workload is, you need to look at the compute, which is the tensor calls on the left, and you need to look at the queue along the bottom. So, for example, if the compute is idle and there's no request set waiting, you're over-provisioned. You don't have the throughput to maximize this GPU. If your tensor calls are busy and there's no

**[5:54](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=354s)** requests waiting, then you're perfectly balanced, you're fully utilized, nothing to do. If your tense calls are busy and you have requests waiting, then you're saturated, add capacity, scale up. If your tense calls are idle and you have requests waiting, then look at your configuration. There's likely a setting that's holding you back, could be batch size, could be cache. The next question is what is the right hardware to run my workload? And we have lots of options with lots of different configurations. Long prompts need more tentacles. Long answers need more memory speed.

**[6:44](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=404s)** Lots of users need more memory space. So the bottom line is you have to understand the shape of your traffic, the shape of your workload to choose the right hardware underneath. You need to maximize for the constraint that you expect to see in your specific workload. Doubling the memory speed roughly doubles the number of tokens per second. G6E has about a quarter of the P5's memory speed, so it writes about four times slower, even though it has more tentacles. Check your own mix. And then thirdly you need to understand did the optimizations that you put through work.

**[7:34](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=454s)** Throughput is a rough measure but the challenge is if you keep increasing throughput you may be getting a negative impact on latency. So a better measure is what we call good put. Good is the number of requests that are meeting your SLO for latency. And what you see here is that at some point as you're increasing throughput you've broken good put. So good put is a much better measure of whether your throughput is actually maximized. You want to maximize that good put hill. So why is this important? This is really expensive hardware. The H100

**[8:24](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=504s)** 688 an hour is busy whether it's idle or not. You need to govern this by tracking the cost per million output tokens. We'll look at a demo in a minute and you know twice the number of tokens from the same GPU past the cost per token. The best way to maximize your spend, your cost is to double the throughput, to increase the throughput and to do that you need to look at all of the concepts that I've mentioned so far okay so I'm gonna jump into CloudWatch how many of you have

**[9:15](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=555s)** seen CloudWatch Omni yeah okay so this is a brand new interface for CloudWatch if anyone's familiar with classic Cloud Watch, this is a different experience. So this is ground up rebuild, built for the AI age and lives outside of the AWS console. So this is the application map

**[10:03](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=603s)** within the CloudWatch Omni console. I've instrumented my inference workload and I can see it on the map. open etc. If I drill down by selecting open, I open the Accelerator Compute Insights dashboard, which gives me a richer set of signals. It also gives me some of the common configuration options for being alone. Additionally, Accelerator Compute Insights has already given me three recommendations to optimize this stack. I can see all of the metrics from across each layer of the inference stack. Workload metrics, scheduling, prefix cache,

**[10:52](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=652s)** accelerator, GPU metrics, power, and even networking. So this is a great deep dive into the inference workload. But let's not stop here. To support this presentation, I've created a specific dashboard that answers the questions that we want to answer. Who is using GPU and how are they using it? How efficiently are they using it? I can see straight away that my team A is using GPUs far more efficiently than Team B. This is represented as a namespace in the EKS cluster.

**[11:41](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=701s)** On a per 1000 request basis and a per 1 million tokens generated basis, Team B is about 5x more expensive than Team A. What is going on? When we look at the GPU itself, both teams are using the GPU quite lightly. So team A is 28-29%, team B is 30%. That's a clue. When we look at the queue, we see something even more interesting. Team A has a much bigger batch than Team B. And also there is no queue, no request queue for Team A. Team B has a request queue, which kind of makes sense. The

**[12:32](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=752s)** batch is smaller, there are more requests waiting. For Team A, the batch is bigger than the thing is waiting. The other metrics are backing up that finding. Team B has a number of requests rating in every cycle. KVcache looks normal, nothing to see here. So are the teams right-sized? Well, Team A is right-sized. Top left, nothing to do. Team B are in the bottom right, raise the batch scene. We already saw the batch size is artificial light. That is constraining the key from you. How about throughput?

**[13:21](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=801s)** Throughput looks a lot better with team A. Obviously with that batching issue, they're processing a lot more requests, a lot more tokens than Team B. Groupput looks okay. Now I don't need to analyze this dashboard myself. I can use the Omni Agent right here to ask for a report or to analyze this dashboard for me. I did that earlier and here's what it said. Actions. Team B, urgent configuration phase. Increase the batch size. Team A, monitor my energy. Healthy and stable. And above that, all of the information, the reporting,

**[14:09](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=849s)** you could copy, paste and share with teams so you have all of the data to hand about how that came to these computations. Okay, so I'm not sure how well the audio came through, but what you're looking at is the CloudWatch Omni interface, and the product that's providing the signals for the GPU is called CloudWatch Accelerated Compute Insights. It's a new product, just launched, and what we're doing here is I'm creating a custom dashboard with those new signals, and I'm leveraging the AI, the Omni agent to analyze the dashboard. I don't have to analyze the dashboard anymore, the agent can do that and it can get

**[14:59](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=899s)** right down to actionable signals, actionable configuration changes to optimize the workload. So in summary the first step of identifying and removing waste is to measure the right metrics and the right telemetry signals and CloudWatch Accelerator Compute can help you do that. The way to enable Accelerator Compute on Kubernetes is to deploy the standard CloudWatch EKS add-on. It's the OTEL version of the add-on. And the add-on will automatically collect all of the metrics that I've shared with you in this presentation. And then make those available both in

**[15:50](https://www.youtube.com/watch?v=SQ0t-cThdGQ&t=950s)** CloudWatch and in the Omni interface. So measure, find the bottleneck, Track the ownership, that's your labeling strategy in Kubernetes or wherever you're running your GPU, your accelerators, and then optimize and measure again. There's a link there in the QR code to the documentation for Accelerated Compute Insights. And thank you for your time.
