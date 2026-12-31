---
id: 6zJgoJNkZ4s
title: "Train for the SLA: Post-Training Models That Meet Production Latency and Cost Targets"
slug: train-for-the-sla-post-training-models-that-meet-production
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 21
published_at: 2026-12-08T00:20:22Z
video_id: 6zJgoJNkZ4s
url: https://www.youtube.com/watch?v=6zJgoJNkZ4s
youtube_url: https://www.youtube.com/watch?v=6zJgoJNkZ4s
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Train for the SLA: Post-Training Models That Meet Production Latency and Cost Targets

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `21 min`

[Watch the recording](https://www.youtube.com/watch?v=6zJgoJNkZ4s) · [Conference site](https://www.lmsys.org/)

## Description

A model can pass a benchmark and still miss a customer’s latency or cost target. Tianyou Li walks through NeuroSpark’s post-training process, from curating reasoning data to checking the service-level agreement. Thomas Ning takes over for a look at GPU kernels, cache offload and request handoff across serving nodes.

Chapters
00:00 Training for a production service-level agreement
01:32 When a benchmark win misses the latency target
02:52 Curating reasoning data
04:38 What a reward judge needs to decide
06:58 Testing model quality against the SLA
09:08 Thomas Ning on serving infrastructure
13:54 What a kernel adapter must guarantee
17:00 Cache offload and shared storage
18:32 Reusing cached state across nodes

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,912 words · source: supa (en, exact timings)*

**[0:09](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=9s)** Hi everyone. So I'm Tanyo, member of technical staff at NeuroSpark. Um thanks for being here. A little bit about us. NeuroSpark runs inference across uh NVIDIA, AMD, and TPU chips. And everything we serve is highly SL aware. We start from the latency, throughput, and cost our customers need and work backwards from there to build the best AI infrastructure. Here's why we do this. Think about the future of AI applications. A surgical tool, a scientific research agent, a real-time conversational assistant. Each of them needs something different, very specific from their AI infrastructure. A surgery tool can't wait more than 2 seconds for an answer.

**[0:57](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=57s)** And it can it has to provide uh a answer with reasoning. A research agent can analyze and think for an hour, but it has to be accurate and cheap enough to run thousands of times. A conversational agent has to respond real-time before the pause feels awkward. Our mission is to build the infra layer so that all of these future applications are possible. Today I want to talk about the training product Orbit we're building and explain how our approach to post-training is also centered around the same idea. When we post-train a model, people usually focus on the benchmark scores. Production judges it pretty differently. Does it deliver the quality within the latency and cost budget on the hardware that it will actually

**[1:44](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=104s)** run out? If we look at two checkpoints, A has better eval scores, but RL made it wordy. Every answer is long and it misses the P99 target. B scores a little lower, but the word the answer more succinct, and it meets the SLA. B will like more likely be the product you ship. Latency is time to the first token plus output tokens times time per token. An agent runs multiple loops in the thinking step as well. Therefore, how the model phrases its answer will greatly affect the product experience of the end user. I know that this community is very familiar with using SG Lang for inference, which helps utilize the compute to produce more tokens faster and make them

**[2:31](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=151s)** cheaper. But in my view, training is just as important. It decides how many tokens are produced for each request. That determines how many tokens you need to finish a task. Before I share more about our product, I want to talk about four learnings from helping a customer train their model. The first one is about data. During this project, their data looked exhaustive and complete. But after SFT, we noticed that the Evals score was not going up. Upon inspection, we noticed that the model got stuck in the thinking loop. The data was very long and verbose, and the model couldn't tell which parts needed deep reasoning. Thus, it kept going. Once we identified the issue, tagging the reasoning and shortening the data

**[3:19](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=199s)** fixed that. In a more recent run, we went further. From hundreds of candidate examples, we kept only a handful of complete, correct demonstrations. And we mixed in examples of things that the model already did well, like closing its thinking, following instructions and schemas. So training didn't erase the model's existing capabilities. Thinking that never closes means unbounded tokens. And in our Evals, a truncated answer scores zero. That's why I think length is both a quality problem and a latency problem at the same time, and that's something we can fix during the training the data cleaning step. Lesson two is about the learning rate, and we noticed that it has to be just right. Too high, the larger update damage what

**[4:07](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=247s)** the model already learned in pre-training. Too low is less obvious. With long reasoning samples, tens of thousands of tokens each, and only a few steps, the update can be smaller than BF16 can represent. They run away. The loss looks fine. The model hasn't changed at all. You're wasting a lot of compute for the model to just just get stuck. So now we watch the size of the weight updates each step, not just the loss. Lesson three is related to avoiding signals that are too vague to follow. This is and for us is about the judge during RL. The model learns from a grade. And for open-ended answers, grade comes from another LLM judge. We noticed that ours was unsure about

**[4:56](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=296s)** its judgment. It would say things like the reason looks right, makes sense, but there's a possibility that you might want to consider. This answer looks wrong, but there might be another situation it might work. This way, the right answers weren't confirmed enough and the wrong answers weren't penalized enough. Whenever any answer gets about the same grade, the model has nothing to learn from. We pick the different LLM as the judge and give it prompt to be more confident about its judgment. Now we check the judge before we trust the run. Does it clearly separate good answers from the bad ones? And our base model started expanding its horizon. Building this lesson into orbit, we want to ask for more. Is it correct? Is it inside the token budget? And we want it to be scored on the real

**[5:43](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=343s)** serving stack with token limit and latency counted. The last lesson is something this room will appreciate the most. RL is mostly inference. In long reasoning RL, generating and grading rollouts takes about 70% of the runtime. That creates a familiar problem. When training and roll When when training and rolling out take turns on the same GPU cluster. A few long trajectories keep the whole cluster waiting. The improvement we made here was a partial rollout. Unfinished trajectories carry over to the next round. And we corrected it for the policy version each segment was generated with. So the gradient stays on the right

**[6:30](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=390s)** track. On the stack we served on SG Lane. And our RL runs on Slime. Training runs on Megatron on both CUDA and Rockum. With weights converted to BF 16 and FPA for serving. So every gain this community makes in inference speed shows up directly in how fast we can train. Inference makes each token cheap. And training decides how many tokens you need. We built that, all the lessons I shared today and all the lessons we will learn into orbit. It runs as a loop. Start by choosing a base model that can meet the SOA at all. Its size, active parameters and attention design set the speeding

**[7:16](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=436s)** ceiling. Then design the runs. And orbit guides you through each module. Data SFT RL. You can see inside each step in the UI we're back asking our agents. And it shows you where your evals and your data disagree. So you can fix them and freeze it into the next data set. Deploy the promising checkpoints on the onto the production serving stack. And measure accuracy and the SOA together. The best score isn't always the one that fits. So the next round can branch from any checkpoint with a different algorithm or data set. Repeat until one meets the goal and ship it. That's the package experience from base model to a checkpoint deployed and meeting its SOA at a predictable price. Even though training is still an art.

**[8:08](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=488s)** For For Lane community, three would love to work on together. First, an EaaS harness that reports accuracy, P99, and tokens per task from one SGLang run. Second, keeping the draft model in step with the policy during RL. Slurm already trains MTP layer alone, and external draft models are the open parts. Third precision. FP8 rollouts with BF16 training works today, and training in serving precision is still experimental. If you want to try Orbit, join the waitlist or email us. We build the infrastructure, you build the future. Thank you. And next, Thomas will talk about our inferencing stack. >> Yep, thank you, Tianyu. Yeah.

**[9:11](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=551s)** Great job, great job. Yeah, I know yeah, it's really late, so we'll try to make it packed and concise. So yeah, Tianyu already told that in training there's 70% coming from the inference rate tokens. So today I want to talk that the inference scenario in the real-time productions we are see that in our real real production scenario we have the EaaS voice agent, we have the training rollout, we have the evaluations, we have the call centers, we have the video generation; they have different TTFT, they have different SLA, they have different concurrency, they have different batch sizes. So how to build it more like a adapter adaptable system that more robust and customized for the customer is the key. So today we want to introduce kind of our system

**[10:02](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=602s)** across the inference framework of SGLang from the kernel to the kernel orchestration to the KV cache management and then to the node orchestration. And it's a so honor of my for me to invite Hai from AMD, who is the fellow engineer leads the development of AMD and as you know the rock together today. So let's first start with the kernel. Yeah, bottom up. Yeah. Well you see I mean everything needs

**[11:03](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=663s)** some stability. Yeah, now we're going to be 99.9% SLA. But yeah, we can recover that. And there there's some latency. Yep. Right here. Yeah, maybe we can start from the small

**[12:03](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=723s)** screen. Yeah. >> So let us start it. So basically the kernel is power the performance. So our MD, as you all know, we have a lot of options for kernel. We have started from CK a long time ago. Now, recently we also have So, how to really to to choose the most optimal solution for giving workload and shapes of your workload is really important. So, we'll cover that later in the kernel adapter few page I think this is cool. >> So, so yeah, kernel optimizations cannot like gradient descent. So, for gradient descent, you need a

**[12:50](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=770s)** direction whether you are doing with a throughput or TFK. Uh so, we want to introduce a little our Gecko Spark where we first need to observe, localize hypothesis, act, compile, qualify, measure, and then update. Uh so, we first develop that on TPU and then integrate that with the MD and even get better result for the kernel optimizations. So, for kernel optimization, first you need to input that into a graph compilations to know that to integrate that with the profiler to know whether it is in the memory bound or it's in the computation bound or it's the overlap between the communication reduction and the computation. So, that's our approach and

**[13:39](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=819s)** then we actually do it on where we'll first do is the performance wise tuning where to see what's the best performance. And also, we need to do about algorithm wise tuning which which algorithm will be more adapted to this use case scenario. Yep, and then we also put a kernel adapter as the contract is metadata where we need to have the value domains which engine metadata and also the memory life lifetime in the graph in the graph profiling to see what's the temporary memory that we need to use. And then lastly is definitely the qualifications. We need a reference checkpoint to to guard real the agent. Yeah, and can make an example. >> Yeah, this is this one example we actually experienced

**[14:26](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=866s)** see a lot of improvement. Basically, cross has and for several drop the token can share the same data. So we do pack together and implement that we'll see very good performance. I think that we're looking forward to TR. >> Yeah. >> Yeah, okay. >> You can see the PR is 2.6 times. And yeah, and then speak of the mono kernel which is one of the huge contribution by high in the industry recently. So we if mono kernel is basically we fuse the kernel together. So you got two directions. One is once you fuse that you make the computation faster. Second is that compile faster which means you have the shorter time of the execution and the calling of the kernel.

**[15:13](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=913s)** So these are the two directions we are working on. And we are first need to like set what's the area we need to fuse them together to optimize that part to see where is the memory usage, where the state, and also what's the fallback state. Because when we are doing the index cache some sometimes it didn't hit, then it needs to go go to the fallback area. So making directions is really important for that part where we need a stable projection and normalizations and then attention to do the attention with the dynamic metadata and then finally validate with the sample checks, scratch line, lifetime and the forced numerical validation. Yeah, and then we go to the kernel switch how we integrate all of the kernels in that Yeah.

**[16:01](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=961s)** >> So this this is a very cool idea. So basically like for the same workload in you you might have multiple choices. So I think Neuro Spark have done great work basically in this case that with with like dynamic kernel registry and adapter there. It made us or anyone is is almost effort free to to drop in your own kernel or implementation or even custom one, right? Or third party one. So in this diagram it shows that based on the dynamic equation of the workload either either the shape or the precision or or the graph information it will automatically choose

**[16:52](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=1012s)** for what path we're going to invoke for this batch so to give you our our best best experience. >> Good. Thank you, Hai. And then we go to the hash Yeah. So we talked about this a lot. Basically hash cache and recently how we as as open source collaboration effort how to basically make their tool go as temporary buffer instead of full full cache there. One benefit it is to really the pipeline data from Because before there's no no pipeline between Network means host host DRAM, right? It's not in GPU. So yeah, this is with Neuro Spark solution we we actually we implement all the stuff like with with

**[17:42](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=1062s)** upstream. >> Yeah. So and then we have the full state cache where different models have different caches like structures. It's not running calling from where some of them you need the index cache state where you need to retrieve the index state. Some part you need like different quantizations or different convolution state. So different models have the different cache system and some of them you got a separate KV cache pooling. Sometimes you got an integrated one. So having a state bundle where that state bundle adapter can adapt to different models that is super important to have the day zero support and optimize it integrally where it's a matrix matrix where you operate like improve that in one model you can also apply that strategy to the others.

**[18:30](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=1110s)** So yeah. >> Yeah, this is a this is a typical case for PD distribution. So as you know has has this implemented in a long time probably more than a year or roughly a year right so we we're working with we actually we could achieve the same actually has even more improvement for for the router part. >> Yep, so we can also adapt to the next of transfer reliability right inside the node and across the node right we all do the pre decode disaggregations I mean in meta yeah in the polymorphic way and then we have the lower restriction yeah.

**[19:17](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=1157s)** >> Yeah, this is great stuff right so basically I don't know maybe I'm old generation I start from network from internet booming so the time we design the router load the balancer even session over load in Cisco or any time it's actually common sense. I think AI, right is, for It's really session aware and content aware. You want to that's using the bandwidth, do less retransmission, do most of share. I think that is what really the K-V cache we use and the routing keep me so I think that we we're doing a lot of. It's really, really cool, yeah. >> Yeah, we already put it in the, in the where we also have the, the shared cache, which we see the result they have like

**[20:05](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=1205s)** two times, which also increase the proper use to the 95 to 96%. So if you really have disaggregated the K-V cache pool, then in the proper use you only have 51 to 55%, and which the better the cache cache flow rate can really like decrease your It's really complete a 1.7 to 1.8 uh and that also want to shout out to the Mooncake where that's uh yeah collaborate with Mooncake on this Yeah on that and we also yeah I will draw your own map on what we do together on this four layers Yeah >> Yeah I think

**[20:57](https://www.youtube.com/watch?v=6zJgoJNkZ4s&t=1257s)** it's fine I speak louder so uh we just introduced I think we had a before quite a while more than a couple of months so I looking forward to work together with you bring your to do all the support for as well Thanks >> Yeah Thank you Thank you guys Have a great [applause]
