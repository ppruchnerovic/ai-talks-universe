---
id: noevEaH5PUQ
title: "Rethinking Model Loading: safetensors, Portability, and IBM Spyre - Takeshi Yoshimura, IBM Research"
slug: rethinking-model-loading-safetensors-portability-and-ibm
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Day Japan 2026"
year: 2026
speakers: ["Takeshi Yoshimura"]
channel: "PyTorch Foundation"
duration_min: 22
published_at: 2026-12-14T00:14:40Z
video_id: noevEaH5PUQ
url: https://www.youtube.com/watch?v=noevEaH5PUQ
youtube_url: https://www.youtube.com/watch?v=noevEaH5PUQ
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Rethinking Model Loading: safetensors, Portability, and IBM Spyre - Takeshi Yoshimura, IBM Research

**Takeshi Yoshimura**

`PyTorch Conference` · `PyTorch Day Japan 2026` · `2026` · `22 min`

[Watch the recording](https://www.youtube.com/watch?v=noevEaH5PUQ) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Rethinking Model Loading: safetensors, Portability, and IBM Spyre - Takeshi Yoshimura, Research scientist, IBM Research

safetensors is widely used to distribute model checkpoints, especially through Hugging Face. fastsafetensors is a high-performance loader that reduces loading overhead through optimized file access and device transfers. The speaker is a maintainer of fastsafetensors, which is integrated with PyTorch systems including vLLM and SGLang.

Portable checkpoints do not always match the tensor formats accelerators need. Loading may require data-type and memory-layout conversions in addition to I/O and transfers, and these conversions can remain a bottleneck even after I/O is optimized.

Using IBM Spyre as a case study, this talk presents extensions to fastsafetensors. Converted weights are written directly into output files in parallel across shards, reducing intermediate copies. Later loads reuse cached weights when the source weights, conversion settings, and environment remain compatible.

We discuss cache validation, creation cost, storage overhead, and the boundary between generic file handling and device-specific conversion. Attendees will learn how to preserve portable model distribution while efficiently preparing tensors for accelerator execution.

## Transcript

*2,682 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=noevEaH5PUQ&t=0s)** Okay, let's start. Uh thank you for introducing me. Uh I'm Takeshi Shimura uh from IBM Research Tokyo. Uh today, I'm going to talk about uh our development status of a new feature uh for model loading with safe tensors with IBM Spire. So, this is a typical startup log of the BLLM. When when you I I believe many of you here uh have experience of running the BLLM. And we often see this kind of logs. And this is for IBM Spire, so we see the colorful log log for the Spire inference here. But rest of that, uh it's it looks very similar to what we have with the

**[0:48](https://www.youtube.com/watch?v=noevEaH5PUQ&t=48s)** GPU. Actually, the today's topic is the bottom line. Maybe you you don't see very well with this screen, but uh it's it says the uh uh reloading the safe tensors shard. And I believe that everyone uh uh having experience of BLLM uh know uh that this is very critical for every BLLM model serving. And as I introduced, uh I'm the author of the first safe tensors. And let me introduce briefly about that uh at the beginning. And this is a Python library uh for high performance safe tensors uh load for serving systems like uh BLLM.

**[1:41](https://www.youtube.com/watch?v=noevEaH5PUQ&t=101s)** And you can easily install that from the pip install or probably you can just try a BLLM serve with the uh option for the load format first safe tensors. And then you you you will see the nice uh load time uh with that function uh new library. And this figure shows the result with the uh DGX Spark uh although it's uh Nvidia GPUs, but anyway, this was the result at the time of the last August. And at that time, we saw the very nice performance improvement with the first safe tensors on various kinds of models.

**[2:32](https://www.youtube.com/watch?v=noevEaH5PUQ&t=152s)** But now we of course the this field is very rapidly evolving and we see the uh performance difference is not a big uh difference compared to before, what we had before uh because of the new features of the safe tensors and also the instant tensor, which is another new library for first safe tensors load. So this is actually, to be honest, I'm very happy to see this situation uh right now. But uh of course the question is what is the next? And what is what about other AI accelerators like uh with the safe tensors loading process. So this is the motivation behind today

**[3:22](https://www.youtube.com/watch?v=noevEaH5PUQ&t=202s)** today's talk. So let's get back to the uh safe tensors. Uh this is the today's topic. And uh I believe everyone uh many of you here already know the safe tensors, but uh and also you you you may have a experience of the downloading the uh models from hugging face storage. But it's widely used uh for publishing models in the cloud storage and you can download that for uh before running the model on any kinds of devices. And one of the biggest of this popularity is in my understanding, it's nice uh format, file format uh in my opinion.

**[4:12](https://www.youtube.com/watch?v=noevEaH5PUQ&t=252s)** But anyway, it's very simple and efficient file format for checkpoints. And as you can see uh as you can see uh in this slide in the right side, uh the safety tensor file have uh this kind of structure. And it has a two two region, header and the data region or body region. In the header region, uh you can easily pass what we have in the data region. So it has a D type and shape for each tensor and you can easily look up the name look up the tensor by name or key and directly read the data region uh from this metadata information. So that's why we see uh uh this is very

**[5:06](https://www.youtube.com/watch?v=noevEaH5PUQ&t=306s)** uh simple and efficient file format. But of course, the next question is uh what about using this with the IBM Spire or other kinds of AI accelerators? And as you can see here, uh in the GPU world, uh it's quite simple. We we just download the uh published models from Hugging Face to the local storage and load them from local storage to the GPU memory and start execution. Uh that's it. But uh things not the case for the AI accelerators like uh IBM Spire because there are a gap between the published representation and

**[5:54](https://www.youtube.com/watch?v=noevEaH5PUQ&t=354s)** executable representations. So specifically speaking, we need to do the conversion of the each tensor Because Spire requires to uh have a specific form of type and layout for executed tensors. For example, uh we need to make sure that every tensor has a uh Spire supported D type like a D float 16, which is a slightly different uh format from the IEEE 16. But of course the uh safe tensor publish safe tensors files have IEEE FP 16. So we need to do the conversion for the uh different data representation.

**[6:45](https://www.youtube.com/watch?v=noevEaH5PUQ&t=405s)** And another thing is that we also have a requirement for the uh stick. Uh stick means uh currently Spire requires to have a 128 byte unit for DMA and computation in my understanding. So anyway, we need to do some padding uh if we have a different uh not aligned size of the tensors in the safe tensors files. So that's why we need to do some uh layout changes and conversion. So in that sense, I think I believe the publish safe tensors files are not portable for IBM Spire. And we of course need a conversion and

**[7:33](https://www.youtube.com/watch?v=noevEaH5PUQ&t=453s)** as a result, we see the uh a little bit slower startup with the IBM Spire or additional resource requirements for conversion or redundant computation for every single machine of the or every single Spire user all of the world. So I want to remove this problem from the safe tensors. The the simplest solution should be Spire native safe tensors files. So we have our GPU portable ones in the hugging face, then what about converting that and parking them into the another safe tensor files as a for the Spire native ones? Yeah, I think that's very promising uh because if we had public published version of the Spire

**[8:23](https://www.youtube.com/watch?v=noevEaH5PUQ&t=503s)** native safe tensors, then users can just simply use that for their Spire machine. Yeah, to me this sounds like uh multi-platform docker images. So if we run different kinds of architecture of machines, then users do not have to recompile, rebuild for for the same target docker image on a different uh CPU architecture. The kind of uh feature become possible if we have uh this kind of Spire native safe tensors files. Or probably we can just have a casting system uh that have uh that that preserves the conversion results in a

**[9:11](https://www.youtube.com/watch?v=noevEaH5PUQ&t=551s)** single machine. So in that case, users can just avoid the second time or third time or later uh without conversion, they can just load the converted results while while preserving the uh nice optimized safe tensors digitalization uh library like first safe tensors or uh new new feature of the safe tensors uh But problem is the uh safe tensor specification seems not have that kind of customization. Uh especially for the D type and memory layout. So as far as I understand, uh they uh they assume the layout should must be

**[10:03](https://www.youtube.com/watch?v=noevEaH5PUQ&t=603s)** the C measure or GPU kind of uh layout for the tensor with the type with the uh defined uh defined ones. So they don't they don't of course support uh DL float 16 specific to specific to IBM Spire. So even if we prepare a safe tensor specific to IBM Spire, the loaders do not know the safe tensors came from the uh IBM Spire conversion or uh GPU GPU native one. And also uh and sorry, uh so even if we have of course we we another choice, another

**[10:52](https://www.youtube.com/watch?v=noevEaH5PUQ&t=652s)** option is to have a customized uh yet another safe tensors or maybe safe tensors variant or safe tensors version two with a customized scheme. Maybe that's possible, but actually that should be kind of reinventing another wheel kind of stuff, right? So actually I don't want to mess up existing beautiful safe tensors format and I want to reuse existing safe tensors uh loader. So there's a kind of dilemma here. So we want to extend safe tensor specification, but we want to reuse it and keep the portability of the safe tensors.

**[11:39](https://www.youtube.com/watch?v=noevEaH5PUQ&t=699s)** This I think this is the kind of classical uh headache in the computer science, but anyway, the my answer for this problem or dilemma is to just to reuse existing field in the safe tensors files. Actually, maybe uh I I don't know many of you here know this feature, but the safe tensors already have a metadata uh field in in in in their file format uh just for the key value set. But as far as I know, most of the models do not utilize this field for storing the this kind of extended information. So given given this idea, uh we can just

**[12:31](https://www.youtube.com/watch?v=noevEaH5PUQ&t=751s)** store the converted results within the data buffer in the right figure. And then keep the logic uh sorry, keep the physical physical bytes and offsets uh as usual in the metadata region in the header. Uh you can see the U8 D type and shape with a 8,000 8 kilo. But this should be the size of the buffer, original buffer of the uh uh tensor in the safe tensors. But in the extended field, uh we can just store the logical information in the metadata field. So in this case, we just copy the original safe tensors uh tensor information to

**[13:21](https://www.youtube.com/watch?v=noevEaH5PUQ&t=801s)** the metadata field, but uh this is very important to reconstruct the real tensor uh metadata at at the resume resume time. So loaders can recognize uh the real layered within the uh data data region and as a result, we can safely reconstruct the device native tensors with this format. So I I believe this enables to other extended layer uh to pass the device native info with portability. Because uh existing loaders actually don't know about the metadata uh

**[14:10](https://www.youtube.com/watch?v=noevEaH5PUQ&t=850s)** extension, but still they can they can recognize or read uh U8 tensors in uh as usual. But if you have a extended loaders, then they can pass the extended metadata field and recapture device uh device native tensors from metadata. And some minor cases, uh we need to have a uh CPU tensors even if uh most of the tensors are in the device side. So in that case, we can still reuse the existing original safe tensors format and we uh we we just use uh the tensors in the CPU as usual like a uh F16 or something.

**[15:03](https://www.youtube.com/watch?v=noevEaH5PUQ&t=903s)** So of course, I'm the author of the first safe tensor, so I I'm uh I'm prototyping this idea in the first safe tensors repository. But yeah, to be honest, uh the development is still ongoing and the URL is is a working progress PR. So if you are get interested in, please see this uh draft PR. But uh shortly speaking, uh actually, to be honest, this this PR is a bit too big. Uh there's a so many changes around uh of course, it it it contains the core changes around the extended metadata pass, but also it requires to change the transport layer for uh Spire specific one to drive the DMA between the storage

**[15:53](https://www.youtube.com/watch?v=noevEaH5PUQ&t=953s)** and the Spire memory. And also I I noticed that uh I needed to add some low-level APIs for converting or copying host host side buffers uh in the torch Spire or torch uh Spire runtime side. And this PR really depends on this very specific uh APIs. So I I would like to remove this dependency, but I I don't know if it's possible or not currently to be honest. [snorts] And also this big PR uh contain the helper utilities to reuse the first safe tensors optimization like a parallel loader and writer on on top of Spire

**[16:42](https://www.youtube.com/watch?v=noevEaH5PUQ&t=1002s)** copia. So then the user can uh reuse this functionality to make [clears throat] the cache cache for the converted results easily. So the primary user of course is the BLLM and the plugin for the Spire. So the Spire inference repository is the primary user uh currently. Actually, I also needed to change the Spire native model loader uh to to add the Spire native model loader uh to use the Spire checkpoint right and the checkpoint read. But anyway, the very very high level view, uh we need to add the two two different phases for the model loading

**[17:31](https://www.youtube.com/watch?v=noevEaH5PUQ&t=1051s)** through for the Spire inference with this change. Uh in the prepare phase, we need to do of course conversion and writing the uh converted models to safe tensors files. And also uh I noticed that we we need to publish the cache manifest to make sure the runtime uh runtime environment is much to the generated uh tensors in a safe tensors files. And the second phase is a very simple but a little bit uh different from what what I imagined uh before, but we still need some uh exceptional cases for CPU tensors. So we need to keep some some of the sensors to be CPU side. Uh to be honest

**[18:22](https://www.youtube.com/watch?v=noevEaH5PUQ&t=1102s)** I I'm also learning why why this is required uh especially for KV scaling and rope rope shape relevant uh relevant optimization needs the CPU side tensor, so the API still need to keep some tensors on the CPU side. But most of the tensors can be device native, so we can directly copy uh file uh tensors in a file to the Spire device memory. So this is our early result with the NVMe SSD and I'm very happy to see the nice performance with the native load uh on the right side on the every models. But I believe this is not optimized well uh because I used a a stripe to NVMe SSD, so it should be less than 10

**[19:12](https://www.youtube.com/watch?v=noevEaH5PUQ&t=1152s)** minutes uh sorry, 10 seconds uh even for Gemma uh 31 billion because it's only have a 61 gigabyte for file sizes, so theoretically it should be less than 10 or 5 seconds. And also my I still have a concerned about the prepare time. Uh it still some take some time for the around the 30 seconds just for conversion and saving. But I believe I need some extra work for optimization around the pipelining with the converging and the file saving. But yeah, still ongoing work. And this is a future future direction, but uh if you have this kind of safe tensor specification extension, then

**[20:03](https://www.youtube.com/watch?v=noevEaH5PUQ&t=1203s)** obviously we can have a multi-device checkpoints like we have a Docker multi-platform Dockers. But there's I I believe there are so many things to do uh even if we have such kind of specification. But anyway, if you have the manifest or some of uh runtime information distribution, then the users can selectively download files for target devices like we we do in the GPUs. Okay, this is a summary. Uh actually this is just my idea, uh my very early idea of the SafeTensor extension, so this is just the first step. I would like to uh take more time to do more work on the design revision or

**[20:52](https://www.youtube.com/watch?v=noevEaH5PUQ&t=1252s)** optimization or testing on the bigger models. And of course, I I I would like to lift up this feature to original SafeTensors as a new RFC or something, but this should be after uh finishing my work for the uh making sure this implementation. And also another big question is how about other AI accelerators, but uh to be honest, I don't have any good answers right now, but I I'm also curious about what's going on with the such new AI accelerators. Anyway, uh this is all of my talk. Thank you for listening. [applause]
