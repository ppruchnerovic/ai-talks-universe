---
id: _m6nJPdty1k
title: "Keeping GPUs Busy: High-Speed Storage for PyTorch via fsspec - Ankita Luthra & Trinadh Kotturu"
slug: keeping-gpus-busy-high-speed-storage-for-pytorch-via-fsspec
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference NA 2026"
year: 2026
speakers: ["Ankita Luthra", "Trinadh Kotturu"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-11-12T15:41:29Z
video_id: _m6nJPdty1k
url: https://www.youtube.com/watch?v=_m6nJPdty1k
youtube_url: https://www.youtube.com/watch?v=_m6nJPdty1k
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Keeping GPUs Busy: High-Speed Storage for PyTorch via fsspec - Ankita Luthra & Trinadh Kotturu

**Ankita Luthra, Trinadh Kotturu**

`PyTorch Conference` · `PyTorch Conference NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=_m6nJPdty1k) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Keeping GPUs Busy: High-Speed Storage for PyTorch via fsspec - Ankita Luthra & Trinadh Kotturu

As PyTorch models scale to billions of parameters, the bottleneck has quietly shifted from compute to storage. Modern GPU clusters often sit idle, "starving" for data while waiting on legacy REST-based protocols. This talk introduces Rapid Storage: a fundamental architectural shift bringing Google’s Colossus stateful protocol (that powers many Google’s products) to PyTorch via fsspec , a common Pythonic file interface used by many frameworks within PyTorch ecosystem.
By bypassing REST APIs entirely via persistent gRPC streams to the storage layer, we significantly reduced PyTorch Lightning training and checkpointing times. In this talk, we also dive into how Rapid achieves 1ms random read/write latency, 20x faster data access, and a massive 6 TB/s of aggregate throughput with 10x lower tail latency for random I/O that often stall distributed training jobs.
Beyond raw speed, we will deconstruct the integration with gcsfs and the broader fsspec ecosystem. This ensures that high-performance I/O is available across the entire data stack including Dask, Ray, HF Datasets and vLLM etc. Join us to learn how to stop wasting GPU cycles and achieve linear scaling in the cloud.

## Transcript

*1,795 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=_m6nJPdty1k&t=0s)** Hello everyone. It's good to see this audience and it's great to see the amount of innovation happening on the PyTorch ecosystem. So, we want to ensure that the amount of innovation that you see today is actually translating into the real world usage and then you're not paying what we call a storage tax. So, myself Srinath and I'm joined with Ankita. We are from Google Cloud Storage team and we are going to talk about how you can take advantage of uh high performance storage in order to boost your accelerator performance. And when we started thinking about how we can provide the best storage experience for your accelerators, we want to ensure that we do the optimizations end to end starting with the frameworks, clients, data formats,

**[0:48](https://www.youtube.com/watch?v=_m6nJPdty1k&t=48s)** and then the object storage. And you're not paying storage tax where a GPU is sitting idle or an accelerator is sitting idle for reading the data or writing the data. So, we start with our client interface, which is GCSF. So, GCSF is a FS spec implementation for GCS storage and we work with FS spec maintainer Martin in order to improve the GCSF experience for the customers. When we started thinking about how we can provide the best possible storage system for the AML workloads, we started thinking about how do we integrate Rapid Storage, which is the high performance object storage from Google, into GCSF. So, what is Rapid Storage? Rapid Storage is the the AML optimized storage platform

**[1:38](https://www.youtube.com/watch?v=_m6nJPdty1k&t=98s)** from Google and it provides 15 TBPS of a throughput. Please note it's capital B and it provides 20 million QPS at sub-millisecond latency. And if you've ever worked with object storage, you know that typically object storage is not known for its performance for random reads, but then random Rapid Storage is optimized for random reads as well. And by integrating rapid storage into GCSFS, we're able to see 12x faster sequential reads, 3x faster writes, and then as I mentioned, like we are able to see 9x faster random reads with the GCSFS. One of the things that when we started thinking about GCSFS and its Pythonic file interface system is the GIL contention because if you work with the Pythonic file systems, you probably know about the GIL

**[2:26](https://www.youtube.com/watch?v=_m6nJPdty1k&t=146s)** contention. So, we wanted to ensure that like the when you are running things, the system is not bottlenecked because of the GIL contention and you're able to saturate the neck because saturation of the neck is the ultimate goal that you can get for a single node performance. So we when we started, we started with standard bucket and it took 96 process in order to saturate the neck. But as we started integrating rapid storage and then we brought in something called adaptive prefetcher. What adaptive prefetcher does is it builds on years of experience for Linux kernel. It adapts to your read size. So, when your read size goes up, it goes and gets pre fetches additional data and when it becomes random, it drops the prefetch so that egress is not getting wasted. So, by combining rapid storage and

**[3:14](https://www.youtube.com/watch?v=_m6nJPdty1k&t=194s)** adaptive prefetcher that we implemented in GCSFS, we are able to saturate the neck with just 16 process, which is a 6x improvement in overall uh process efficiency. And if you think that you need to make a lot of changes in order to get this configuration, don't worry about it because all it takes is just a bucket name change in your existing code. Once we optimize the client, the other thing that we started looking at is what are the setup recommendations we can give for the data formats. So, we picked up web data set and what we see is like a straight-away integration of rapid storage is able to give you 2.5x throughput increase. And when you have the client-side buffering of 8 to 32 MB, you're able to get performance up to 4x. And when you go from default shard size of around 5 MB to 200 MB, you're are to increase your throughput by 5x.

**[4:04](https://www.youtube.com/watch?v=_m6nJPdty1k&t=244s)** So, what we have seen is like we have optimized the client, we have optimized the data formats. To talk about what things we have done in the frameworks in order to ensure that like your storage systems are running efficiently for your accelerators, I'm going to hand it out to Ankita. >> Okay. Thanks, Renant. Hope everybody can hear me okay. So, now let's talk about how we can accelerate model training and model checkpointing with improving optimizing with improving data access in the upstream frameworks. So, let's start with data loading. So, when we started testing with hugging face data set, we found out that when shuffling was enabled, execution time was almost 6x 6x more. So, we were seeing almost 66 seconds compared to 11 seconds when there was no shuffling.

**[4:52](https://www.youtube.com/watch?v=_m6nJPdty1k&t=292s)** Also, we found out also we found out that it was also not scaling when we increased the concurrency. Since Rapid Bucket and GCS was providing bytes much faster, so where was the bottleneck? So, to identify the bottleneck, we dig into different layers and we found out there were two inefficiencies. First, there was first there were only the shuffling was happening multiple times for one for each row at one time, which means shuffling was repeating for each row. So, for each row we had to shuffle again and again. This is where CPU was spending most of its time. And this is where GIL contention was also happening. Second, we found out that hugging face data sets also maintain something called state dictionary to know how far it has

**[5:41](https://www.youtube.com/watch?v=_m6nJPdty1k&t=341s)** iterated and keeps it as a marker dictionary. And to do this, it and to share it across the different layers, it was using deep copy. So, these were the two inefficiencies which we found out. So, to fix these two inefficiencies, what we did was we changed the shuffling from per row to batch size and this batch was configurable. The batch was based on buffer size, as well as input charts. And second, we replaced the deep copy with a custom fast copy. So, this custom fast copy was very useful because most of the internal states were in form of smaller smaller data sizes, and we were able to fix it with fast copy. So, now we reduced the CPU time, and based on this, we were able to increase the sample throughput by up to 7.5x. Uh, we

**[6:30](https://www.youtube.com/watch?v=_m6nJPdty1k&t=390s)** all this also decreased the mean epoch time from 260 seconds to 36 seconds. A little flex here. The improvement was so impressive that we got a tweet from Hugging Face maintainer, Quentin. Thanks, Quentin, for this publicity. Uh, next, continuing on data loading, let's talk about Ray data. So, in our experiments, we saw when we migrated our workloads to Rapid buckets, we were seeing almost 2.5x improvement. All of this was attributed to GRPC fast streaming. Uh, next, the adaptive prefetching we just talked about in previous slide. With that, we were able to see almost 4x speed up. This was because CPU was processing at one time, and on parallelly, we were prefetching the next set of data. So, with this, we were able to achieve almost 4x

**[7:18](https://www.youtube.com/watch?v=_m6nJPdty1k&t=438s)** improvement. Plus, when we saw when we were using GCSFS as the data access layer instead of native data access layer of Ray data, we saw much much near linear scaling. We were able to achieve almost 4 GBPS with 32 workers. Uh, next, let's move from data loading to checkpointing. So, now when we were testing with PyTorch Lightning, which is a wrapper framework on top of PyTorch, we found out that checkpoint writes were stalled at 20 MBPS only. Uh, we were it was taking almost 40 minutes to write almost 48 GB 48 GB of checkpoints. This was very slow performance, and we know GCS and Rapid buckets are capable of much higher write throughput. Again, we dug into different layers to find out

**[8:06](https://www.youtube.com/watch?v=_m6nJPdty1k&t=486s)** where the bottleneck was and we found out that there was some redundant copying happening in memory. There was a inefficient integration between data access layer and PyTorch lightning. So, the fix for for this was to move to another algorithm which is pipe offered by GCISFS. We improved this inefficiency by integrating the correct API which was much better fit to handle the higher higher checkpoint loads and we saw that with zero copy memory view slicing, the data was streamed directly to cloud storage. And with rapid bucket integration, this streaming was using direct path GRPC and we were able to reduce the checkpoint time by almost 95%. So, from 47 minutes, now the checkpoint rate happened in around 2.5 minutes. So, think about how

**[8:54](https://www.youtube.com/watch?v=_m6nJPdty1k&t=534s)** fast data how fast data was written keeping your GPUs giving your GPUs more time. We also did bunch of more improvements in PyTorch lightning including including supporting неопределенный on top of cloud storage. We also did a bunch of observability fixes. You can read all about it in official PyTorch lightning block. With this, we can conclude that optimizing the data access layers of different ML frameworks using a efficient client and following the best practices for data set, you can improve your data access across different layers. And when you improve the data access, your GPUs get data very easily and your GPUs are utilized better. They are not waiting for the data because if

**[9:43](https://www.youtube.com/watch?v=_m6nJPdty1k&t=583s)** the GPU is waiting for data, that is just sitting there and GPU is not a very cheap resource. You You just don't want it to sit idle. Now, just to close, I want to talk about agentic systems and new hardware optionality. So, let's talk about the agent first. So, our talk about high-speed storage is not complete if we don't talk about agentic systems. So, an agent needs a simple file interface. It does not need any additional operational overhead or mounts. So, to cater to that, we will be integrating GCSFS and FSSpec into Agentic frameworks, starting with ADK. Uh if you are a Agentic framework maintainer, please reach out to us for any collaboration and and we would love to meet. Next, let's talk about TPUs. Uh with TPU with Torch TPU, PyTorch

**[10:34](https://www.youtube.com/watch?v=_m6nJPdty1k&t=634s)** users now have a real hardware optionality to run their ML workloads. And all of the improvements we talked about are also available with Torch TPU. So, please feel free to run your workloads using GCS and Torch TPU. We will be publishing more guidance on these two soon. And that's it from our side. Thank you for attending this session.
