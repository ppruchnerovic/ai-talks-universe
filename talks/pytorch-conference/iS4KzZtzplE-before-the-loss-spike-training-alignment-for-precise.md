---
id: iS4KzZtzplE
title: "Before the Loss Spike: Training Alignment for Precise PyTorch Debugging at Scale - Ziming Zhou"
slug: before-the-loss-spike-training-alignment-for-precise
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ziming Zhou"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:41:28Z
video_id: iS4KzZtzplE
url: https://www.youtube.com/watch?v=iS4KzZtzplE
youtube_url: https://www.youtube.com/watch?v=iS4KzZtzplE
tags: []
topics: ["Governance, ethics & regulation", "Training, fine-tuning & model building"]
transcript: true
---

# Before the Loss Spike: Training Alignment for Precise PyTorch Debugging at Scale - Ziming Zhou

**Ziming Zhou**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=iS4KzZtzplE) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Before the Loss Spike: Training Alignment for Precise PyTorch Debugging at Scale - Ziming Zhou

Large-scale PyTorch training often fails in the most frustrating way: a tiny bug corrupts a few values, nothing obviously breaks, and only much later the run starts to drift. Loss curves tell you something changed. They rarely tell you where it first went wrong.

In practice, engineers often debug by comparing a suspect run against a known-good reference: the same checkpoint, the same seed, or a version before a stack change. But loss curves and gradient norms are still too coarse to pinpoint.

This talk introduces training alignment: a way to systematically compare two supposedly equivalent training runs and recover the longest prefix where they still compute the same tensors. The first mismatch becomes a precise debugging pivot. In OpGuard, we realize this with bitwise alignment at semantic operator boundaries, turning debugging from guesswork into finding the first wrong tensor.

I’ll show how this works in real production PyTorch systems with fused kernels, distributed collectives, async streams, graph capture, etc. With lightweight tensor fingerprints and schedule-tolerant trace alignment, we can localize semantic drift far more precisely than loss or gradient monitoring.

## Transcript

*1,472 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=iS4KzZtzplE&t=0s)** So, hello everyone. Um, I'm Ziming Zhao. I'm currently a PhD student at University of Michigan. I'm also a researcher at ByteDance AI. Today I want to present something that is um people are talking about speed and throughput all the time. But today our topic might be a little bit more mysterious. In reality, the bug is mostly what we get. And it can happen at every layer, every stack, from the software to the hardware. And hidden bugs are expensive. A lot of the time a bug does not lead to crash. It just silently change the values. For example, most of the frontier models like Anthropic, Meta, OpenAI, they all reported significant amount of waste of compute due to some hidden error in the

**[0:49](https://www.youtube.com/watch?v=iS4KzZtzplE&t=49s)** training infrastructure. And there's even a cop There's even an OpenAI researcher in a podcast who mentions that the one that fix more of them, which means bugs, end up training better models. So, bug is making us a trust crisis. And the question we want to ask is, when can we fully trust an optimized implementation in a production training stack? An easy way we can think of, and that may be quite intuitive, is to compare with some native implementation like PyTorch and Megatron. And that's why I'm all here for. So, we can do the same input, use the same initial weight, and do the train do the same training setup, and just see do the loss curve diverge.

**[1:38](https://www.youtube.com/watch?v=iS4KzZtzplE&t=98s)** And what we expect is a very obvious loss spikes. Where the bug happens, and there's not it would soon get manifested. But in reality, sometimes the bugs may be more creepy than we thought about. Here's a production curve in a in a production training example. Right now, the loss curve looks super healthy and a green and a red curve like overlaps perfectly, but once we zoom in, there's a tiny mismatch at step 481. Only around 10 to minus five. That bug actually took five days of manual debugging in ByteDance's internal production environment. The actual root cause is a buggy kernel that caused the data race. And it's a native implemented PyTorch

**[2:28](https://www.youtube.com/watch?v=iS4KzZtzplE&t=148s)** kernel that has been sitting in PyTorch repo for more than seven years. The kernel corrupts an output tensor somewhere in the backward pass, but the loss does not visibly diverge until much later. So, given that sense, the debugging in a production stack seems more like random guessing because the noise can be derived from many, many places and it can be propagated from an arbitrary step, an arbitrary rank, an arbitrary operator. So, what we can do here is actually the main takeaway we're doing is to try to push the granularity of our comparison one step further. The loss is ambiguous because it's only aggregated matrix of a lot of different computation.

**[3:16](https://www.youtube.com/watch?v=iS4KzZtzplE&t=196s)** What if we can zoom in into one specific computation? So, here we are proposing a concept of training alignment. So, given the training runs, we view them as a sequence of computation that is doing underneath. And we compare the tensors at each point. The tensors, if they're doing if the two training runs are doing the same computation, the tensor must match either bit by bit, ideally, or they have some numerical tolerance, but it shouldn't be diverged too much. And that's a key idea because once we have that, the first mismatch point becomes a very clear pivot for debugging. For example, if the input of an arbitrary arm S norm kernel is identical, but output diverge, we must know that the bug was introduced inside

**[4:04](https://www.youtube.com/watch?v=iS4KzZtzplE&t=244s)** this op. And why I'm mentioning bitwise reproducibility because it's gaining traction and it becomes like a fundament principle like a requirement for right now's pre-training stack across a lot of big companies. Even if we cannot make that, numerical bitwise numerical alignment can still point a very clear way for us to narrow down the diffs. So, we're proposing our tool called OpGuard. How OpGuard work is pretty much simple. We have some determinism control at first hand to control some of this like noises that we hope should not change the bit. And then we do a pre-flight stage around five steps to discover the stable ops of our interest.

**[4:53](https://www.youtube.com/watch?v=iS4KzZtzplE&t=293s)** And then we do guarded replay. We run the reference run and the super optimized run that we want to investigate. And we will collect the compact fingerprints at the ops boundaries. And then we can just like compare those signatures we calculated offline. That's a pretty simple strategy, but it turns out to be pretty effective as well. The impact is that OpGuard can change the by dance debugging workflow. Beforehand, developers usually manually compare the two runs and guess what system to check when they suspect there's an like a hidden bug going on. But right now, they can just provide the reference run and the suspect run and we will provide the first mismatch to the to the developers with a visualizer so that they can inspect. And it reduces triage time of production

**[5:43](https://www.youtube.com/watch?v=iS4KzZtzplE&t=343s)** incidents from days to minutes. In our paper, we select more than 20 cases in by dance production training environment and it can also like significantly reduce the training time. Now, this is the storyline from 2025. Now, it's 2026, 1 year passed and a lot of things happens. And the most prominent thing is the agent. So, we're also supporting our debugging method to agent. And agents are super good at this once they have a narrow scope. And we are providing the scopes for agents to do the debugging, basically. I'm showing a a concrete case um where we found out the first diff actually happens in this self.id IPG buffer. Of course, you don't know what it is because it's hidden inside the Megatron framework, like uh

**[6:32](https://www.youtube.com/watch?v=iS4KzZtzplE&t=392s)** very concrete implementation detail. But agent are super easy to comprehend that and directly uh infer the root cause, which is a race condition between multiple streams. Once we have that pivot of information, we can do very targeted and precise debugging. Not to mention that uh like how complicated the bug could be. Um like internally, we have successfully diagnosed race conditions or just unexpected numerical drifts and even hardware silent corruptions. Now, it's a when we can um it's a it's a it's a pretty much uh showcase of what agent can behave with or without agent uh UpGuard support.

**[7:20](https://www.youtube.com/watch?v=iS4KzZtzplE&t=440s)** Without agent without UpGuard support, agent can get have some guess, but it's pretty random and there's no bug location. But once UpGuard's output has been inputted as uh two to the agents, they can give you the concrete pointers of the specific line of code and what is going wrong. Besides that, there's an unexpected numerical uh deployment lesson. Uh UpGuard is initially developed to detect software issues, but it also turns out to be super effective for hardware silent corruptions. And these machines had already passed the standard health checks and stress tests from uh Nvidia, for example, but when they do up-level comparison, then we still find some mismatch and we successfully diagnose over 21 SDC machines.

**[8:08](https://www.youtube.com/watch?v=iS4KzZtzplE&t=488s)** We support a lot of like uh major production training stack. We support CUDA graph, torch compile, kernel fusion, and we are right now expanding our alignment spectrum to more diverse parallelism configs. Up Guard is now open source, and uh here's the like how to set it up. Pretty simple. Just install it, and it will be integrated into your native agent, and with like the guarded agent like Up Guard support, the debugging can become super super easy. Um here we I'm also glad to announce that Up Guard has been fully open sourced from ByteDance production training stack, and if you like Up Guard, please give us a star. Yeah, that's all. Thanks for listening. Yeah, are there any questions?

**[9:03](https://www.youtube.com/watch?v=iS4KzZtzplE&t=543s)** Pass down the mic. >> Is this tool framework agnostic or hardware agnostic? Can I use Up Guard on, let's say, JAX on another accelerator? >> Yeah, I think that's a really good question. Um right the the prin-the fundamental principle of Up Guard design is is agnostic. Basically, we're doing AS AST wrapping, that sort of stuff. So, we're adding a small instrumentation before and after the kernel computation. So, um I mean, the the the method is uh I like we have also tested to a lot to like uh over 10 um training frameworks,

**[9:53](https://www.youtube.com/watch?v=iS4KzZtzplE&t=593s)** and it all works. For JAX, um we haven't tested yet, because we don't uh we don't have such cases in internally, but I I think it's not a uh not a tricky thing to support. Yeah. Okay. Okay. >> Yeah, thanks.
