---
id: MmTXE9X_Gj8
title: "Observability Tooling for Cudagraph Workloads - Natalia Gimelshein & Driss Guessous"
slug: observability-tooling-for-cudagraph-workloads-natalia
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Natalia Gimelshein", "Driss Guessous"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:41:31Z
video_id: MmTXE9X_Gj8
url: https://www.youtube.com/watch?v=MmTXE9X_Gj8
youtube_url: https://www.youtube.com/watch?v=MmTXE9X_Gj8
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# Observability Tooling for Cudagraph Workloads - Natalia Gimelshein & Driss Guessous

**Natalia Gimelshein, Driss Guessous**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=MmTXE9X_Gj8) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Observability Tooling for Cudagraph Workloads - Natalia Gimelshein & Driss Guessous

CPU overheads have become a particularly urgent problem with the Blackwell generation of GPU hardware. One of the most common ways of alleviating it is using cudagraphs. Pytorch has been working on improving overall UX with cudagraphs, this talk will focus on observability improvements.

Cudagraph profilea look bare - just the kernels, no detailed information present in regular profiles

Cudagraphs exacerbate already existing visualization inconveniences - overlapping kernels get dropped from profiles, stream assignments are garbled. Tracking memory used by cudagraphs is inconvenient because it goes to a separate pool and existing visualizations don’t handle it properly.

Cudagraphs also have one important advantage - we replay the same captured work. If we capture enough information during graph capture time, we will be able to cross reference it later to the runtime information collected during replay.

We will discuss what utilities pytorch provides to make profiling and monitoring runtime performance and memory usage of cudagraph workloads as information-rich as possible, with as low overhead as possible, including nearly zero-overhead always on monitoring.

## Transcript

*1,505 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=0s)** Hello. I'm Natalia and today I'm going to talk about observability tooling that we've developed in PyTorch over the recent months to improve profiling and generally using CUDA graphs in PyTorch. First, a brief recap why everyone is talking about CUDA graphs now and why suddenly they became so important. CUDA graphs is an amazing tool to reduce your CPU overheads. And for Blackwell generation of GPUs, two things happened. GPUs became faster, which is what's happening with every new generation of GPUs, and CPUs, for a variety of reasons, became slower. So, the regular CPU overhead, instead of going down, went up and running eager workloads

**[0:50](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=50s)** workloads pretty much became untenable for everyone. So, that's why for the Blackwell generation, CUDA graphs is pretty much a requirement if you want to use your GPUs efficiently. There are a There is a list of reasons people are using CUDA graphs here. So, in addition to just killing the CPU overheads that you have, it helps you reduce the jitter that you have between your multiple processes on multi-GPU jobs. A lot of new features that NVIDIA is developing to make GPUs even faster and more interesting are best used in combination with CUDA graphs otherwise CPU overheads would just kill all the benefits that you are getting from those features. CUDA graphs themselves are a form of

**[1:39](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=99s)** tracing. So, if you don't want to rely on PyTorch or other tracing mechanisms, you have some sort of rudimentary trace in your CUDA graph and you could run some transformations on it directly and make your workloads run even faster. But, here's the problem. Up until a few months back, Uh was very very to actually see what's going on with your CUDA graph workloads. Pretty much your CUDA profiles uh were without form and void. All you were getting uh was uh a wall of kernels in your profiler. And this is actually a better picture uh that is with the fixed 13.4 version of the driver where you are seeing kernels on relatively few streams.

**[2:27](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=147s)** A few months back it was literally a kernel on a stream and there has been hundreds streams on the screen and it was really impossible to make any sense of what you are trying to profile here. The execution stream, as I said, didn't necessarily match what you uh put in the kernel. All your previously uh made CPU annotations, like record functions or uh your CPU side activity that uh PyTorch profiler is typically capturing, like AT&M functions, were not there because during CUDA graph there is no CPU overhead, but the price you're paying for it is no information from CPU. So, how did we solve this problem? The only time uh CPU information is available when you're using CUDA graphs is when you

**[3:15](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=195s)** capture the CUDA graph. So, that's what we are doing. We are recording all the information that we need during the CUDA graph capture using CUPTI callbacks. And CUPTI is an observability library provided by NVIDIA where you can register callbacks when uh some sort of CUDA event happens, for example, adding a CUDA graph node. Then we correlate this recorded information uh that we captured recorded during the graph capture with the uh information that we are getting during graph replay using the node ID as a key to correlate what we are seeing in the profile with what we recorded during the capture. Uh that works great for the forwards. For the backwards, it uh is problematic because typically in PyTorch, as you know, you only spell

**[4:04](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=244s)** out your forward pass and backward happens automatically with autograd and you typically don't have a visibility. So, we've developed autograd hooks that project the information that you've recorded for the forward graphs into the backward and that way you can annotate not only your forward nodes but backward nodes also. And the same autograd hooks also works to project the streams that you are using in forward to the streams that are displayed when you are capturing a backward CUDA graph. So, how this looks in practice? We provide two context managers, mark kernels and mark stream. Mark kernels context manager associate

**[4:54](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=294s)** any information you might want to record during the capture that is available in your eager execution with all annotatable nodes that are happening within this context manager. And annotatable nodes for us are kernels, mem copies, mem sets, batch memory operations, pretty much everything that you would see on the timeline in perfetto trace. Mark stream does all of the above and it also uh records a stream that kernel would have run on in the eager execution so that it can use this information later in the profile to display the kernel where you expect it to be displayed. And here I have an example of how your code would look like if you are using

**[5:43](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=343s)** those context managers. And just as an as an example here, I'm naming the operations that are happening here. But again, as I said, you can pretty much put in any information that you have available at the time such as, for example, input shapes or uh some layer name names or something else. The context managers are nestable, so you can just put them one inside another and the dictionary would just be updated with the new values that you are putting there. Uh as I said, we are using this uh using CUPTI callbacks. And up until recently, uh it was a problem because CUPTI allows only a single subscriber. So, if we

**[6:31](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=391s)** subscribe to CUPTI to record this information during graph capture, subsequent profiling would error out. It would tell you, "Well, subscriber is used already. No profiling for you." So, uh to get rid of this limitation, uh we pretty much developed a new profiling backend uh called QSpy that you can now use in PyTorch by setting profiler config to use it. And uh what it does is it multiplexes the subscriber. So, you can use a single subscriber both uh for uh getting the annotations during the graph capture and uh for producing the profiles that look exactly like regular Kineto profiles that you are used to seeing in PyTorch.

**[7:20](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=440s)** Uh one nice thing uh when we control this profiler completely ourselves is that uh we can also control output formats and this way we directly put the annotations that we've just recorded into the profile itself, so there is no post-processing which people previously were forced to do with uh profeto profiles. So, uh how does this uh look like now? Uh here we see that the kernels are exactly on the streams that we expect to see them. Uh we also can name the streams so that it's easier to uh read the profile than it used to be before. Here, uh I am marking uh FC1 and FC streams to uh uh indicate where the corresponding fully

**[8:11](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=491s)** connected layers run. Unfortunately, it's not as an informative profile as it could be because a lot of kernels are happening in FSDP, and I didn't want to modify FSDP code in PyTorch. But if you have, for example, your own copy of FSDP, you are free to annotate the kernels there also, and it will just work. And here you also see the small arrows that indicate the graph dependencies, so you can see which kernel depends on the execution of previous kernels, and if it's stalled because it really has a dependency, or if it's some artifact of the execution, and you need to work with your CUDA graph runtime. Uh and in addition to this much more informative profiling for CUDA graphs that PyTorch now provides, we also added

**[9:00](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=540s)** extra nice niceties for general handling of CUDA graphs in PyTorch. We can record Python stack traces for all the CUDA graphs, so you can know exactly where a particular kernel is coming from, and it's not a surprise or mystery for you or your agent looking at the profiles. Uh profiles can also display PM samples, which is nice, for example, if you are debugging some communication functions and need to know whether your NVLink or IBLink is active at the moment or not. The graphs themselves can be dumped in a pretty rich way again that agents have a lot of fun reading, and they can correlate the finer points of graph

**[9:49](https://www.youtube.com/watch?v=MmTXE9X_Gj8&t=589s)** structure and dependencies with what's displayed in the profile. Uh also, we have a collection of hooks that could be registered for all points in CUDA graph runtimes, so that it's easier for you to do something every time you replay the graph, do something every time post replaying the graphs, do something every time you end the graph capture such as graph transformations and so on. So, generally just working with square graphs has become much easier and pleasant in PyTorch. And with this I'm exactly at time. Thank you.
