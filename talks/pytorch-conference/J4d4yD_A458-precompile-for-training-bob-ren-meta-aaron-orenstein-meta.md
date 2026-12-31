---
id: J4d4yD_A458
title: "Precompile for Training - Bob Ren, Meta & Aaron Orenstein, Meta, Inc"
slug: precompile-for-training-bob-ren-meta-aaron-orenstein-meta
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Bob Ren"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:41:28Z
video_id: J4d4yD_A458
url: https://www.youtube.com/watch?v=J4d4yD_A458
youtube_url: https://www.youtube.com/watch?v=J4d4yD_A458
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Precompile for Training - Bob Ren, Meta & Aaron Orenstein, Meta, Inc

**Bob Ren**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=J4d4yD_A458) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Precompile for Training - Bob Ren, Meta & Aaron Orenstein, Meta, Inc

Distributed training systems today often compile the same model independently on every GPU rank. At small scale this is mostly an inconvenience. At large scale it becomes a major operational cost: thousands of GPUs can remain idle while identical compilation work is repeated across the cluster.

Beyond startup overhead, per-rank compilation introduces deeper systems challenges:

* Different ranks can make slightly different compiler decisions even when executing the same SPMD program, leading to NCCL hangs and job failures.
* Large training jobs waste substantial cluster capacity performing redundant compilation work across thousands of GPUs at runtime.
* Independent autotuning can choose different kernels on different ranks, creating numerical inconsistencies and making debugging and reproducibility much harder.

This talk introduces Precompile for Training, a new abstraction for compiling distributed SPMD programs once and reusing the resulting artifact across all ranks. If every rank shares the same compiled graph artifact, compilation can move ahead of GPU allocation while guaranteeing identical execution and kernel selection across the cluster."

## Transcript

*1,995 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=J4d4yD_A458&t=0s)** So, uh let's ask a question first. Quick show of hands, who's waited on Torch compile at startup? I have. Wow. You guys have very fast Torch compiles. Torch compile at startup, you know, has to do a bunch of stuff, has to compile. At Meta, we have a lot of GPUs. In one sense, you could say we're GPU rich. But, the problem is we have even more jobs waiting for them. So, we're also kind of GPU poor. And a GPU sitting idle while it waits for compile is expensive. So, we took one of Meta's largest training jobs and made it have less GPU by compiling once on one GPU, and then every rank just loads that result. And we're going to talk about how. So,

**[0:47](https://www.youtube.com/watch?v=J4d4yD_A458&t=47s)** little basics first. So, if you think about what's happening, a rank is one GPU and one process. It compiles at the beginning, but that's not the last time. If you have a new shape, it can trigger a recompile mid-run. And that can happen over and over again. That recompile can spike memory into an OOM, and the compiler workers are kept around for recompile, so they quietly steal CPU and memory from targeting uh from training. Now, if you scale it up N GPUs, you know, you're running 128, 256, 2,000 GPUs, data parallel training, every rank runs the same program, so every rank compiles essentially the same thing, recompiles included. The total cost ends up being one compute multiplied by every

**[1:37](https://www.youtube.com/watch?v=J4d4yD_A458&t=97s)** shape multiplied by every GPU you're holding. And a system like ours, where a higher priority job can preempt you, you pay for that over and over again on every preemption. So, what are the individual problems? So, the first problem, every compile and recompile, the GPU sits idle. While the compiler runs, nothing trains. Second, every rank is basically doing the same work. The same graph compiled n times over. But it's not exactly the same work. When we compile today, they're slightly different. They're the ranks bake device indexes, process groups, things like that into the graph. There's also other things. It's non-deterministic.

**[2:24](https://www.youtube.com/watch?v=J4d4yD_A458&t=144s)** Take max auto tune for example. On every rank it benchmarks and keeps the fastest. When candidates are within noise of each other, so they're very close, this rank can pick one, that can rank can pick a different. And so the winner gets baked into the into the ranks. And so each rank can be subtly different to that point. And that can actually change your numerics. So, at this point you might be saying, "Well, can't we just do this work up once up front?" Glad you asked. That's precompile. But it took some work to get there. So, what do you have to do? The first step is making the output rank agnostic. We want it so that one rank can compile and use that work on every other rank.

**[3:13](https://www.youtube.com/watch?v=J4d4yD_A458&t=193s)** So, here's an example of the kinds of things that get specialized into a graph. So, on the left is before, on the right is after compile on one rank. So, before the guards check for GPU 3, process group zero, we hardcode device 3, group zero, and that file only runs on GPU 3. Try to run on a different GPU, it won't work. When we turn compile one rank on, the guard checks for the current GPU. The code asks for the current device when it runs, and the process group is passed in as an input. So, the same file can run on every GPU. Now, this assumes SPMD, single program. Every rank is running the same thing. With MPMD, multi program, you have to have multiple versions of this, but it still it still can be done. You just need one

**[4:02](https://www.youtube.com/watch?v=J4d4yD_A458&t=242s)** per program. Guards have the same problem. So, Dynamo, when it's tracing your graph, builds them up while tracing. And some of those things it's guarding on only make sense in that one process. An object's address, a dict's version counter, a function's identity. On another rank, those will never match. They just don't make sense. So, what we do is the artifact keeps only the guards that make sense. Tensor dtypes shapes types by name, plain values. Everything we drop, we report, so nothing disappears silently. Now, that's the stuff we can do. There's a word of caution here. Neither of those fixes covers your Python code. So, for example,

**[4:51](https://www.youtube.com/watch?v=J4d4yD_A458&t=291s)** if you do a get rank, that returns a plain int, at least today. So, Dynamo bakes that plain int, rank zero for example, into the graph and guards on that rank. Every other rank fails that guard, so now that code can only run on rank zero. So, to avoid that, keep the rank-dependent branches outside of the compiled region, and you can deal with that. All right, and I'm going to turn it over to Bob. >> Okay. So, now that we have um every single rank with the uh same graph, we can move towards a paradigm where we only compile once, and we call this precompile. So, the basic idea is that um you'll have a single capture job that will do the compilation for the for all of the

**[5:40](https://www.youtube.com/watch?v=J4d4yD_A458&t=340s)** inputs that you expect to uh run your training job with, and produce a single artifact. Then, you spawn up your training job, uh and those training jobs simply load the artifact and start running. Uh no compile whatsoever. So, here you have a timeline of um what torch compile does and what precompile uh looks like. So, typically on a cold start with torch compile, you're going to use Dynamo to trace uh trace out your model. You're then going to run AOT Autograd to trace out your forward and your backwards. And then you're going to run Inductor to do code gen. And for warm starts, you can sometimes skip Inductor and you can sometimes skip AOT Autograd, but you still have to trace the graph with Dynamo. And that can take time. And so with precompile, what's nice is you can skip all of these compile steps and simply load the artifact and start training

**[6:28](https://www.youtube.com/watch?v=J4d4yD_A458&t=388s)** right away. So, what's the trade-off? So, on the one hand, you get a compiler free training loop. So, what that means is no recompile. You don't have to keep compile workers up. You compile on a single GPU, not N. And you also get the nice determinism benefits of having the same kernels run on every rank. However, you do have to specify all your inputs up front. You do have to manage the complexity of an additional job that does the capture. And then lastly, you own invalidation. And what do I mean by invalidation? Well, ultimately precompile is a contract. So, we can do certain things like check the PyTorch build and check the Python version. Um, but ultimately, if you change your model code between capture time and training time, there is risk that you'll

**[7:18](https://www.youtube.com/watch?v=J4d4yD_A458&t=438s)** have um uh subtle um subtle errors. And then lastly, as Aaron talked about, we do require SPMD. So, you cannot branch on rank in your in your model code. So, how do we do internally? So, internally at Meta, we have a monorepo. Um, and so all model changes are actually captured in commits. So, we create a compound key with the model so with with the commit as well as the model name. And then when we run our capture job, we capture the artifact and we write to our artifact store with this compound key. We then kick off our training job and all the ranks of the training job load the same artifact with the same compound key. Okay. So, what do the results look like? So, we ran this on one of our largest internal models at Meta. And we effectively have the same run-to-run

**[8:06](https://www.youtube.com/watch?v=J4d4yD_A458&t=486s)** loss curves as torch compile. We've seen around 80%reduction in compile time and 20%reduction in overall GPU hours for these jobs. And to build intuition on how we get these savings, the basic idea is that for regular torch compile, your compile time scales with the number of ranks. So, if you go from 4 to 16, you're going to 4x your compile time. But with precompile, your compile time stays constant. And so, the basic idea is as the number of GPUs you use in your job scales up, your savings get bigger and bigger. So, at 16, you're saving 1.7 hours per launch, but at 2,000, you're saving 300 GP hours every training job. Okay. So, how do you try it? So, this is actually all available today on nightlies.

**[8:53](https://www.youtube.com/watch?v=J4d4yD_A458&t=533s)** It's a pretty simple API. It's a context manager that you can use to capture all your various inputs into a single artifact. And then a secondary load API to load this artifact on your training jobs. Okay. And then so so in summary, what is precompile for training? It's all about compiling once, running on every rank. Compile on one rank makes every graph the same across all ranks. Compile once, load any everywhere means that there's no more compiler in the training loop. And lastly, the artifact is a contract that you hold half of. So, make sure that the environment you use when you capture your artifact is the same as the environment you use when you run your artifact. Okay, thank you. >> Exactly. That's unbelievable. >> Thank you. I didn't look at all. I was too stressed. >> Um

**[9:42](https://www.youtube.com/watch?v=J4d4yD_A458&t=582s)** questions? Do we have time for questions? Uh I know you, so we'll go with you. [laughter] I don't know if we have another mic. >> Right here. >> Yep. So, there's a question over here. Your party. You should hold it. [laughter] >> So, for this pre-compile we assume we have a homogeneous platform of accelerators. >> Right? >> That's right. >> Thank you. >> Yeah, yeah, it If in theory you could have a heterogeneous set, but you would need to pre-compile once for each type. Yeah. That's right.

**[10:29](https://www.youtube.com/watch?v=J4d4yD_A458&t=629s)** >> Uh so, for the the distribution of the program, is that um done through like an NFS or something or some other way? >> We leave it to you. [laughter] Um so, for us uh the system that we're building on has a way to distribute things uh artifacts. Uh it already does this for its data loader and and things like that. So um but we're we're kind of free from the OSS API a lot it requires you to come up with how to distribute the artifact itself. >> All right, thanks. >> So, an NFS would work fine. Yeah. Is there Ah. So, the the question is what happens if you pre-compile but the model breaks the contract? Bob.

**[11:17](https://www.youtube.com/watch?v=J4d4yD_A458&t=677s)** >> So, the word I was looking for is silent incorrectness. And so, that's what you'll get. Yeah, so that's why it's very important to to keep the environment the same. It would be silent incorrectness. So, you might just have the wrong numerical results. So, so typically with torch compile, we are very principled where we guard every single thing. We'll guard the idea of the object, we'll guard everything we can. But with pre-compile, we do have to relax those constraints and so, that's why you'd have to make sure that the environment's the same. Yeah. >> So, uh sorry, the result the result for what or alarms? >> Yes, so this is um I think we actually published a recent blog post about it.

**[12:04](https://www.youtube.com/watch?v=J4d4yD_A458&t=724s)** It's like gem, g e m. It's basically the model we use within ads to do um recommendations for for ads and click-through rate and things like that. Yeah. >> So, it's it's not an LLM. It's It's a It's a recommendation system. All right. Thank you. >> Thank you.
