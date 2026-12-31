---
id: 1Exx_pyeqi4
title: "vLLM KV Cache Management for Model-Specific Requirements - Xiyuan Wang"
slug: vllm-kv-cache-management-for-model-specific-requirements
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Xiyuan Wang"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-11-12T15:41:31Z
video_id: 1Exx_pyeqi4
url: https://www.youtube.com/watch?v=1Exx_pyeqi4
youtube_url: https://www.youtube.com/watch?v=1Exx_pyeqi4
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# vLLM KV Cache Management for Model-Specific Requirements - Xiyuan Wang

**Xiyuan Wang**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=1Exx_pyeqi4) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

vLLM KV Cache Management for Model-Specific Requirements - Xiyuan Wang

As model architectures become more diverse, vLLM’s KV Cache management needs to move beyond a fully generic planning strategy. Complex models such as MLA, SWA, Eagle, and DeepSeek-V4 may have different cache types, grouping rules, and tensor layouts, which are difficult to handle cleanly with one unified mechanism.

The current challenge is that model-specific requirements can easily become special branches inside core KV Cache utilities, increasing complexity. Different models may need customized spec grouping, block size derivation, cache tensor creation, and max_model_len adjustment.

To address this, vLLM can introduce a model-customized KV Cache Planner, which turns KV Cache management into an extensible “default planner plus model-specific planner” architecture. It reduces core-module complexity, improves model integration, enables more accurate memory planning, and enhances stability and scalability in long-context, high-concurrency, prefix-cache, chunked-prefill, and agentic workloads.

## Transcript

*1,170 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=0s)** Thanks to join this topic. Hello everyone. Uh my name is Wang Xuan. Uh in the next 10 minutes, uh I'll I'd like to introduce a new KV cache uh feature in VRM. Uh this feature calls pluggable KV cache planning uh which makes models and transforms much more extensible. Um with this feature, every model can now bring its own planning instead of uh sequencing into one generic pass uh in core. So, uh here is the agenda. Uh there are three parts. The problem and the new design and the impact. Um so, uh first, uh quick bit of background

**[0:48](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=48s)** first, uh in case you haven't been inside the VRM core recently. This feature just uh uh is just merged uh into VRM uh a week ago. So uh look at this flow. When the VRM uh engine core boots, uh it plans out the KV cache. Uh first, we look at the um model and ask it, uh what do you actually need to cache? Uh that give us a cache spec for every layer. The model returns the cache spec. Then, we group the layers that uh has to share a block. Uh then, we work out the memory budget. Uh to compute how many blocks actually fit. And uh finally, we create the tensor and

**[1:36](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=96s)** the block tables. Uh So, there's ex-exactly one generic planner in core, and every model has to sequence through that same pass. Uh Um that's the main gap now. So, um what's the problem with this workflow? Uh because you can see that models has gone their Uh gone their separate ways. For example, last year when Deep Seek V3 came this that model in that model every layer looks looks exactly the same. So, it is quite simple. There's only one group. But as more

**[2:24](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=144s)** model came some has different layout. For example, the GRM 3 which is sliding window attention and some models like GRM 5.3 flash is a hybrid model. The attention catch and the linear attention states are two different bits. So, they need the separate groups. And uh What's more for For example, the newest Deep Seek V4 and V4.1 do hybrid packing. Segments with different page page size has to fit into one block uh geometry and uh sometimes that the layout just can't be expressed.

**[3:14](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=194s)** So, we can say that it is very complex in different model with different KV cache uh style, shape, or size. Uh Then let's take a look into the code VM code. There's one function in code that decides a grouping for every model. Uh It's a decision chain that just keep going. There's many if else if else if if else. For example, if this is has bus uh then if this one group or if this is same type but mix back. And what's more uh

**[4:01](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=241s)** uh extra hidden state sketch and and uh more and more it makes the code very complex. Mhm. And uh difficult to maintain. [snorts] If you strip away all those branches, uh here's what a model actually wants to customize customize on the right side. How many uh how do my layers group? How many batches in one block? Where do the tensor go? And how long can a quest be? Mhm. So mhm. All of them now um are hard coded in the core process. That's the problem.

**[4:49](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=289s)** So, uh this uh bring us some real cost. Uh for example, you we can't extend it from outside. Uh you know that there's mhm many out-of-tree platform and uh self-maintained models. Uh for this kind of case, uh you can you you you can only do monkey patch for real arm. And uh uh the second is the global config uh gets um mutated during profiling and we temporarily change the config. Uh and then put it back. And uh it also has reverse dependencies. Uh And the And the last, uh you can say that uh for every model, uh

**[5:38](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=338s)** it has a special KV cache uh need a core PR and the PR change the code very very large. And it it is very hard to re-review and merge and even to maintain the code. So, for the uh pla-platform uh we introduce the pluggable KV cache. The structure is quite simple. So, uh here is the design. We We provide interface called KV catch config builder. You can now search this class in VM code now. When engine core starts up the KV catch, it calls the core plugin pipeline. Please notice that this pipeline is not pluggable.

**[6:28](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=388s)** We just only has two hooks here. The first is get KV catch group. The second is get KV config from groups. They both They are both used for models platform to set their own special special KV group layout. And the logical keeper as the uh as before. If the model or the platform don't don't has different change, they can fall back to the default builder. The default builder performs the same progress as before. So,

**[7:18](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=438s)** once this feature is introduced, how the how picks the planner? When the engine starts, VM first ask the platform, do you have a builder? If yes, that's the that's the red one. Otherwise, the default builder runs. And it checks whether the model declares its own grouping. Uh If neither, everything behave as before. Uh A model doesn't write a builder at all. It It only needs to declare one class method calls a get KV catch group. Uh to tell the car that how how many layers group. Uh

**[8:06](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=486s)** That's the whole job. That's our model need to do. So we Let's take a compare. Uh On the left is today, uniform sparse equal packed header. Uh every special case is an if else else if living inside the core. And every arrow on this picture goes straight through it. Uh So, the result is every model change is a core code. On the right is a new design. Core keep just planning flow. And uh expose uh some standard interface. Uh Uh currently there are two interface. Uh

**[8:56](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=536s)** but I need to say this API is still experimental. Uh maybe we'll change uh some later. Uh And uh to for the workflow, the change is that uh uh your model uh Before your model needs a special carry catch, so you do the design. You you needed even need to patch the core. Uh you go through core review and then um rebases and uh uh has to make sure the code is not breaks broken. Uh And uh now with pluggable planner, some models uh

**[9:45](https://www.youtube.com/watch?v=1Exx_pyeqi4&t=585s)** you just only need to declare one class method next to it. And uh that is that's the whole integration. There's nothing more. Uh Uh all the planner are auto detected. And uh uh the users uh mm It doesn't affect any user usage. Okay, that's all uh I share here. Thanks.
