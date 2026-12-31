---
id: JUEKZ9k9olo
title: "Performance Is the Product: Our Journey to SoTA for Nemotron Retriever"
slug: performance-is-the-product-our-journey-to-sota-for-nemotron
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 30
published_at: 2026-12-28T18:15:49Z
video_id: JUEKZ9k9olo
url: https://www.youtube.com/watch?v=JUEKZ9k9olo
youtube_url: https://www.youtube.com/watch?v=JUEKZ9k9olo
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["AI in the SDLC & engineering orgs", "Data engineering & MLOps", "Enterprise adoption & strategy", "Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# Performance Is the Product: Our Journey to SoTA for Nemotron Retriever

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `30 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=JUEKZ9k9olo) · [Conference site](https://mlopsworld.com/)

## Description

Kalpesh Sutaria, Director, NVIDIA
Aditya Kulkarni, DataStream Lead, Everpure

About the Speaker:
Kalpesh Sutaria is Director of Engineering at NVIDIA, where he leads engineering for the NeMo/Nemotron Retriever inference stack and the MLOps platform behind it — the serving layer that productionizes NVIDIA's retrieval models for enterprise deployment.

Across 20 years at NVIDIA and AWS he has built AI/ML platforms, launched Amazon Lex from an internal 0-to-1 bet to GA, and run enterprise and payments systems at scale.

Kalpesh holds six granted U.S. patents and cares most about the seam between research and production, where performance, reliability, and cost decide whether great models ever reach users.

Adi Kulkarni is the founding architect of DataStream at Everpure (formerly Pure Storage), the company's enterprise AI platform. He has led its architecture and technical direction since inception, taking it from a blank page to production customer deployments, running GPU-accelerated ingestion and retrieval in customers' own data centers.

Adi has spent 14 years building data infrastructure at NetApp, Portworx, and Everpure. As datapath architect for Portworx, he owned the performance-critical I/O path of the Kubernetes data platform. He brings that systems discipline to AI: performance first, and accuracy measured against real customer data.

He holds three patents and focuses on closing the gap between an AI demo and a system enterprises can trust in production.

Abstract:
A leaderboard win is not a product. Nemotron Retriever's models rank #1 on RTEB — but topping a benchmark and running efficiently inside a customer's production are two very different problems. This talk is the engineering story of closing that gap.

I'll walk through our journey rebuilding the Retriever inference stack in Rust with a single obsession: treating state-of-the-art performance as a first-class product requirement, not a post-hoc optimization. We'll get concrete about the decisions that mattered — what we measured, where we spent effort, the throughput, memory, and footprint wins we chased, and how dramatic efficiency gains unlocked deployment scenarios (including edge and on-device) that simply weren't possible before. I'll also share what didn't work, the tension between shipping fast and building durable, and how we leaned on AI-assisted development to move faster than the roadmap assumed.

You'll leave with a mental model for treating inference performance as a product and go-to-market lever — and a practical playbook for taking research-grade models to production without leaving speed, cost, or reach on the table.

Key takeaways:

1. Why ""performance is the product"": efficiency is an adoption and go-to-market lever, not a cost center.
2. Concrete decisions from a Rust-based inference rebuild — what to measure, where to optimize, and how to know it worked.
3. How latency and footprint reductions open entirely new deployment surfaces (edge, on-device) for the same models.
4. Navigating the research-to-production seam: turning SoTA benchmark results into reliable, cheap, fast serving customers can bet on.

Who should attend / level? AI engineers, ML platform/infrastructure engineers, and engineering leaders who build, deploy, or operate inference and serving systems. Intermediate.

## Transcript

*3,322 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=8s)** what I would like to leave you with today. Great retrieval is an engineering problem and performance is the product. The NeMo Retriever models already um are placed on well-known leaderboards and what I would like to show you is how to get to SOTA performance in production. At GTC Berlin in October, we announced three models. The Parakeet, which turns enterprise documents into agentic knowledge, Embed, which understands the semantic meaning of enterprise content, and Rerank, which makes sure that the best information rises to the top. These models have won on popular

**[0:57](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=57s)** leaderboards including MTEB and MTEB, um ArchBench and Vidore. The natural next question is, where do they fit in an end-to-end system? That's where the NVIDIA team has put together a reference architecture to get developers started. Our mission is simple. State-of-the-art models plus reference designs so customers can build multimodal agentic retrieval without starting from scratch. You can read the diagram left to right in two halves. The lower half focuses on ingestion of enterprise documents and the upper half focuses on the retrieval

**[1:45](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=105s)** path. Today, the portfolio of NIMs, NIMs, for those who are unfamiliar, um are NeMo inference microservices and they provide a containerized microservice um environment that's readily deployable in your enterprise setting or should you choose to tinker on your laptop. So today our portfolio is um eight nymphs and counting um across embedding, re-ranking, object detection, OCR and parse. Now let's take a closer look at the agentic retrieval findings that the team had. We measured a real agent um on Vidore V3 and other benchmarks.

**[2:33](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=153s)** The Y-axis shows the average retrieval accuracy measured as NDCG at 10. And the X-axis shows the average agentic retrieval cost per query. So up and to the left is better. The NeMoTron 3.5 embed and rerank models sit in that combination. About 20% better accuracy and 40% lower cost than the alternative open models. Hence, higher performance enables the same agent to reach better answers with fewer turns and fewer tokens. Now let's go a little deeper.

**[3:26](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=206s)** Let's start under the hood with a simple question. For example, let's take the embedding nymphs that we shipped earlier in the year um and we analyze these to understand what is actually required and what can we remove. When we analyzed our Python-based embed nymphs, we realized we had 128 packages installed. Um 54 of those loaded at startup and only about 12 fired per request. That's under 10% utilization and the rest was just baggage on disk. On the other hand, when we started from first principles and put a rust based NIM together, we found that with 35 crates um of

**[4:17](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=257s)** handcrafted code and every one of them fires per request. One binary, no process boundary, no interprocess communication and 3.5 times fewer packages. We drastically reduced the container size on disk as well as the memory footprint. The takeaway is don't ask what you can add, instead ask what you can justify. Bloat isn't only in packages. It's also in the indirection layers that we found. So let's look at the path of an HTTP request that goes from the client to the GPU.

**[5:07](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=307s)** On the Python NIM, we had seven layers. This included fast API, some validation, um a GRPC client. Um we had a separate OS process in there. Um we used Triton for model serving and then the TensorRT based um engine. Whereas when we put the rust NIM together, um it only had four layers. Axum in Tokyo, um a rust uh pipeline with Cudark um and the GPU libraries and a custom execution pipeline. Once you see that pattern, the natural next question is what complexity do we need to tackle from those evicted layers that we haven't accounted for?

**[5:57](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=357s)** So let's go back to first principles. Here's the reality. We have five model families, 12 GPU skews all the way from ampere to Blackwell and now coming up to Rubin. We have three precisions, FP 16, FP8 and NBP4. And so this makes a total volume of about 180 cells. Let's look at one of those cells, VLM embed for a B200 NVP4. For that particular cell, it has to have its own tiles, its own kernels and scales. Now, doing this by hand is obviously going to not scale. And so the next question then

**[6:47](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=407s)** is going to be, how do we tackle the complexity? Now, the answer is in three development loops that we found, each running at different speeds. So the first loop is the one that runs for hours and its goal is to make kernels for one cell that we saw on the previous slide faster. Profile hypothesize implement, measure, all with an accuracy and a perf gate before we lock it in. The next loop runs over multiple days and the goal is to make each slice by skew and precision faster. We sweep the full skew matrix and use a speed of light heat map to

**[7:38](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=458s)** guide the next set of improvements. Now, loop three runs over weeks and the goal is to make the entire volume across domain, precision and skews faster. Our release candidates go through benchmarks, QA, security and legal checks. And if an RC fails, in that case, we get feedback to work on one of the earlier loops until we've perfected what needs to be shipped. Agents and guardrails drive these loops with human oversight. Gates give us speed with safety and every failure is an opportunity to learn

**[8:31](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=511s)** and improve the entire process further. Through this work, we discovered a set of techniques that kept paying off. So let me give you the framework because the number of techniques that we found were plenty. And so we had to organize this um as a framework so that others can learn from it and go apply those same in their respective stacks. Let's picture a request going from the CPU to the GPU and back with host memory and GPU memory in between. The team discovered many techniques and they are grouped here by the five dimensions.

**[9:19](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=559s)** Time, space, and context are the three dimensions which are on the runtime path. And the next two dimensions, domain and actor are for the build time. We'll see some representative techniques in each of those dimensions so you can take the pattern home. Let's start at the bottom of the hardware. First dimension is time. Let's look at a per request time. Previously, the GPU sat idle while the CPU handled tokenization. To fix this, we moved regular expression and byte pair encoding

**[10:08](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=608s)** onto a single CUDA kernel that wrote directly to the device memory. And the result was we completely bypassed the CPU loop and the entire request path starts instantly on the GPU. Next, in our old approach, we had Python hops and about 800 kernel optim uh kernel submissions per request uh for a single uh object detection NIM. Whereas for our new approach, we took a single CUDA graph capture um and the entire forward pass ran uh in a single shot.

**[10:55](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=655s)** And the win was that we could slash the kernel launch overhead through this method. The third technique, previously, every cold start used to have just-in-time compilation of kernels from scratch. To fix this, we hash the source and cache the compiled PTX. And the result was a warm start now completely skips the compile phase, >> minute. >> instantly loading the cache kernel every time, thereby reducing your warm start times as well as cold start times. And so for your stack, ask what am I paying for repeatedly that I could pay

**[11:47](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=707s)** only once? That was time. Next dimension is space. Space is the second dimension. And the question is, how far does your data have to travel? Every extra hop is latency you pay in copies. And so for data movement, the CPU issues a DMA copy engine and it apologies, CPU issues a copy request and the DMA engine moves bytes over PCIe. The first technique was instead of executing expensive data

**[12:36](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=756s)** copies and buffer allocations directly on the hot path, we shifted to reversing and reserving and reusing buffers at startup. Now data only crosses the host to device boundary logically twice. This minimizes traffic and gives us zero allocation overhead with steady latency. The second technique. Previously, every step wrote a tensor back to memory, eating up bandwidth. To fix this, we fused operations into a single cuDNN block and folded batch normalization directly into the

**[13:26](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=806s)** weights. The result, we drastically reduced memory landings, thereby freeing up massive amounts of bandwidth. The third technique. Instead of wasting operations on padding tokens to our longest sequence, we packed sequences and end-to-end and operated the attention kernel to honor an offset array. The this eliminated padding entirely and eliminated waste. From this, what I want you to take back is ask where is data movement happening and why?

**[14:15](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=855s)** Can we avoid moving it altogether? That's space. Let's go next to context. Context is the third dimension. CPUs run threads, whereas GPUs run warps, and switching between them has a cost. The first technique. Before, work was spread across CUDA streams and the runtime's automatic cross-stream event tracking inserted synchronization pauses akin to garbage collection, if you will. That bookkeeping blocks graph capture outright. So we asked, instead, can we have one dedicated thread on the CUDA

**[15:06](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=906s)** stream and we disable the automatic event tracking? The win was no implicit sinks and the forward pass became capturable as one graph. That's literally what made the second technique in the time dimension possible. The next from a context standpoint. The start of request handling used to live in the CPU land. We would parse, tokenize, marshal, etc. Then it handed off to the GPU late. So the two commits, excuse me, the two contexts ping-ponged. What if we do the maximal amount of work on the GPU instead? That ensures that

**[15:58](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=958s)** the context boundary is crossed once upfront. For your stack, ask where are two contexts taking turns and ideally one should be doing the work. Next, let's collapse the hardware and see the layers further. Domain is the fourth dimension. And this is about supporting multiple NIMS in a single monorepo codebase. Start with the primitives. Two rows up top share the vocabulary of stages that we crafted. Each built once and optimized showing their variants. For example, norm has RMS norm and

**[16:47](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1007s)** linear norm or attention has different kinds of attention kernels. Next is composition. Each NIM is a selection and ordering of those primitive stages into one pipeline. We have now three illustrative pipelines that differ in some stages but match a lot of the others. Therefore, adding a model means composing and not forking. For selection, one pipeline select authority enabled us [clears throat] to read the NIM definition,

**[17:34](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1054s)** user preferences, as well as hardware characteristics, thereby returning the entire pipeline once at startup. Initially, our codebase supported only the non-autoregressive models. And therefore, when we launched pars, we had to build its own server and runtime. However, we could add on unique kernels, the ones highlighted in the dark pink background, and refactored our parse codebase so that the same substrate could then be leveraged across regressive and non-auto non-autoregressive models. For your stack, ask what is shared across my packages and arch types? What

**[18:27](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1107s)** is the smallest add-on that makes each arch type different? Let's move next to actor. When multiple developers started working in the codebase along with their agents, concurrent changes had to be made into a monorepo. In such a scenario, how do you maintain integrity for the pipeline and its config? The answer was a domain specific language or DSL. Before a DSL, what a valid pipeline looks like lived in human heads and review comments. So the wrong wiring was caught either late, if at all. After it compiled,

**[19:15](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1155s)** a catalog defines what is legal and an illegal pipeline definition fails instantly providing the requisite feedback. Config tells a similar story. Previously scattered environment config reads made an invisible surface with drifting defaults. Now a typed register with each knob and a convenient show config allows for ease of debuggability for both humans and their agents. For your stack, ask which of the guardrails today live only in someone's head?

**[20:05](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1205s)** Now, with each of those techniques by themselves, you might say were pre-existing or may not matter by themselves. However, the cumulative effect of having each of these techniques strung as a thread of pearls had a compounding effect. And that's what allowed us to post the soda numbers. If you take one question back to your teams, make it this. Where am I paying the same cost twice? Find it and pay it once. Time, start on the GPU, launch once, cache the compile. Space, cross the boundary twice and fuse away the kernels. Context, one thread,

**[20:57](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1257s)** one stream, graph capture friendly. Domain, declare a model, don't fork the engine. Actor, guardrails that compile, configure the documents itself ready for agentic development. With those learnings, I'll now hand over to Aditya from Everpure to show you how this work impacts a real world data platform. Over to you. [applause] >> Well, thanks Kalpesh. We uh we at Everpure are big fans of NVIDIA and all the work that Kalpesh is doing. Uh I'm Aditya. Uh Kalpesh just showed us how to take every unnecessary

**[21:46](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1306s)** hop out of the path between your request and the GPU. I'm Aditya. I'm the data stream lead at Everpure and my job for the next few minutes is to talk about the other half of the pipeline. That's the path between your data and the models. So here's a picture uh that describes the problem really well. On the left is where enterprise data lives today. It's PDF, scanned documents, slide decks, uh file shares, objects, it's all raw. On the right is what an AI agent needs. It needs AI ready data. This is parsed, chunked, embedded, indexed, and ready to be queried in milliseconds. In the middle is all the work required

**[22:35](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1355s)** to go from one to the other. Data stream is the product that runs all this work with the help of Neuvotron thems. It runs on NVIDIA GPUs. Every card that you see here is a stream and it captures the data set, uh keeps it in sync and uh makes it ready to query. Do you see the arrow by the AI agents? It goes both ways. AI agents don't just read once. They come back turn after turn. So what that means is that any staleness or slowness that's captured in this pipeline, every single agent up there pays for it on every single turn. Calpisha's rule was find the cost and pay it once. That applies to data just

**[23:26](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1406s)** as much as it applies to kernels. Let's see what's inside data stream. It's a big picture. All right. Uh here's the whole system and uh orange is ever pure. Green are NVIDIA nymphs. I will walk it the way the data walks it. On the left is enterprise data where it lives today. This file shares over over NFS, object store over S3, and any format that you might have like PDF, office, HTML, even images. Data stream connects to your data where it already lives. We do not ask you to copy it to yet another silo. The ingest service does incremental syncs. So when a document changes, we only pick up what has changed. Not all

**[24:16](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1456s)** of it again. That's Calpisha's pay it once applied to data. The ingest worker does passing and chunking, hands over the documents to the extraction them, which do layout, table, OCR, does a safety pass on the documents. We use the embednem to generate embeddings, and all of that goes into a vector DB. Now on the query side, a user using a web app or an AI agent using MCP, uh they reach the query service. The query service searches the vector DB, hands the candidate chunks to the rerank nem, and the LLM generates a grounded answer. On the right is what makes this an enterprise ready product and not just a demo. It's security through SSO Rback,

**[25:06](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1506s)** observability down to GPU telemetry, a full rag evaluation engine that scores accuracy, groundedness on your answers. All of this runs on Nvidia GPUs in a Kubernetes cluster. Portworks by Everpure provides volumes and Flashblade by Everpure provides unified file and object store. If you have to remember one thing on this slide is that every green box is a Nimotron Nem that Kalpesh's team is making faster. So when they ship a faster them, every stream on data stream gets faster with it. So let's measure exactly that. Here is the measurement.

**[25:56](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1556s)** Of all the green boxes, we swapped exactly one box. That's the reranker. The old one is a text only reranker, 1 billion parameters running on the old Python stack. The new one is a vision language reranker, again, 1 billion parameters running on the new rest stack that Kalpesh showed us. It's the same exact cluster, like same GPU and with the same replica count. We'll go with throughput first. Higher is better. Across 1 to 32 concurrent requests, the new reranker gives 1.8 times to 2.5 times more requests per second. Let's call it 2x.

**[26:44](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1604s)** And now the number that I care more about, this is P95 latencies. This is the tail latency on the request. This is the slow request that your users complain about and they actually end up remembering. On four concurrent requests, we saw 60% reduction on tail latencies. It went from 1.4 seconds to below 600 milliseconds. On high throughput, it actually halved. So it went for about 7 seconds to close to 4 seconds. Something to notice is that uh the new reranker is not a text only. It's a vision language reranker. So now pages with images or charts, they also get reranked. So the model didn't get smaller, the overhead was removed.

**[27:36](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1656s)** So someone running this in production, here's the so what. The same hardware is now giving twice the search traffic with a much better tail latency. Now that's cost and user experience in just one change. So fast models need fast data and fast data needs fast models. That's one pipeline, not two. Back to you, Kalpesh. [applause] >> And I have one more slide to to leave you guys with. Um, and so, um, if you have been building RAG solutions, agentic retrieval solutions if you, uh,

**[28:24](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1704s)** if this talk has made you curious, I would urge you to go, um, get these models that we've created in open source form, um, on Hugging Face get them in NIM form which are deployment ready in your enterprises um and uh they're performance benchmarked. Um we've done the extensive benchmarking and we we can share those numbers. Um we have a reproducible foundation um so that you can start with one of the reference pipelines and then adapt it to your uh use case. Um we also have documentation for any post-training techniques um if uh you want that graph um that we watched earlier uh where you wanted to go up and to the left and you you're curious how can I make it go up further? Um I would suggest uh some post-training

**[29:12](https://www.youtube.com/watch?v=JUEKZ9k9olo&t=1752s)** techniques. Um and then uh NVIDIA has a wide uh open ecosystem of tools uh that we put out there um and feedback is welcome and we want to iterate with you um and we want to make you successful in in whatever challenge uh you are tackling in in your domains. So time for questions. Thank you.
