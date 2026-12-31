---
id: 5zMMBlLl_kg
title: "What the Docs Don't Tell You: A Telecom's Year... YoungJoon Jeong, AWS & Seol Heo, LG Uplus Corp."
slug: what-the-docs-don-t-tell-you-a-telecom-s-year-youngjoon
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T20:13:15Z
video_id: 5zMMBlLl_kg
url: https://www.youtube.com/watch?v=5zMMBlLl_kg
youtube_url: https://www.youtube.com/watch?v=5zMMBlLl_kg
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra", "Science, healthcare & applied ML"]
transcript: true
---

# What the Docs Don't Tell You: A Telecom's Year... YoungJoon Jeong, AWS & Seol Heo, LG Uplus Corp.

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=5zMMBlLl_kg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

What the Docs Don't Tell You: A Telecom's Year Operating Cache-Aware LLM Inference on Kubernetes - YoungJoon Jeong, AWS & Seol Heo, LG Uplus Corp.

The maintainer talks tell you how cache-aware inference routing works. This talk tells you what happens after you adopt it and run a dozen live services on it for a year.

A Korean telecom moved from a single RAG pipeline to production agents on Kubernetes, adopting the Gateway API Inference Extension and llm-d for KV-cache-aware routing. The architecture worked in the demo. Production was a different teacher: cache-hit cliffs under real traffic, a small-versus-large model cascade whose economics only appeared at scale, and the realization that promoting a routing policy needs the same evaluation gate as promoting a model.

We share the failure modes the docs omit, the small/large cascade cost numbers, the measured 40-50% time-to-first-token reduction on cache hits, how we wired evaluation into routing-policy promotion, and the operational signals that actually predicted trouble.

## Transcript

*3,300 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=0s)** Hi, everyone. Thanks for coming. I'm Youngjun Jung, specialist solutions architect at AWS. I helped the enterprise customers to build AI platform on Kubernetes. And next to me is >> Hello everyone. I'm Sul Ho. I'm a tech lead of the MLOps development team at LG Uplus. LG Uplus is Korea major telecom company providing a wide range of services including AI powered services. >> So today we will share what document does not tell you about cache aware LLM inference on Kubernetes. So quick show the show of the hand is who here is servings LLMs on Kubernetes

**[0:50](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=50s)** in production? No? It's a few. Okay. There's a few people over there. So then you know their every layer is not stack has its own document. So but one request goes through the all five layers and no document tells you which one is decides your hit late, cache hit late and overall hit late. So that is what this talk is about. So I will show you how the layer fits together. Mr. Hur will show how LG Uplus cut time to first token and got passed 95% and I will close with some of the playbook. So our measurement the KV hit late went from about 72 to over 95% and the time

**[1:43](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=103s)** to first token from over 5 second to under half of seconds. So what we see here is five layers. The first step is the semantic cache at the gateway. It stores whole so uh hit skips the model call completely. The second step is the endpoint picker, and this this one is not a cache. It decides uh which replica get it get the request, and then decide which KB cache the request meets. Step three and four are the KB caches, uh the prefix caches and KV tier behind it uh that keeps block pushed out of the GPU memories.

**[2:34](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=154s)** Their matches exact tokens and hit means less prepare work. The less stop is PD transfer uh which is not a cache either. So when the prepare and the decode learn on separate part uh it moves to the the KB between them. So that is five layer but only three are them are cached. So one tip, report your uh answer caches hit late on its own that because this request never reach the engine. So why does it matter now? Because of agents. So an agent uh does not just send the cache. This is a one every

**[3:23](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=203s)** turns is uh sends to the whole conversations including every two call and its outcome. So uh each output each prompt is longer than the last and almost all of it was sent before. Uh that means only the new turns did need prepare as long as the last is the still cached and cached on the part where the uh request ended. The uh that repetition repetitions and is the opportunity and how much of it repeat is your ceiling? So, two kind of cache can use that repetitions. And they fail differently.

**[4:11](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=251s)** The answer answer caches matches by meanings, but similar is not the same. So, it can gives you someone else answer. The KB cache reuse only exact tokens. You get the same answer fast or you get a miss. So, we think agent turned rarely repeat in the meaning, but they repeat in the tokens all the time. So, this talk is most about the KB cache. What does does a prefix hit to looks like? We added M caches tokens in the blocks. And each blocks hash included the hash of the block before it. So, block from the chain in the top row, it is the same sessions

**[5:03](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=303s)** on the next turn. So, every shared block is a hit. In the bottom row, there is a one small changer change need near the start like a timestamp in the system prompt kind of things. It's a now every block after it is miss. The even through almost all the text is the same. So, your prompt layout sets your ceiling put the stable part first and only append after that. Keep this in mind because Mr. Hur has a story about it. And next one is loutings. If you lout on the on load alone, the next turn lands on the same replica

**[5:53](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=353s)** only about one time in end. With 16 replicas, that is about 6%. So, the cache is there is the but the request goes somewhere else. And so, on the left here load aware routing and sends turn two to the code part. At the LG Plus that gives a hit rate of of about 72 % on the right here KV index know where each prefix lives. So, turn two goes to the one part and hit rate rise to about 88 % that is placement. So, with

**[6:45](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=405s)** two little affinities with sessions get copies onto several part. With too much the one part gets overloaded. When GPU memory fills up the blocked get evicted and the with the with a CPU tier an evicted block move to the CPU memory. And later turn can load it back. So, that is a slower hit but not a miss. That is a survival. At LG Plus they added 240 GB of DRAM and that took the hit rate from about 88 to almost 95 % and turning turning on self describing

**[7:33](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=453s)** cache event took it a little past 95. Now, let us split preview from the decode. Preview is a compute heavy and decode is latency sensitive. So, you can run them in separate pool here is how LMD does it. The router picks decode decode part first then it asks us how much of this prompt is not cached on that part. If that part is long, a pre-fill part computed. And NIXL move the KV to the decoder part. If it is short, the request just stay on the decode.

**[8:21](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=501s)** For the KV transfer, use RDMA. TCP is only meant for development. So higher hit rate means a shorter unchanged part and fewer requests that needs the pre-fill pool. So one catches this needs the pre-fill prefix based on based decider. The decider in the LLMD guide split every request. We have now seen all three, ceiling and placement and survival. Multiply them and you get this. This is our own framing, not on the upstream metric. Your KV hit rate is ceiling times

**[9:10](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=550s)** placement times survival. That is three factors with three different owners. Now the mass, if each factor were 98% you were only get about 94 to reach 95. Uh, to reach 95 they they have to averaging more than 98. LGU plus measured a ceiling of almost 97 and a hit rate of 95.4. So placement time survival comes out to about 98% Here is the stack behind the numbers Mr. Hur is about to show you.

**[9:58](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=598s)** Request comes in through LLM gateway called by Frost. Behind it Envoy and the LLMD router decide which replica get each request. They track exact which pool hold which prefix using KV events from VLLM. Then there are six 16 VLLM replicas with two GPU each and a CPU tiers with 240 gigabytes of memory. Here is a one line to remember. TTFT is queued queued time plug plus prefill prefill time. Cache cut the prefill and slot cut the queue.

**[10:47](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=647s)** This is where LG Plus with us ended up as not where they started. So Mr. Hur what he will explains what he doing in the productions. >> Thank you Young Jun. Okay, I'd like to share some insights from LG U Plus experience in deploying and serving AI models. Today I focus on TTFT in a live production environment and share what we learned. LG Plus provides model based services through H Simflow, our ML ops and LL ops platform.

**[11:34](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=694s)** It manages the model life cycle from data ingestion and training to serving and monitoring and supports a wide range of AI services. As as this these services grow, response latency becomes increasingly important. While model developers focus on response quality, our priority as platform engineers is getting the first token to users as quickly as possible. That's why we focused on TTFT. We did not start with today's complex architecture. Our initial setup was simple. VLLM with tensor parallelism set to two, 16 replicas using 32 GPUs, and an LLM gateway for incoming requests.

**[12:22](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=742s)** This worked well at first, but as user traffic increased, response times began to lag. Uh we broke we broke TTFT into two components, queue queue waiting time and prefill time. Uh this gave us two objectives, reduce prefill time and minimize queue latency. Uh let's start with prefill. We realized that we using cache pre cached prefixes could avoid redundant computation. So our first objective was to maximize the cache hit rate. However, uh simply enabling caching was not enough. Our initial KV cache hit rate was 71.6% while P95 TTFT reached 12.5 seconds.

**[13:14](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=794s)** We found that our routing strategy was breaking cache locality. We routed requests based on pod load, particularly KV cache utilization. But in multi-turn conversations, a user's first request might go to pod A and the next to pod B. The same prefix was then stored on multiple pods, duplicating data in GPU memory. As HBM filled up, cached entries were evicted, forcing the system to recompute them. Our first lesson was clear, route requests to the pod that already holds the relevant KV cache rather than simply choosing the least loaded pod. But routing alone could not solve

**[14:05](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=845s)** everything. We also found that some prompts were not cacheable by design. Prefix caching requires the beginning of a prompt to remain identical. Even a small change near the beginning can turn subsequent blocks into cache misses. We found two issues. Changing block sizes and placing session specific values such as working directories near the beginning of prompts. So we moved the static content to the beginning and variable content toward the end. Based on actual traffic, we estimated the theoretical maximum cache hit rate was approximately 96.96%. This showed that caching infrastructure

**[14:52](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=892s)** alone cannot compensate from poorly structured prompt. Let's look at how the metrics improved. Initially, load aware routing achieved 71.6% cache hit rate with a TTFT of 5.34 seconds. We then introduced precise prefix aware routing, directing each request to the pod with the best matching KV cache. This increased the hit rate to 87.7% and reduced TTFT to 2.95 seconds, approximately a 45 5 reduction. However, GPU HBM is limited and cached

**[15:42](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=942s)** entries are eventually evicted. To address this, we added a CPU based DRAM tier. With 240 GB of DRAM per pod, we could retain and reuse cache entries evicted from the GPU. This pushed the hit rate to around 95%. Also introduced self describing KV events. Together these improvements raised EPP prediction accuracy from 63% to 82% and reduced pod switching between turns from 24 % to 16 %. Ultimately, the cache hit rate reached 95.4 % and TTFT dropped to 2.09 seconds. This was not the result of one

**[16:30](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=990s)** technique, but of combining prefix aware routing, DRAM based cache retention, and better cache state information. But an interesting problem emerged. Even with a 95 % cache hit rate and much less prefetch work, TTFT remained at 2.09 seconds. The bottleneck had shifted. Queue waiting time for an execution slot had become more important than prefill. In V R L M, max number sequence control how many sequences run concurrently. If it's too low, requests wait longer in the queue. If it's too high, concurrent

**[17:19](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1039s)** sequences consume more KV cache memory, causing eviction and potentially preemption and higher inter talk latency. We needed to we needed to balance queue latency and cache capacity. By monitoring TTFT, KV cache usage, preemption, and inter talk latency, we found that setting max number sequences to 24 worked best in our environment without triggering preemption. As a result, TTFT dropped from 2.09 seconds to 0.39 seconds. Lesson the lesson is that reducing prefill time alone is not enough. Once prefill is optimized, the queue can become the next bottleneck.

**[18:06](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1086s)** TTFT optimization means continuously identifying and addressing these shifting bottlenecks. Okay, now let's move on to prefill decode Before the benchmark results, I'd like to share three implementation lessons. First, concurrency sizing. The prefilled pool is the primary gatekeeper regardless of how idle the decode pool is. If the prefilled pool chokes, the entire system chokes. So client concurrency must be calibrated to prefilled prefilled [snorts] capacity, not the total number of GPUs. Second, ultra low latency networking. Using InfiniBand RDMA backed by NIXL, we

**[18:55](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1135s)** achieved approximately 90 milliseconds of KV cache transfer latency. Standard Ethernet could negate the benefits of prefilled decode disaggregation. A Kubernetes network operator and RDMA CNI are essential for direct access to RDMA devices. Finally, VRAM parameter optimization. Using the model's default maximum for max number length can waste valuable VRAM. Resizing it to actual workload requirements helps maximize KV cache capacity and improve hit rates. With these prerequisites, let's look at the benchmark results. We compared aggregated and disaggregated

**[19:44](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1184s)** architectures on the same infrastructure. We evaluated a P4D 12 topology, four prefilled pods and 12 decode pods out of 16 in total. First, to fast KV transfers For fast KV transfers, we used InfiniBand backend NIXL RDMA. The most dramatic improvement was in ITL. With the decode pool isolated, ITL dropped from 69.8 to 19.5 milliseconds, a 72% reduction. For users, token streaming became more than 3.6 times faster. TTFT also improved by approximately 16.6%

**[20:31](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1231s)** reaching 1.49 seconds. The tradeoff was generation throughput which decreased by about 30% from 3,263 to 2,285 generation tokens per second. Although prefill capacity was reduced to one quarter, total throughput dropped only 30% rather than 75%. Uh this showed the benefit of separating prefill and decode to avoiding resource interference. The key takeaway is latency versus throughput. There is no one-size-fits-all architecture. Prefill decode disaggregation such ultra-low latency streaming while an aggregated topology may be better for

**[21:21](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1281s)** long context agent workloads. The right architecture depends on the workload. Uh finally, I want to clarify that I'm not advocating any single caching technique. The challenge is knowing which techniques to apply, how much impact each one has, and where the next bottleneck will emerge. We addressed this by measuring and defining our approach step by step. Through these optimization, we increased the hit rate from 71.6% to 95.4% and by tuning execution slots, we reduced TTFT to 0.39 seconds in our benchmark environment. I hope these lessons and configuration

**[22:09](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1329s)** will help those running LLM introduction. Now Youngjun will build on this experience and walk you through the 95% playbook and the next steps. Thank you. >> So uh what we take home from all of this? Is here is our playbooks. There is a one column for each each factors and each column say which layers on it. Every items on it come from something as a Mr. Hurd just showed you. The ceiling is about the prompt. So is leaves in applications and the agent harness. Keep anything that changes possessions like a working directory or the timestamp something like that. So

**[22:59](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1379s)** out of the prefix. After the any block size changes measure your baseline again. And measure your ceilings. Ours is almost 97 percent. So next one is placement is about the routing. So is leaves in inference extensions and the RAG MD router. Use previous precious prefix routing based on the KB event. Calibrate the previous throughput on your own models. We measured 19,000 19 19,000 tokens per second. And the [clears throat] departure in the

**[23:46](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1426s)** guide comes from a different model. And turns on self describing KB event. It's a survival is about capacity. So it leaves in VLLM and CPU operating. So do you let load balancing copy one sessions onto several part? Is a we are recommended carefully monitors that things. Do not let load balancer copying one sessions onto several part. So routings causes sometimes make some of the problems but what is cost is your cache spaces. And and DRAM tears so on evictions is not a miss and the size max numbers

**[24:35](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1475s)** sequence may by watching And one rule covers all three prove it and compare every routing changes on hit rate and TTFT P95 before its chips. So [clears throat] where do we go from here? Two things are done. Two are in progresses and one is still trying to do. So number one is a semantic cache at the gateway and LG Plus has finished this one. And number two is cascading as between a small and large model and that is in progresses.

**[25:24](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1524s)** When a request move up to the large model it has to pre-fills against over there. So keep that cache warm too. Number three is PD at scale that is done and Mr. Hur just showed you the result. And number four is rolling out a new routing policy like any other risk risky changes behind the gate. You can and compare hit rate and TTFT P95 and roll back if it get worst. That is in progresses. And the number five is sharing back upstream like a recursive recursive improvement self improvement kind of things. So

**[26:14](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1574s)** calibration data and block size killings and alert rules that is LG Plus next step because we want to give back what we learned. And we want to to that part by automatically. So, let me review two with two things. First, your hit rate is selling time, placement time survival. That is three factors with three owners. So, make sure someone someone owns each one. And second one is once prepare is cached, turn your execution slot for the queue and watch permissions while you do do it. And

**[27:02](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1622s)** lastly, if you have a minute, please scan the code and rate these sessions. It really help us. And middle of a big QR code is a session surveys and right side is a little bit small one is ours engineering playbook. Ours benchmark and some of the referencing architecture, all the technical informations are uploaded through that endpoint. So, we uploaded all the data with over GitHub. So, thank you so much and we would love to take your questions if if we have time. So, do you have guys any questions related

**[27:49](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1669s)** on our sessions? No? That's all? The one questions over there? Do you yeah, do you use microphone? >> Thank [clears throat] you for the talk. I have a question. I think the slide says you stop at two 240 GB for the RAM KV cache. >> Yeah. >> As the agentic traffic grow, do you plan to implement like local NVMe SSD or RDMA over next storage tier or any plan for that? >> Actually, that part is not quite actual the KV cache. It's a kind of the CPU tier the cache. It's a VRAM describe KV events for it. So, it's a not the actual every KB cache data's allocated that part. It's a kind

**[28:40](https://www.youtube.com/watch?v=5zMMBlLl_kg&t=1720s)** of the backup cache. >> So you think your KB cache definition is up to the DRAM? >> Yeah, yeah, more mostly is a KB cache listed on the GPU memories, but sometimes it's a some of the the caches are evicted from the GPU, then go to the DRAM DRAM. >> Okay. >> Yeah. >> Cool, thanks. >> Okay, all right. Thank you for listening all the session. If you have any additional questions, I will stay back to the room, so feel free to reach out to me. Thank you. >> [applause]
