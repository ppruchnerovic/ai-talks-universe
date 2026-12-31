---
id: pCQyYEG9dQo
title: "Lightning Talk: From Hugging Face To Handheld: Scaling LLM Deployment W... Cormac Brick & Weiyi Wang"
slug: lightning-talk-from-hugging-face-to-handheld-scaling-llm
conference: pytorch-conference
conference_name: "PyTorch Conference"
category: "Practitioner AI conferences"
edition: "PyTorch Conference Europe 2026"
year: 2026
speakers: []
channel: "PyTorch Foundation"
duration_min: 13
published_at: 2026-04-20T20:21:45Z
video_id: pCQyYEG9dQo
url: https://www.youtube.com/watch?v=pCQyYEG9dQo
youtube_url: https://www.youtube.com/watch?v=pCQyYEG9dQo
tags: []
topics: ["Coding assistants & agents", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Lightning Talk: From Hugging Face To Handheld: Scaling LLM Deployment W... Cormac Brick & Weiyi Wang

**Speaker not identified**

`PyTorch Conference` · `PyTorch Conference Europe 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=pCQyYEG9dQo) · [Conference site](https://events.linuxfoundation.org/pytorch-conference-north-america/)

## Description

Lightning Talk: From Hugging Face To Handheld: Scaling LLM Deployment With LiteRT Generative API - Cormac Brick & Weiyi Wang, Google

This session will demonstrate the E2E journey of bringing custom PyTorch-based Open Source LLMs on cross platform devices using LiteRT. We will show developers how to take a custom Hugging Face Transformers checkpoint and convert them for on-device execution, including:
-Taking the Pytorch model from conversion to deployment.
-Automated Optimization: How LiteRT performs automated patching of performance-critical components, including architecture-specific rewrites for PyTorch models.

-Seamless Fine-Tuning Integration: How to move from an Unsloth fine-tuning session to a TorchAO-quantized model and LiteRT export without leaving your script.

-The "0-Day" Enablement Strategy: Well-known architectures are supported out-of-the-box. We’ll share how we enabled the QWEN0.6 (or Liquid AI) model in just 20 minutes.

-Interactive Validation: Run inference on the exported model directly in the Terminal or Colab to verify numerical correctness before deploying to device.
This workflow shows a smooth fine-tune-to-deployment story where everything stays within the original PyTorch/Hugging Face ecosystem. Viewers can "vibe code" along using Gemini CLI or other coding agents.

## Transcript

*1,763 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=0s)** Hope everyone have a good lunch and get a good weather. I hope everyone is not going to get asleep, so I decide to move the demo earlier. Okay, but first, what's the topic? Getting the hugging face transformer like language models to your hand-held to the edge devices. With LART, that's the that's the main thing. But let's go through go straight through to demo. So, on this one like you can download like a LART nightly package and what it command do is like it takes the the Queen 3 0.6 billion parameter models and export it to a format called LART IR. Which we intend that to be run on different platforms

**[0:48](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=48s)** say on desktop, on mobile phones including Androids and iOS, IoT, all etc. So, first of all is on PyTorch magic. Run deposition. It's the it's the building blocks on the AIT ops. Not really back my magic but and after afterwards you see on the MR module some of more you may be familiar with like TFLite. TFLite's converter stack is actually a pure MR stack. So, that's what's it doing and uh Let's see. It's 26 26 seconds now. Yeah, we got a good timer here. Okay, we got model exported. 40 seconds running quantization. Here 2 seconds and we got the model exported here.

**[1:37](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=97s)** Yeah, the temporary directory. So light uh T Oh, T LART so Yeah, this is like LART IR is another command we can run the model. Say I will just say hi. What's the meaning of life? My favorite smoke check prompt, and it gets down the on running. Also, uh another thing like because we actually run on different back end. But,

**[2:25](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=145s)** if you want to run on CPU, we can add the back end code to the GPU. Yep. Oh. Okay. Wrong spelling. But, multi-turn. Okay, and what about phones? You can see I actually connect this phone here, and uh let's Let's check whether I dropped my device or not. Cool. And let me push the model to the phone. Uh this is one, right?

**[3:12](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=192s)** Yep. And in the meantime, let me do the screen copy. Yep. So, if anyone like come to our booth earlier, we have a nice demo app called AI Chat Gallery, where you can run the actually the Gemma 4 models. But, the point is what this mean like this talk is not for Gemma 4. It's for uh custom model, maybe fine-tuned from anywhere else like your own workflow. So, you can see you can load the models we just uploaded turn on CPU GPU like we because we can run it on both. Import model, going back. Uh let's just use AI chat.

**[4:04](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=244s)** We have got our small here. Because we don't know that on uh let's see what's the back end. Okay, let's go to GPU. Now it's doing just compilation for GPU and uh a couple seconds after Yep. State that. Um Oh. What's the meaning of life as well? Yep, that's running on the phone GPUs. Yeah, it's always fun to have like actual device running to them also. It didn't fail, good. But let's go back to the slides.

**[4:51](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=291s)** Hopefully you get a little bit wicked up. So, first of all, who we are. Uh like I said, but maybe some of you are familiar more familiar with the the TF Lite brand. On the old days, uh we had the same team, like actually the same product. Um 2 years ago last year, we actually rebranded our product the TF Lite to remove the TF part, keep the Lite part because we want to have a the optionalities for different frameworks like PyTorch, Keras, said and others. And also we want to have like more ingre- embracing more on like uh models and also uh more hardware accelerations. So, here we are, Lite RT. And we are actually in on under a bigger bracket on Google AI Edge where we have the different layers of uh offerings

**[5:41](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=341s)** from say the auto- MediaPipe which you are familiar with like providing in turnkey solutions to Lite RTLM, which is the orchestration part of light RT building the LM ready features. Light RT itself running the single model inference on different back ends cross platform. But then we also have like the all the other uh components like the all the toolings like model explorer which you can visualize a large language model on your browser and uh say the Edge Gallery app you see before for the actually the showcasing. But also we have the Edge portal which can help you to uh benchmark and the validate a single model on a fleet of different uh Android and iOS device because you know fragmentations always hard to debug.

**[6:30](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=390s)** Okay, so back to the topic. Uh so as you already see like what's what's happening during the the stack printed in the model export path but uh in general we come the model coming from Hugging Face uh Transformers model uh safe tensor and it go to the light RT torch tool chain which have both the PyTorch native authorizations, uh light RT authorizations which mostly is the same as the what we have in TF light authorizations, the whole MLIR stack. And also our new condensation tool chain called Edge Quantizer which provides more flexibility and more uh usability on quantizing a model. Then we on the left two are the on host part, then we go to on device runtime where we have light RT and light RT

**[7:18](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=438s)** runtime which provides a cross platform which means uh Windows, Linux, uh Mac, iOS, Android and all the embedded um and also accelerators including CPU, GPU, and NPUs. Uh and we have like the light RT LM is doing the Edge device optimized LM inference pipeline, but also offering some advanced features like function calling, constraint decoding, things like that. And to next last step is the deployment where we you can Okay, you got model, you can try it out on yourself on a phone, which you can sideload the model to Edge Gallery. And also you can do a real production deployment with light APIs which have Kotlin bindings and other things you needed for things like

**[8:05](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=485s)** macOS and iOS. So, for the first step is the the conversion lowering step. Uh we have different components where light RT torch has a module called light generative where we provide some pre-built layers on pure PyTorch but optimized for on-device. Advanced users like OctoML and others, they use the those layers to build their own models as well to make sure a smooth development uh flow. After that, we have light RT torch which is MR-based PyTorch to light RT converter. Uh and half and half like we have still used the PyTorch like native FX passes and decompositions on the front end but also we have the pure TFLite MR stack as the organization back end.

**[8:54](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=534s)** We have the Edge Quantizer which provides advanced recipes for LLMs so you can choose what's like what's the activation quantization types or like data quantization types for different layers. And coming soon uh is like for NPU compilation. Right now we what we demo is on CPU and GPU but we all can we are also offer a unified calibration and compilation workflow for different NPUs including Google Tensor which is the NPUs on Pixel phones, uh Qualcomm, MediaTek and for majority of the Android development and Intel Intel for Windows, Linux and Chrome OS and more coming up. The advantage of us like our stack is like we have a unified stack for the

**[9:42](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=582s)** runtime. We're on the company company side we have the structure layer for MPUs say like all the vendor specific implementations are actually hidden under the abstraction say like Qualcomm sorry SSI MediaTek pixel you don't need to deal with their SDK directly. We handle that for the for you and that's the same for the runtime part. Uh we have CPU X and pack GPU ML drift which works on the open CL web GPU metal. That's why we get the cross platform compatibility. But also the compute dispatch part which is similar to the compilation part where you don't need to touch the SDK don't even need to know it's running on MPUs. We handle that for you. Yeah and this is the command I used in the in terminal which is pretty simple

**[10:31](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=631s)** like uh you provide the model name or like even like the directory you save the save tensors and put out output tensor. It gives you a light out TRM file which is a collection of TFLite model or light out TRM model I would say tokenizer and all the necessary metadata. And you can run it directly with the CLI but all of those you we can we also offer the Python APIs so you can integrate that to your own work stream. Yeah this is what you already see so I will just skip that so Yeah. And for Edge Gallery app so uh we in initially we aimed that to be a demo app but like it actually we found like very useful for

**[11:19](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=679s)** uh for people showcasing the capabilities of the models. So for example like for this time like Gemma 4 we actually introduced the agent skills where you can write your own skills in markdown and the JavaScript and use the model to actually invoke the skills. So, we believe like uh for for those like we are providing the some like some little ideas for the developers to uh put like more general ideas because they like everything here is open source. You can just fork the repo and build your your own experience and or maybe productionize to your own uh own app. Okay. Yep. And this is the resources like uh

**[12:09](https://www.youtube.com/watch?v=pCQyYEG9dQo&t=729s)** first of all, the Go Edge which contains all the uh documentations for all the components, all the products offerings from us including Light RT, Light Torch, uh Light RTOM. Yeah, different parts for different like uh use cases. And also feel free to download the the demo app like the carrier carrier app we have. Um in the morning keynotes like the Gemma four models, you can try those uh demo videos are not pure recordings. You can try that on your own phone with those. So, yeah, feel free to download. Okay. Any questions or That's all?
