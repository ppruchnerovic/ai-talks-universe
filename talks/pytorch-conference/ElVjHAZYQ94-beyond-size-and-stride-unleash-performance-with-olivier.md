---
id: ElVjHAZYQ94
title: "Beyond Size and Stride: Unleash Performance with... - Olivier Tardieu & Avery Blanchard"
slug: beyond-size-and-stride-unleash-performance-with-olivier
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Olivier Tardieu", "Avery Blanchard"]
channel: "PyTorch Foundation"
duration_min: 12
published_at: 2026-11-12T15:41:31Z
video_id: ElVjHAZYQ94
url: https://www.youtube.com/watch?v=ElVjHAZYQ94
youtube_url: https://www.youtube.com/watch?v=ElVjHAZYQ94
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Beyond Size and Stride: Unleash Performance with... - Olivier Tardieu & Avery Blanchard

**Olivier Tardieu, Avery Blanchard**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=ElVjHAZYQ94) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Beyond Size and Stride: Unleash Performance with Device-Aware Tensor Layouts - Olivier Tardieu & Avery Blanchard

In this talk, we review the many ways, both obvious and less obvious, that tensor layouts affect performance — spanning cache locality, memory bandwidth utilization, NUMA effects, and hardware-specific tiling constraints. PyTorch tensors encode only minimal information about these physical considerations — size, stride, and storage offset — which is insufficient to capture the hardware layouts required by modern accelerators.

To address this, we introduce a tensor layout extension that enables device-aware specialization of tensor layouts, including tiling and NUMA-aware placement. This lightweight extension preserves standard PyTorch tensor semantics by introducing a separate, more expressive physical layout, allowing precise control over these layouts without modifying existing PyTorch code.

Finally, we report our experiences using this approach in practice. We demonstrate how torch.compile (Inductor) leverages these controls to automatically adapt layouts to the target device and transparently adjust computations. We discuss the resulting performance benefits, limitations, and lessons learned.

## Transcript

*1,999 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=0s)** Good afternoon. Can you hear me? Yeah. Um so, good afternoon. My name Olivier Tardieu and today I'm joined with my colleague uh Avery Blanchard and uh we're both from IBM Research and we want to talk about uh tensor layouts. So, why do we care about tensor layouts? Because they matter a lot to performance and what we want to discuss today that they matter a lot for performance, but a good tensor layout or better tensor layout actually depends a lot on the AI accelerators you're targeting. So, we're going to review that. We're going to look at how uh the PyTorch compiler Inductor today reasons about tensor layouts. You know, what's good about this, what's not so great about it, how we can do better, and how you can do better for your own accelerator in the future. So,

**[0:47](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=47s)** uh tensor layout matter a lot because I guess we've heard this this morning, right? This I think the sentence was uh AI inference is the largest workload in the history of mankind, right? So, if you believe that, you know, AI inference is really really important and uh decode performance is especially important and something that is often surprising to newcomers to the field is that decode performance is not really a compute a problem, it's really a data transfer problem, right? How quickly we can read and write KV cache or weights is actually what's going to dominate the performance and therefore maximizing the performance of the memory subsystem is essential to achieve good performance for inference. And the challenge with that is that memory subsystems in a modern AI accelerators are sophisticated, right? And so, there's a lot to consider to achieve performance

**[1:35](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=95s)** there and not lose performance, things like alignment, vector size, tile size, cache size, memory hierarchies, memory banks, etc., etc. If I take the very simple example of a matrix multiplication, I obviously want to multiply the rows of one tensor with the columns of another tensor. If I want to have sequential memory access, which typically is the fastest, that means I want the X tensors to be in row major format, whereas the Y tensor is in column major format. And indeed, at least in first-order approximation, this is what will give you the best performance on a GPU. But, other accelerators may prefer different things, and that's exactly what we want to talk about today. So, for instance, IBM's own accelerator, which is data flow accelerator, will want something different for optimal performance. So, how does uh torch compile inductor today reasons

**[2:23](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=143s)** about tensor layout and tensors? Well, the first thing, the great thing that it does is actually eliminates them. If I have something like A + B + C, inductor first task is to actually do fusion and realize that I don't need a tensor A + B, so I can eliminate it. I don't need to worry about the layout of tensor A + B. But, of course, that sometimes we need tensors to persist. We need to reuse the value. We need to accumulate and so on. And then the question comes up, what should be the layout of an intermediate tensor? At that point, inductor essentially consider stride a tensor, which is the most common type of tensors in PyTorch. I'm sure everybody in the room knows about stride tensors. It's essentially the idea that in addition to a size, I have a stride for a tensor that gives me two control points for that. I can reason about the order of dimensions, so row

**[3:12](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=192s)** major versus column major, like in the previous example. And I can also reason about um padding, which is really useful again for alignment consideration, vector sizes, and so on. So, the good news is inductor is going to do that for us. The bad news is it stops there. It stops there because uh if you like to have a fancier layout for your tensor, it doesn't know about it. And moreover, even within this realm of relatively simple tensor layouts, it's it's it's still going to be biased for GPUs because it grew uh among GPUs. So, it will think that a matrix multiplication out of the box is better done row major times column major. So, what if we want to do something different, right? And one very good example of that, that again I expect many people are familiar with, is a tiled tensor. What's a tiled tensor? A

**[4:01](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=241s)** tiled tensor layout, it's a layout it's a hierarchical layout where rather than filling an entire row of elements and then moving to the next row and so on, we actually just want to do one tile at a time. So, we fill a little bit of a row and then we move to the next row and so on. We file the tile and then we move to the next tile. Right? There are lots of good reasons to like these kind of tensors. One good reason, for instance, is that if I have, I can read a tile continuously; but if I want to read a transpose tile, I'm also going to have to, I'm also going to be able to do that with one or very few memory requests, which is going to give me great memory performance. So, did we invent a tile layout? Absolutely not, right? Is this talk really about tile layout? Not so much, right? This is

**[4:48](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=288s)** just an example of something that might be better for your accelerator and you would want to be able to consider in your in the compilation of your models. Okay, so going quickly here. If we want to do something like this, we need to augment the representation of tensor layouts in inductor, which is a size and a stride. Essentially, we complement that with a device size and a device stride. For instance, in this case saying that this 16 by 16 is really a four-dimensional tensor with size four times four times four times four and we need some way which is this stride map here to kind of explain the permutation of elements between the two representation. We had a talk in PyTorch Europe six months ago. You can see where you'll have more details for this. Now that we have this example, Avery is going to walk you how to how we can use

**[5:36](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=336s)** that in inductor to get better performance. >> So, as Olivier just mentioned, we extend inductor's view of a layout to couple the sizes and strides with a device size and stride as well as the stride map to map in between this. And through extending this, we're able to vary the device layout of the tensor independently independent of the PyTorch size and stride. In TorchSpire, which is our inductor backend for IBM Spire accelerator. This allows us to build device specific layout optimizations inside of Inductor without requiring changes in the source program. We make layouts a graph optimization problem implementing passes to optimize different aspects of the device layout that we have. As our device layout can express different tilings, we're able to set a

**[6:23](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=383s)** number of candidates for intermediates that we have in our graph. For graph inputs, we override the device copy to the copy to and from the device to realize these different device tensor layouts, which enables us to control or set tiling on the transfer from host to the device. Over the graph, we propagate all viable layouts for intermediate output tensors and considering these layouts, we take into account any constraints on the tiling or layout from the optimization from the operation and aim to select a tiling that would achieve the best performance once all of the constraints are satisfied. Each of these layouts have a cost. For example, if the layout requires a copy to achieve that layout on the device, then the cost for that would be the number of elements that have to be

**[7:11](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=431s)** reshuffled on the the device to achieve it. We then select the layout that minimizes the cost and we insert any copies to correct the on-device layouts for the tensors when needed. Here in this example, we're having the copy of graph input because we have three input tensors that have the same layouts. So, this is um tensors 1, 2, and 3 have the same tiling on the device while tensor 1 is on the device with a different tiling. The cheapest option here is for us to actually insert a copy to correct the the layout of tensor 0 changing its tiling from um STL0 to STL1. Here the device-aware layouts enable us to to minimize the data movement across operations.

**[7:58](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=478s)** And so, for Spire, choosing the correct tiling does have an impact even at the level of a single operation. Take for example, a matrix multiply with the the problem size m equals 52, uh k is 4k, and uh n is 2500. If we choose to tile two dimensions, splitting the innermost 1 by 64, uh this tiling allows us to take advantage of burst loads in the hardware and saturate off-chip memory bandwidth. When choosing this tiling, the tiling that works well with our hardware, we get a speed up of um 1.95 um over the untiled out-of-the-box PyTorch layout. And so in TorchWire we chose to couple Inductor's layout with uh device layout, which enabled us to implement um device-specific layout optimizations. Um

**[8:47](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=527s)** we explored other options when um doing this implementation, including replacing tensor strided altogether, um but we considered this to be too disruptive and with the coupling of device layout with sizes and strides, um we're able to achieve these optimizations without requiring changes to the source program. And so the question today is whether um other hardware would benefit from um extending Inductor's layouts to enable more layout optimizations across various hardware. Um you can visit our TorchWire repository or we're giving a talk in a a few minutes giving a more general overview of the Inductor back end that we built for IBM Spire. Um at 4:55. Any questions? Okay.

**[9:58](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=598s)** Um so when we're setting each of the layouts, we consider the uh the cost it would take to achieve that layouts or whether copy is required or not. Um and then >> It's a combination of things, right? So we have essentially a performance models for how the operations will perform with different kinds of layouts, which is based on some abstraction of the hardware and you know, in the case we've discussed today the the the bandwidth we will extract from the hardware depending on the patterns of loads and stores, right? And they are interleaving. And we combine that with as every explained earlier >> For instance, with when we sometimes it's beneficial to make a copy of a tensor as opposed to read it the wrong way multiple times, right? You pay an

**[10:46](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=646s)** upfront front cost as opposed to paying a repeated cost. So we also include this kind of modeling, which is again the time it takes to do a a relay out of the operation of a relay out of the data in memory. >> Okay, if I understand you correctly at, at the end of the day, this is, you

**[11:33](https://www.youtube.com/watch?v=ElVjHAZYQ94&t=693s)** know, every operation, if you want, in the graph will have an estimated performance based on the layouts and other considerations; and then we try to minimize the total score for the entire graph, right? Which, at the end of the day, gives you, in the case, let's say, of a decoder I was saying earlier, gives you the, you know, the the ITL estimates, right? So we minimize the ITL estimates considering all the possible layout candidates that we have and so on. >> Sure. >> I think we're out of time. So, thank you very much.
