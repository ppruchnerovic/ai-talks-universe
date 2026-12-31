---
id: dP_BeVgmJd8
title: "Scaling Multimodal Data Curation with SGLang and KubeRay at Hark | Kai-Hsun Chen, Cindy Zhang"
slug: scaling-multimodal-data-curation-with-sglang-and-kuberay-at
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 10
published_at: 2026-12-10T22:38:45Z
video_id: dP_BeVgmJd8
url: https://www.youtube.com/watch?v=dP_BeVgmJd8
youtube_url: https://www.youtube.com/watch?v=dP_BeVgmJd8
tags: []
topics: ["Inference, serving & GPU infra", "Multimodal, vision, speech & robotics", "Training, fine-tuning & model building"]
transcript: true
---

# Scaling Multimodal Data Curation with SGLang and KubeRay at Hark | Kai-Hsun Chen, Cindy Zhang

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=dP_BeVgmJd8) · [Conference site](https://www.lmsys.org/)

## Description

How does Hark turn raw recordings, documents, and text into training data without leaving GPUs idle while a new replica starts? Kai-Hsun Chen and Cindy Zhang trace a request through Ray Serve, KubeRay, and the cluster scheduler. They show which parts of a cold start can be shortened by changing how images are unpacked, how weights reach the first GPU, and how later replicas reuse them. Examples include speech training data, embedding-based selection, and OCR for documents.

Chapters
00:00 Multimodal data curation at Hark
01:24 Coordinating a pipeline or calling a model endpoint
02:56 Scaling replicas across Kubernetes clusters
04:40 Where container image loading spends its time
05:56 Loading model weights into first and subsequent replicas
08:32 Speech, embeddings, and document OCR in production

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*1,596 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=6s)** HARK. >> And I'm Cindy. I also work on infrastructure at HARK. >> Uh today we will talk about how we scale uh multi-modal data creation uh using Ray and Kubernetes. Yeah. Uh HARK is building computer use agents. Uh our workflow uh is uh covered end-to-end model life cycle uh including the data processing, training, evaluation, and inference. Uh across all the modality uh such as text, audio, and vision. Uh we also run a gentle workflow to power our computer use agents. Uh for multi-modal data curation, uh traditional data processing uh is often not enough. Uh we also need like run like a model inference to turn the unstructured

**[0:55](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=55s)** inputs uh into the training data. Uh for example, we use OCR uh to extract text from the image and documents, uh ASR to generate transcript from audio, uh and embedding models to cover convert the text into the uh embedding for better retrieval and semantic dedupe. Uh so model inference is an essential part of our data processing workflows. Uh let's look at the two pattern we use to support these workflows. Uh the first pattern is a coordinated pipeline uh that uh a single execution plan to match both CPU and GPU stage. Uh and take the video data processing as an example. Uh it typically start with CPU and the memory intensive stage uh such as the video decoding and resizing. Uh

**[1:44](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=104s)** next, uh typically it need to run like a model inference on GPU for something like the scoring and uh captioning. Uh with Ray Data, we can offload the CPU intensive stage uh to the dedicated CPU node and it support the streaming from CPU node to GPU node. Uh so that GPU can focus on the inference and maximize the GPU utilization. Uh and the second pattern is that we provide a model endpoint and our clients can send a request to the endpoint. Uh and I think the good thing for this one is like it has a clear boundary uh between the user code and the infrastructure. So user can focus on their applications uh instead of handling the model serving infrastructure. Uh yeah, here is how we implement the

**[2:34](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=154s)** model serving structure at Hark. Yeah, we use Ray Serve as our architecture layer for API routing and the replica auto scaling. And the KubeRay has a CRD called RayService provides a feature such as the high availability, uh pod auto scaling and the zero downtime upgrades. Uh auto scaling is the most important feature for GPU resource management at Hark. Uh all of our jobs uh are auto scale enable or referral. Uh including like the workflow beyond the model inference. Uh so uh let's see how like auto scaling works with the RayService, our model serving infrastructure. Uh first, incoming traffic increase, the RayServe LM will scale up and uh scale out more serving replicas. Uh and if the

**[3:22](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=202s)** replica doesn't have enough like the Ray node to schedule, uh then the Ray auto scaler will will change the Ray cluster replica and the KubeRay then will uh create more Kubernetes pods on the Kubernetes. And after KubeRay creates the new worker pod, uh they are they are initially scheduling gated by the Multi-Queue, our multi-cluster Kubernetes scheduler. And the Multi-Queue on the control plane Kubernetes cluster will detect the resize and it will see like is there any like the quota available and it will do the quota admission and then uh and then and then the pod will get scheduled later. So uh every GPU comes to work the quota. So we can track like the how each GPU is allocated and what it is used

**[4:12](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=252s)** for. Uh and I think the next is that uh Cindy will talk about how we make uh this auto scaling more usable uh by optimizing the startup time. >> Um so when traffic increases and we want to auto scale up, uh we generally want to make sure that newly added replicas are ready to serve as soon as possible. The first part of the startup process is uh pulling the Docker image. Uh so ours was about 8 gigabytes and pulling it took about 2 minutes initially. Um this is made up of resolving the image, downloading the layers and unpacking all 24 layers. Um downloading and unpacking is overlapped, so the

**[4:59](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=299s)** end-to-end latency is not directly added together, but you can see that unpacking is the main bottleneck. So we focused on optimizing the image unpack performance. Uh switching from Gzip to ZSTD was the first thing we tried, which reduced latency more than 2X uh down to 48 seconds. Uh we then turned on parallel unpack, which is a feature that was only recently added in Container D 2.2, uh which brought it down to only 10 seconds. Uh so that solved a lot of the latency issues on the unpack side. On the download side, we knew that it wasn't really a bottleneck, but we still did some small optimizations like increase concurrency and uh ZSTD uh results in a slightly smaller image, so that also

**[5:48](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=348s)** helped with download. Um in the end, this reduced our cold pull time from 2 minutes down to 12 seconds. The next thing that we need to do during model startup is uh move the model weights from uh storage to GPU memory. Uh so we store our checkpoint on NFS. Uh the default loader that we tried out in SG Lang uh goes through the page cache, which incurs a lot of page faults and also puts a lot of uh pressure on the CPU because it does uh copying and slicing through CPU before copying to the GPU. Um so this end-to-end took more than 4 minutes to load our weights from NFS to GPU memory. We then tried out Instant Tensor, which dropped the latency down to only 35 seconds.

**[6:37](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=397s)** Uh Instant Tensor is an open source project that was recently integrated into SG Lang and it streams bytes through a pinned buffer on uh CPU uh and then pretty much directly into GPU memory from there. And then it does uh the more complicated things like gathering and slicing uh over NVLink, which is very fast. Um so since the weight transfer is basically pipelined uh with the weights being downloaded from NFS, the final number here is basically bottlenecked by the network speed of uh downloading weights from NFS. Once the first replica is ready in our service, uh there's already a copy of the checkpoint weights stored in GPU memory uh on our cluster. So when the same service scales out to two or three or more replicas, we can actually use

**[7:25](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=445s)** GPU to GPU RDMA uh to load these weights directly from that first replica instead of having to re-download them from network storage. And we did this with Model Express uh from Dynamo. So you can see that the first replica of our service uh loads in 35 seconds, uh but from then it only takes 6 seconds to load more, uh which improves our scale out speed by a lot. And finally, the last step usually uh of model startup is just in time uh kernel compilation, kernel auto tuning and CUDA graph capture. For a specific model on a specific configuration, it's pretty standard to cache all of this uh at build time instead of re-running everything at runtime. Uh so we we utilize cache um for uh kernels and auto

**[8:18](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=498s)** tuning uh which cut almost or more than 20 minutes uh during model startup and got our end-to-end uh startup time down to less than 4 minutes. Next, I'll connect some of the work that we've been doing uh to our internal use cases. So we have speech training uh which uh we use to turn uh text prompts into audio prompts. We use embedding models to select and curate our text data and we use OCR models to turn document images into text data. So the first use case is uh we have a lot of training samples with text prompt and text answer, but we want to use uh the same data to train our voice model. So we use a uh text to speech model that's served on our Ray service

**[9:07](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=547s)** infrastructure uh to convert the original text prompt into a uh audio prompt and then we keep the original text answer and then we use that same data to train our voice models. Um this allows us to uh basically transform text in text out to speech and text out data for our voice models. The second use case is we want to carefully curate uh what data we actually want to include in our training mixes. Uh so our data team sends documents to a shared embedding endpoint which is then used in uh first to produce classification signals um that help us select data for our training mixes. And the other is semantic deduplication uh basically pruning out uh data that is very identical to each other but not um or not identical but very similar to

**[9:56](https://www.youtube.com/watch?v=dP_BeVgmJd8&t=596s)** each other and we prune those from our training mixes. And lastly, we have a lot of document data that's uh in the form of scanned pages or images. So we use OCR models serve on Ray services to recover the text data from images. And then that data is also eventually fed into our cleaning and curation pipeline. And that
