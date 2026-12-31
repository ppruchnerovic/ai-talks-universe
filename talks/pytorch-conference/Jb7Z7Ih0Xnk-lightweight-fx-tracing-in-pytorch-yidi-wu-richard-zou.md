---
id: Jb7Z7Ih0Xnk
title: "Lightweight FX Tracing in PyTorch - Yidi Wu & Richard Zou"
slug: lightweight-fx-tracing-in-pytorch-yidi-wu-richard-zou
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Yidi Wu", "Richard Zou"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:43:26Z
video_id: Jb7Z7Ih0Xnk
url: https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk
youtube_url: https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk
tags: []
topics: ["Evals, observability & reliability", "Training, fine-tuning & model building"]
transcript: true
---

# Lightweight FX Tracing in PyTorch - Yidi Wu & Richard Zou

**Yidi Wu, Richard Zou**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightweight FX Tracing in PyTorch - Yidi Wu & Richard Zou

Dynamo is the frontend for torch.compile. It captures graphs by tracing Python bytecode execution, allowing it to handle arbitrary PyTorch models by falling back to graph breaks when it encounters unsupported behavior. This flexibility is useful to support a multitude of PyTorch models, but we’ve received feedback that Dynamo is too heavy for use cases where users require a full graph.
In this talk, we present a lightweight FX tracer based on make_fx. Instead of trying to capture the full semantics of Python, this tracer targets functionally pure PyTorch code. In exchange for that restriction, it is much simpler than Dynamo and provides a more learnable programming model, inspired by JAX-style tracing.
You’ll learn how the lightweight tracer API works, what guarantees it provides, how it differs from Dynamo, and how it interacts with other APIs.

## Transcript

*1,860 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=0s)** Hi, everyone. I'm Yidi. Today, I'm Today, I'm going to talk about lightweight FX tracing in PyTorch. So, in terms of PyTorch program, uh mainly two parts. The Python orchestration code that does all the control flows, something like you switch between whether you're doing MOE or some data classes, you wrap your outputs and inputs. And there is also the tensor operators that does the actual tensor heavy lifting of running the actual kernels. And graph tracing is actually extracting a sequence of operators from this PyTorch program. And with this graph, we could do a lot of optimizations. There is a visualization of the operator that's actually executed for this deep seek

**[0:49](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=49s)** base three model on the right. And you can see all the operators, so you can do all kinds of optimizations. So, maybe you you've already seen the graph trainer talk where you could I'll just repeat what we could do with the graph here. First, you could identify the optimizations. There are a lot of fusion opportunities that are easily missed or you just if you're just staring at the original Python code. But with the graph, they are very explicit. The operator in the graph, their producer consumer relationships are also very explicit. Compared with the PyTorch profiler traces, they also have the actual tensor dependencies where you could map to the map back to the original Python program. We could We could also identify those

**[1:38](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=98s)** implicit D type casts or like copies in for example, in autograd engine or the FSDP hooks. And in the end, we can also do a critical path analysis by joining your data data flow with the profiler traces. And the second big part is you can share optimizations. Suppose you are optimizing for multiple models and the different models are can share the same graph passes you wrote for your graph since the graph IR is like a program programmatically changeable. And then you can also share the optimization for heterogeneous genius hardware and the different hardware even though they are different in the lower level, but have at the graph level they can share the fusions for example.

**[2:27](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=147s)** And in the end because you also have a separate graph IR, you could do more aggressive optimizations. You could fuse cross layers cross the semantic boundaries of the original Python code. And you don't need to worry about how do I integrate this mess up fusions into the original implementation and it keeps the original implementation clean. We a recent emerging use case is that you could do agentic hill climbing on this graph IR without worrying about polluting the original user code. So, how do we get a graph? There are many approaches we have been we have invented and they mostly fall into these two categories these three categories maybe. First line is Dynamo.

**[3:17](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=197s)** Dynamo is this batch code enumerator. It additionally compared with like it's most biggest advantage is to it can capture the Python orchestration code. And something like you mutate a global variable, you change your list, your data classes, they can also create the Python enumeration for these codes and gives you a graph. But sometimes it has coverage gaps that causes graph breaks. Also some people might encounter a very long compilation time if you try to apply it to the whole model. And the other option is make effects based. Make effects is basically touch dispatch based implementation for the tracer. It intercepts all the operator calls, so

**[4:05](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=245s)** it can reliably capture a full operator graph. But the downside with is it cannot capture the Python orchestration code. So, all the side effects, all the tensors, all the data all the data structures, lists, and dictionaries are gone a given this like tracing. So, really the other current solution for getting graph is the coding agents. The pros is that you can it's very flexible. You just say ask agent, can you give me a graph for this model? And forward and backward is very easy to use. But the correctness are not always guaranteed. You need to install your guardrails, and you need to check explicitly for say whether this operator is actually recomputed in the backward

**[4:54](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=294s)** because you want to save the memory. Or sometimes it also costs a lot of tokens and repeatedly. So, what we really want is an ideal tracer. For on the Dynamo side, we are working on trying to hill climbing the Dynamo implementation and try to make it better coverage and make the compilation faster. But on the other hand, we are trying to we are thinking about the whether we can make a make effects better and have a correct make effects based tracer. So, we think about this program problem. So, when make effects can be correct? So, the our key assumption a key observation is that when we have this CUDA graph and all the all the that matters is all the kernels that's launched, and we only need to map the

**[5:43](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=343s)** kernels into operators for the that's a sole job of this tracer. So, a background some background about the CUDA graph. CUDA graph are essential for models running on modern GPUs. It removes CPU launch overhead by invoking the kernels on the device. So, at the CUDA graph capture stage, the program is captured as a tape of CUDA kernels. When you replay the CUDA graph, only the recorded kernels are replayed. Therefore, if your program is CUDA graphable, that means you can ignore anything like the Python registration code. You just do replaying the recorded kernels. And uh with this assumption, like your program is CUDA graphable, and

**[6:31](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=391s)** you're willing to pay the cost of making your models CUDA graphable, you could have this like a CUDA graph FX. So, this is a correct tracer, while it's also very simple. So, the APIs is like make CUDA graph FX for your function, and you got this trace. Then you could replay this trace. You could also extract the FX module inside this trace and then do optimizations on it. So, the mental correctness model for this for CUDA graph FX is just all the kernels invoked that invoked by PyTorch operators are captured automatically. All the kernels that do not go through a PyTorch operator will be reported as error with stack trace. And the fix is to wrap the

**[7:21](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=441s)** kernels as custom ops at at where they are invoked. And streams and events are also carried in the graph. So, with this guarantee, we kind of have certainty that CUDA graph FX can be correct. So, what's unique about CUDA graph FX? So, the first thing that is that you don't need to write fake kernels. And uh because in in in practice, we feel like the users complain about uh writing a fake kernel, you need to maintain a separate copy even with agents, it's kind of tedious. So, we have this design that you just use real tensors, but you skip keep the actual computation under a CUDA graph recording. So, you could like

**[8:08](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=488s)** still be fast, but you don't need to write fake kernels anymore. One trade-off here is that you can imagine that we do not support dynamic shape at the moment because CUDA graph won't support dynamic shape anyway unless we have the dynamic shape CUDA graph support if you attend the talk. And we also have this like a easier-to-use custom ops. They will support data class and the PyTorch input and output. This will make the annotation of the kernels invoked much easier. And we can view the graph capturing process as a agentic hill climbing loop because we have the correctness guarantee where all your kernels are captured. You could also replay the captured graph and the compare the bit-wise parity with the

**[8:57](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=537s)** original implementation. So, just ask your agent to try apply CUDA graph effects on this model until all the graph uh fix all the missing kernels with custom ops and you can like get a graph and start writing your favorite graph passes. Okay, let's do a quick demo for a fusion explorer like I have coded based on a graph for this deep seek wave 3 model and show some optimizations we could do. So, everyone can build this visualization using your way. So, this is just a web web coded demo. And say suppose this is the full model. You can see this is the pseudo code. Maybe it's a little bit too small.

**[9:45](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=585s)** Let us So, this is the full code where you call the model forward. This is the last layer model forward, last of backward and everything else. Okay, let's take a look at how can we Suppose you are working on a model that you are not familiar with and you want to see oh where can optimize this trace, right? So, you click you can click and right and you can see all this forward takes this much time and with the streams on the side. So, these are the all gather streams. If you click on it, they will Okay, never mind. So, this is a forward taking this much time. Then, this is last function. Then, you check all this Why is this last function is taking so long? Then, you can go inside and see All right, there is a two copy over here. If you will take a look at the two copy, because this is the operator

**[10:33](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=633s)** graph, so we have all the operator informations, the inputs and outputs. So, this is a inputs, then this is a outputs. So, it's essentially doing a D type casting. When you map it back, it's a kind of obvious where is you do a float here. But, uh sometimes you could miss this optimization and then waste a a bunch of time doing this two copy. So, one naive way and one simple way is just, "Oh, ask an agent, can you optimize this two copies and cross entropy loss together?" And try write a fused kernel for them. And maybe you can see, "Oh, can you fuse 608 and 610?" And trust me, the agent is pretty good at writing this kind of kernels. Then, you could save 1.3 microseconds. Then, we could also take a look at the

**[11:23](https://www.youtube.com/watch?v=Jb7Z7Ih0Xnk&t=683s)** actual forward. And uh you can see all this is decoder forward. It's also very helpful when you are using a new code base where you don't know all what's actually happening and what's happening inside each optimizations. And then, you could take a look. Then, you can see all the FFs FSDP pre all gather. When you when clicking to it, you will see the operators inside. So, I'm using a fake PG, uh fake process groups, so we can uh uh but uh but uh you can you can see all these things happening at the same time. Okay, let's go back. So, the takeaway is that you can try the tracer at codagraph torch codagraph effects at metapet torch today.
