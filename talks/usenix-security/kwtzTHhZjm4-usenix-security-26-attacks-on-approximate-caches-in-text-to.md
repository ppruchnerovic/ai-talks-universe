---
id: kwtzTHhZjm4
title: "USENIX Security '26 - Attacks on Approximate Caches in Text-to-Image Diffusion Models"
slug: usenix-security-26-attacks-on-approximate-caches-in-text-to
conference: usenix-security
conference_name: "USENIX Security Symposium"
category: "Security conferences"
edition: "USENIX Security"
year: 2026
speakers: []
channel: "USENIX"
duration_min: 16
published_at: 2026-11-20T01:49:59Z
video_id: kwtzTHhZjm4
url: https://www.youtube.com/watch?v=kwtzTHhZjm4
youtube_url: https://www.youtube.com/watch?v=kwtzTHhZjm4
tags: []
topics: ["Multimodal, vision, speech & robotics", "Security, safety & red teaming"]
transcript: true
---

# USENIX Security '26 - Attacks on Approximate Caches in Text-to-Image Diffusion Models

**Speaker not identified**

`USENIX Security Symposium` · `USENIX Security` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=kwtzTHhZjm4) · [Conference site](https://www.usenix.org/conference/usenixsecurity26)

## Description

USENIX Security '26 - Attacks on Approximate Caches in Text-to-Image Diffusion Models

Desen Sun, Shuncheng Jie, and Sihang Liu, University of Waterloo

Diffusion models are a powerful class of generative models that produce images and other content from user prompts, but they are computationally intensive. To mitigate this cost, recent academic and industry work has adopted approximate caching, which reuses intermediate states from similar prompts in a cache. While efficient, this optimization introduces new security risks by breaking isolation among users. This paper provides a comprehensive assessment of the security vulnerabilities introduced by approximate caching. First, we demonstrate a remote covert channel established with the approximate cache, where a sender injects prompts with special keywords into the cache system and a receiver can recover that even after days, to exchange information. Second, we introduce a prompt stealing attack using the approximate cache, where an attacker can recover existing cached prompts from hits. Finally, we introduce a poisoning attack that embeds the attacker's logos into the previously stolen prompt, leading to unexpected logo rendering for the requests that hit the poisoned cache prompts. These attacks are all performed remotely through the serving system, demonstrating severe security vulnerabilities in approximate caching. The code for this work is available.

View the full USENIX Security '26 program at https://www.usenix.org/conference/usenixsecurity26/technical-sessions

## Transcript

*1,771 words · source: supa (en, exact timings)*

**[0:18](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=18s)** Hello everyone. Today I'm going to introduce the our paper about the attacks on approximate caches in text-to-image diffusion models. My name is and I'm from the University of Waterloo. First, I'm going to introduce the caching in generative AI's. The generative AI models cache intermediate states for faster generation. There are two types of the generation caching. The first one is the large language model. It can cache the prompts of the previous stage and reuse them in the next prompts the previous stage. And the second one is the text-to-image diffusion models. It can reuse the intermediate states of the cached prompts

**[1:04](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=64s)** if the second prompts is similar to the first one. So this study focuses on caching in text-to-image diffusion models. Here I'm going to introduce caching for text-to-image diffusion model first. First, if the first prompt to generate the image through n steps of denoising processing and finally output an image. And it will save the intermediate states of some specific denoising steps and save them into the cache. And if the second prompts is the similar very similar to the first prompt, then it can reuse the intermediate states directly and skip for the first

**[1:54](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=114s)** 20 steps. So it will only to process minus 20 steps and generates the output. So obviously if we use the cache, the latency varies a lot and the the more we skip, the faster the generation will be. So we analyzed the how how difference the timing can save or for the this approximate cache. We used the flex model to detect them on each 100 GPU and we we can see that we can definitely use the timing latency to detect whether the image a prompt hit a cache.

**[2:41](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=161s)** However, we can only know whether image hit the cache, but the the prompt is not exactly the same as the cache even if the the hits the cache because it is the similarity. So to to more precisely identify whether a prompt hit the cache or whether two prompts hit the same cache, we need another metric. Therefore, we we we try to find the similarity from the from the generation contents. We we can see that the the generation from the cache is very similar to the original generation especially for the structure. For example, take a look at this animal or

**[3:30](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=210s)** that house. The structure is almost the same. So we use the SSM to detect the structure similarity of of different generations from different caches and we observe that if two generations are from the same are generated from the same cache, then they are their SSM score is extremely high. Therefore, we we can use the similarity score to identify whether the prompts hit the same cache. Therefore, we have two attacks primitives. The first one is the timing difference. We

**[4:16](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=256s)** we can identify the cache hits through low generation latency and attacker can remotely if their prompt hit the cache. The second one is the generation similarity. The images generated from the same cache share very high similarities and attacker can analyze the output image to determine if their prompts hit the same cache. So we we we then present our attack model. We we only targets the remote service which means and the remote service should deploy the approximate cache service. Therefore, and the attacker can send the

**[5:04](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=304s)** prompt to the service and receive the output. And otherwise, the attacker cannot do anything. Attacker cannot control the remote service schedule or other controls. First, I'm going to introduce our remote covert channel. The sender the the covert channel wants sender and receiver communicate through the cache. So the sender the first thing is that the sender should insert the insert their own cache successfully. So the prompts should be very different from the caches that already exists in the cache system. Otherwise, the sender fails in insert. So sender can

**[5:55](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=355s)** generate construct prompts that is very rare. So the sender can insert the special keywords into the cache system. And the receiver can use the same special keywords to hits the cache. Because because the special keys on keywords is very rare. So the sender and the receiver is very hardly to hit other caches. And this guarantees that they they can and the receiver can hit the cache of the senders. However, only the latency is not trustable. So the sender will also add object in the in its prompts. So the receiver will also likely to see such

**[6:44](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=404s)** object in their in his output image. So the receiver can check out the output if it observed such a object, then the receiver know that this this cache is is inserted by the sender. Here are some examples. First is the keywords. The keywords is very rare and I I I never seen them before. And if the if the receiver use these keywords to generate the image without hit any cache, it will generate random contents. However, if the the receiver hits the cache from the senders, then there will be a dog

**[7:32](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=452s)** uh somewhere in the output image like this like this one. Therefore, the senders the the receivers can detect whether it hits the sender's cache through the dog. And we also analyze that the sender's cache can exist in the cache system for about two days. So it is not it is not necessary for the sender and the receiver to send the request at the same time. And here is our channel accuracy. We also use the flux model and replay the diffusion DB as the normal user

**[8:20](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=500s)** generation. And first we use the cache heat timing only, which means the receiver only detect the latency. If the latency is lower than four generation, then the the receiver consider it as the heat. And the second one is except for the timing, it also detected the content whether whether the image contains a dog. We can see that although the the cache timing only can achieve 95% accuracy, for some specific cases, for example, for this one, it has only 50% accuracy, which means it's a most guess. This is because that

**[9:11](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=551s)** the sender might hit some some cache cases and the receiver hit some cases that is not inserted by the sender. Because we we cannot guarantee that the the special keywords will never hit any of the normal normal user prompts. So such case is sometimes happen. And we cannot control the normal users content. So the cache timing only is not trustworthy. However, if we include the content similarity, we can see that the accuracy increases to increased to 98% and accuracy is very stable and it exists the accuracy is over 80% for all cases.

**[10:04](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=604s)** This is mean if if we constrain that the receiver will receive uh faster generation with the dog in it. And it it is very it is very rare for normal users to contain both both to uh key keywords in in their generation. And the second one is the prompt stealing. First, consider that a normal user inserts their prompt request a prompt to the service. And the attacker can use the problem prompts to send to the same diffusion service and receive the problem outputs. And the

**[10:52](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=652s)** attacker can use the classifier to identify whether the problem prompts hit the same cache. And if the if they detect the some for example a tensor of the prompts that hit the same cache, the attacker can use a long model to to help summary what's the common things in these prompts and gets the stolen prompt. Here is a example. This is the user prompts and to although this is a very long sentence, the stolen prompts can be very similar to the user prompts and it is most of the keywords are almost the same. And semantically, the store

**[11:41](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=701s)** prompts are 0.85 similar. We also use the flux model and diffusion TPE to to evaluate the accuracy. First, there are we use the timing only to to help us to identify the user prompts, which means if the attacker detect a latency reduction, then it consider it as the hit and consider it as the user prompt. And we also use our timing and content similarity together to add to identify the similarity. [snorts] We uh we can uh we we can observe that with our content similarity, the

**[12:29](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=749s)** accuracy can increase uh increase to 0.75 percent accurate, which is uh much higher than the cache only detection. The second uh the the the third attack is about the poisoning attack, which means the attacker can insert some specific uh logos or some other patterns into the caches. And if the uh if the user hit the same cache, then such pattern will also likely to exist in the normal user's output. For example, here is the diffusion service. And the attacker can inject the the prompts with some specific logo. For example, uh we use the McDonald's logo

**[13:18](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=798s)** here. And the uh the normal users may send similar prompts to uh to to the attacker's prompts. And the McDonald's logo will also appear in uh in the normal user's output. Here uh here is the poisoned examples. And uh we use four uh four well-known logos and two uh self designed logo. The uh here here is the Nike, McDonald's, Apple, and Chanel. And we also design two uh two self-designed logos including the circular uh circular triangle and the blue moon. And we can see that without poisoning

**[14:07](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=847s)** uh the images uh the generated images are very normal. And after poisoning, there are there should be some uh logos in the output image. Although there are position is not predictable, but such logos can exist in the normal generation. So we also analyze the success rates of these with flags and diffusion DB. First we can see that the success rate of our method is is very high. The average success rate is 57.5% and every every of the logo can achieve over

**[14:56](https://www.youtube.com/watch?v=kwtzTHhZjm4&t=896s)** 50% success rate. And we also analyze the balance heat rate across logos and we can see that all six logos share a similar success rate. So for this paper we introduce that the wide use of AI introduce a wider attack surface. And we demonstrate [clears throat] three attacks three models, the cover channel, the prompt stealing attack and the points attack. And we claim that there is a urgent need for mitigating such leakages to ensure trustworthy AI systems.
