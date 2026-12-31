---
id: w5RQW8vvONk
title: "Scaling LLM Inference in Production: Lessons Learned with AIBrix Gateway | Varun Gupta"
slug: scaling-llm-inference-in-production-lessons-learned-with
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Varun Gupta"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-08T00:20:40Z
video_id: w5RQW8vvONk
url: https://www.youtube.com/watch?v=w5RQW8vvONk
youtube_url: https://www.youtube.com/watch?v=w5RQW8vvONk
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Scaling LLM Inference in Production: Lessons Learned with AIBrix Gateway | Varun Gupta

**Varun Gupta**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=w5RQW8vvONk) · [Conference site](https://www.lmsys.org/)

## Description

Varun Gupta shares eight lessons from operating the AIBrix inference gateway. He shows how request-level signals reveal failures that pod health checks miss, why newly added GPUs can attract too much traffic, and how operators can trace a routing decision across availability zones.

Chapters
00:00 Operating the AIBrix inference gateway
01:44 Measuring overhead in the routing path
02:32 Detecting failures beyond pod health
04:04 Treating the gateway as a distributed system
06:42 Protecting each model replica
07:54 Routing traffic as capacity scales up
09:36 Accounting for different GPUs and requests
10:48 Locality across availability zones
11:50 Explaining a routing decision

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,285 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=w5RQW8vvONk&t=7s)** So I am Varun Gupta and today I will be presenting scaling LLM inference in production. The lessons learned with AI Bricks gateway. So AI Bricks is open source project we open sourced it two years back and we are running in production for more than one year at ByteDance and this presentation will be the lessons learned while scaling. So the agenda is first we'll go over the high level overview of what the AI Bricks gateway is, then the eight production lessons, open challenges that we have right now where open source community members can help and lastly how does it integrates with the broader ecosystem. So for the AI Bricks gateway on the left side we have different inference requests that we serve in production. In

**[0:56](https://www.youtube.com/watch?v=w5RQW8vvONk&t=56s)** the center we have the AI Bricks gateway, the intelligent request routing. On the right we have model replicas which serve like using So for the intelligent request routing there are like different features that we provide. So like load balancing strategies such as power of two, least request, least KV cache, then KV cache aware routing so that we can match the prefix of the input request to the KV cache on the inference server thereby reducing the prefill cost. Then session aware routing is for the sticky session for running the agentic serving and to call out the last one I would say is the distributed serving for serving prefill decode disaggregation or multi-node inference for pipeline parallelism, tensor parallelism as such. Okay, so the first lesson is every

**[1:47](https://www.youtube.com/watch?v=w5RQW8vvONk&t=107s)** millisecond in the routing path matters. So the routing overhead which is incurred it directly accounts in the end-to-end it will show up in the end-to-end latency for the inference request. So with AI Bricks gateway we have done a lot of optimization and right now it sits at P99 of 2 millisecond of the AI bricks gateways overhead. And this use case is a user-facing use case that in the app we need to generate embedding for the images. And the end-to-end latency before was 120 millisecond and after adapting to AI bricks the latency dropped by 10% 110 milliseconds. So with the intelligent request routing it paid for itself for the overhead. Okay, so the next lesson is pod health

**[2:36](https://www.youtube.com/watch?v=w5RQW8vvONk&t=156s)** checks aren't enough. So when we have like a Kubernetes where the pod is ready, it does not necessarily mean that it is also ready to serve the inference request. There can be numerous reasons where the where the inference request should not be forwarded to that particular pod. So some of the reasons are we are seeing the high request failures and these request failures can be for any number of reasons. Load outlier, so a simple example is on average pods are running 100 in-flight requests, but one pod has like 500 so it's a clear outlier. And there can be like pod health issues or network issues. So for all these reasons we don't want to send inference request to these pods and we would put them in the excluded pod list. And only

**[3:26](https://www.youtube.com/watch?v=w5RQW8vvONk&t=206s)** the healthy pods will be selected to serve the inference. Now there is a background worker which will keep on checking these excluded pods. So for the ones with request failures when the new request comes it will send few requests to these to the pods which are having request failures. And if all the consecutive requests succeed for Y seconds it will be included in the healthy list. And for the load outlier detection and pod health these are binary event. Once the load goes down or the health checks pass it will be again included. So this is necessary to provide like high SLAs. So the third lesson is your gateway is a distributed system. So in production we serve like at the scale of thousands of replicas where the model is serving and

**[4:15](https://www.youtube.com/watch?v=w5RQW8vvONk&t=255s)** tens of thousands of QPS. So for that a single gateway instance is not enough. We need to provide all active where we have multiple gateway instances taking the inference request. Now when we have multiple gateway instances, each gateway instance will only see a subset of the view for the request it is serving. So to make a smart decision it needs to know about what the other gateway instances are doing and that's where the shared Redis state comes in. Now we have multiple gateway instances, a shared state so it becomes a distributed system's problem and working with distributed systems everybody understands like it's very challenging. So here are the challenges that we face. So first is we would have like loss or duplicate events. There can be gateway crashes or the

**[5:04](https://www.youtube.com/watch?v=w5RQW8vvONk&t=304s)** model replica servers crash so which will leak the incorrect state in the shared state. We need to provide the atomicity so like the read and then increment. And one thing important is that since every inference request will have a read or write with the shared state so it will add a latency. So we also need to make sure to apply optimization so to keep the latency in check. So now the optimizations are one round trip per decision. So for every inference request we only do one read request irrespective of how many like thousands of replicas are there for model serving and it would read everything and for that we use batching so that it does not overloads the Redis server.

**[5:51](https://www.youtube.com/watch?v=w5RQW8vvONk&t=351s)** Then next is for every inference request there will be one read to get the state for all the model servers and one write to a write like what is the decision final made for that inference request. So to keep the overall latency in check, we only do sync reads. So, before a decision is made for inference request to map to a pod, it will read all the state and it will only do one async write. So, this was one of the trade-offs to keep the hot routing path scalable. And to solve the atomicity issues, we use atomic Lua scripts. So, to summarize, we need for serving high concurrency, we need multiple gateways to coordinate between them. We need shared state. It becomes distributed system and

**[6:39](https://www.youtube.com/watch?v=w5RQW8vvONk&t=399s)** challenges and solutions. Okay. So, fourth one is we need to protect the model because there can be bursty scenarios or it just a peak load and we don't have the enough capacity. So, for that we have two knobs. First is per replica RPS, which controls how many requests can enter the system per second. And second is per replica in flight, which controls how many concurrent requests can run at a time. So, with these two knobs, we are able to mitigate a lot of overload issues. Now, the question is why have per replica configuration and not a generic model wide? So, we by default enable auto scaler where the capacity scales up and down

**[7:27](https://www.youtube.com/watch?v=w5RQW8vvONk&t=447s)** for the resource efficiency. That's why we need per replica capacity. And second is implementing them is not difficult with one gateway instances. But when we have multiple gateway instances, adding this strict constraints on the hot path is very challenging in the distributed state system. So, it was like it became a problem once we moved to the multiple gateway like all active architecture. So, second is scaling up requires traffic aware routing. This is also this problem is also like a symptom of having multiple gateway replicas. So, when a new pod joins, all the gateway instances will see that, okay, it has zero in-flight request. This is the

**[8:14](https://www.youtube.com/watch?v=w5RQW8vvONk&t=494s)** ideal candidate. Let's push all the inference request to the new one. And that's where we see there is a hotspot because we do async writes and all the gateways will eventually learn about what is the load on the new one. So now we have a hotspot problem and we want to fix it when the new pod joins. So for that, we have implemented two fixes. First is least request top K. So every gateway instance gateway instance will identify the top K least loaded pods and it would randomly select between them. So in production, we have like three to five gateway instances and they will not all select the same least loaded pod. It will be distributed. So that was one thing it helped us. And second is gradually

**[9:03](https://www.youtube.com/watch?v=w5RQW8vvONk&t=543s)** ramping up the traffic. So, for example, if we have 100 request running on average, when the new pod joins, we will add a synthetic load of 80 requests are already running so that when everybody will not rush in and try to send 100 requests, it it will see that there is already a load and gradually we will just reduce the synthetic load to 80, 60, 40 and so on. So that way we have a good blend and we don't see a hotspot issue when the new capacity is added. Okay. So not all GPUs are the same, same as requests. So we run into this problem. So we have one scenario where model is serving on H100. During peak load, H100 is not available and we need

**[9:51](https://www.youtube.com/watch?v=w5RQW8vvONk&t=591s)** to use A100 as a fallback capacity. And we were seeing that SLOs were missing on A100, which is anticipated. And here we can see like there are two GPU types. They have different GPU utilization because the same load is going. So fix it, we developed a capacity aware routing algorithm. So what it does is below is the formula. So it will try to normalize the token throughput by the running request as well as try to penalize for the KV cache pressure. So using both of them we find it fixed to a lot extent that we now see GPU utilization is same and for example GPU A which is lower will take less request. GPU B

**[10:41](https://www.youtube.com/watch?v=w5RQW8vvONk&t=641s)** which is faster will take more request and thereby we were not missing the SLOs. Seventh is a multi AZ inference. So for critical workload we will deploy the entire stack gateway, Kubernetes inference worker and all the AZs. We have a globally shared redis state. So here when the request originate first it will use the AZ affinity so that the request coming to a gateway instance and AZ A will go to the inference worker in AZ A. But when all the workers are overloaded in the AZ it will fall back to the other ones. Now there are two benefits of this architecture. First is it out of the box provides the

**[11:29](https://www.youtube.com/watch?v=w5RQW8vvONk&t=689s)** fault tolerance. So if one AZ goes down nothing needs to be done. Traffic will be handled by the other two AZs. And the second one is when we run out of the capacity in one AZ we can always look into multiple AZs to serve the during the peak traffic we can get the desired GPU type. Last is if you cannot explain the routing decision you cannot debug. So for that we have two things. First is matrix on the dashboard which provides us the high level information and second is we use open tracing. That way we can debug our individual request where is the bottleneck as well as it will have all the signals uh like in a single span like what was the uh matrix for a particular pod, why the

**[12:18](https://www.youtube.com/watch?v=w5RQW8vvONk&t=738s)** decision was made. Uh we have two open challenges where community members can help us. So first is uh when we have like 5,000 plus uh model work like model pods, ranking them all and uh pulling the state from Redis, it would take us a lot of time. So we are trying to uh like figure out the top K inference workers uh that we only want to work on for for doing the scoring. So that way we can keep the routing overhead uh minimal. And the second is deadline aware admission. So what we noticed is when the request is sitting in the queue for a long period of time, even after that it gets admitted and it's running on GPU, but client would cancel it

**[13:06](https://www.youtube.com/watch?v=w5RQW8vvONk&t=786s)** because it took a lot of time. Now we wasted the GPU cycles plus uh the for the client uh it did not got the response. So we want to build the intelligent deadline aware admission where we can just reject the request in the queue when we identify it won't have the enough time on the GPU. Uh so now how AI Bricks integrates with the Lang ecosystem. So we pretty much support all the endpoints uh and these are the ones for Omni and Diffusion. So we support like audio like all the understanding of multimodal, generating them, async video generation and these lot of use cases are in production. Uh lastly uh AI Bricks gateway beyond H Lang router. So AI Bricks gateway includes everything

**[13:55](https://www.youtube.com/watch?v=w5RQW8vvONk&t=835s)** uh all the core capabilities of the H Lang router. Um lot of them we already discussed in the lesson. Some of the ones I can highlight is we have dynamic Laura routing. So the AI Bricks controller can load unload the Laura adapter uh and then uh it will just dynamically discover. And another is multimodal GPU sharing. So we recently in the last release we open source that on the same GPU we can run multiple model and dynamically like load unload plus do the serving. Yeah, that's it. Thank you everyone. So production stack is full stack problem. So improves the performance for replica and AI breaks optimizes at the fleet level. Okay, thank you.

**[14:44](https://www.youtube.com/watch?v=w5RQW8vvONk&t=884s)** [applause]
