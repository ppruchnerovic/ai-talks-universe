---
id: e5B_JhRw97Q
title: "What Powers Frontier Intelligence - Thierry Carrez, OpenInfra Foundation"
slug: what-powers-frontier-intelligence-thierry-carrez-openinfra
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Thierry Carrez"]
channel: "PyTorch Foundation"
duration_min: 10
published_at: 2026-09-24T20:35:07Z
video_id: e5B_JhRw97Q
url: https://www.youtube.com/watch?v=e5B_JhRw97Q
youtube_url: https://www.youtube.com/watch?v=e5B_JhRw97Q
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# What Powers Frontier Intelligence - Thierry Carrez, OpenInfra Foundation

**Thierry Carrez**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=e5B_JhRw97Q) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Models are becoming more capable, inference more efficient, and cloud native technologies are making AI easier to operate at scale. But everything starts at the infrastructure layer. Every model, inference service and AI agent ultimately depends on the compute, accelerators, networking and storage underneath it.

If you want to build and run the AI stack in open source, the infrastructure layer has to be open too. This keynote explores how OpenInfra makes that vision real—turning heterogeneous hardware and scarce compute into infrastructure that can power AI at scale while providing the isolation, flexibility and control organizations need. From accelerated computing and trusted execution to sovereignty and infrastructure control, we'll look at how open infrastructure connects with cloud native and AI technologies to create a complete open source stack for frontier intelligence.

## Transcript

*1,511 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=0s)** Good morning, Shanghai. It's so great to be back here uh for the Open Infra Summit. We've seen so much evolution in technology since we last brought the Open Infra Summit here in Shanghai in 2019. And arguably, no other space in technology has evolved or changed so fast as artificial intelligence. And yesterday we've seen a lot of ways open source can really help with building um building artificial intelligence and uh being able to serve that those models and have agents work on those models. We've seen open source being used in AI frameworks in open models in uh cloud native operations in inference and in agents.

**[0:49](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=49s)** But arguably there is no way you can run those frameworks or those harnesses or those inference that inference without really infrastructure that helps with running it. What enables frontier intelligence? It's what we are going to talk about today. What actually powers it? As much as we want to focus on those harnesses or on those exciting capabilities that are being unleashed every day, there is no training, there is no inference, there is no harness workloads without infrastructure, without compute, network and storage to run them. At the bottom, those workloads need hardware, CPUs, GPUs, and other accelerators. They need networking fabric to connect them. They need

**[1:37](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=97s)** storage to store models or agent memory. Everything starts with infrastructure. All those exciting workloads need infrastructure to run. And that's why we're seeing so much interest in infrastructure right now. This is a very fastmoving landscape and it's hard to track. Um I like this graph that shows a good way of of tracking it. It shows a capital capital expensive investment from just the top five hypers skaters. And I've been in the infrastructure game since the 2010s. And it was a hot market back then. You know, it had like mill billions of of infrastructure investment. It was growing. But if you look at this graph, you can see it was nothing compared to what happened over the past two years. And this this figure

**[2:26](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=146s)** of $600 billion dollars of uh capex investment in infrastructure is actually already um not not uh accurate anymore. We are expecting more than 750 billion in 2026 alone and we're expecting to double that again in 2027. So let's talk a bit about infrastructure. When it comes to infrastructure, you have a few choices to make. The first choice is where that infrastructure should run. You can run on someone else's infrastructure. That's the most convenient choice. That's been the conventional wisdom of the 2010s. You don't have to worry about infrastructure anymore. You can focus on your core

**[3:13](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=193s)** business. But I would argue that you need to care about infrastructure because that's where the real gains are. Instead, you can run your own infrastructure. Make running infrastructure part of your business. And I would argue it's the right choice, especially in the age of AI because if you care about infrastructure, again, you can embrace the benefits of control. By running your own infrastructure, you can control cost, you can optimize cost. operations. Inference operations are where your margins are. If you don't run your own infrastructure, you pay for someone else's margins. With running your own infrastructure, you can gain control. You can avoid vendor lock. If you don't control your infrastructure, someone else does.

**[4:02](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=242s)** You're subject to vendor lock in. Someone else can dictate how much your infrastructure is costing you. You cannot independently innovate in a world driven by short-term considerations. And finally, if you run your own infrastructure, you can achieve compliance. There is a lot of specific industries that have increasing regulatory requirements. And who actually controls your infrastructure is a big part of it. Running your own infrastructure gives you control over that and lets you achieve all that required compliance. So now you want to run your own infrastructure. You have another choice to make and that is about the software you will run to provide and control that infrastructure. And again you have several choices. You can buy off-the-shelf propriatory software to

**[4:50](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=290s)** run it. That's convenient, but that's basically just another way to run on someone else's infrastructure. So you get another vendor lock in and you don't get any of the benefits that I just mentioned. You can write your own software from scratch. That's going to give you control and it's going to be tailored to your specific needs, but writing and maintaining it over time is going to be very costly. The third option, giving you control without that cost is to build on open source and just leverage the existing work of thousands of contributors. And I would argue it's the only smart choice. uh there is no need to reinvent the wheel. Adopting open source software for infrastructure is great for three

**[5:38](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=338s)** reasons. The first one is that open source software for infrastructure is right there for the taking. No need to reinvent and reproduce hundreds of thousands of commits by thousands of developers. If you manage to get uh one of those rare GPUs um that we can't really buy build as fast as we need them, you should really not delay putting them to good use. just use the software that's available to do that. Second, open infrastructure is mature. It's been used in production for years at massive scale. And third, infrastructure is not something you change every year. It's really an investment. It's a long-term investment that needs maintenance. Being able to leverage a global technology commons allows you to share the load of that maintenance with like-minded operators

**[6:26](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=386s)** and users. So you're convinced about the benefits of open source for at the application layer with open agent harnesses, open inference, open cloudnative ops. Why stop at the infrastructure layer? Just adopt open source at the infra at the infrastructure layer as well. And you've seen that graph uh that diagram a few times in keynotes already. This is what a fully open AI stack looks like in practice. And this is what we do at the open infra foundation. We provide infrastructure software to complete this open source stack enabling an endtoend open-source stack to for frontier intelligence and all the other workloads that we need today. We allow you to choose open all the way.

**[7:17](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=437s)** Open infra software is used all around the world in all kinds of industries. This is just a few of the organizations that are running open infra software today. The ones that talk about it and and are uh willingly explaining that they're they're using it. You can see it in cloud providers, in telos, in financial, in retail, in the entertainment industry, in pure like uh old school industry like car manufacturing utilities science with projects like OpenStack. Um, OpenStack lets you provide and control compute, networking and storage for your workloads. It lets you provision virtual machines and bare metal machines alike with projects like OpenStack ironic uh block storage like object storage uh softwaredefined networking like load

**[8:05](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=485s)** balancing all of those basic primitives from compute networking and storage. It's powerful, it's mature, it runs at very large scale. Open makes you choosing. Oh um and we'll learn a lot more about it today uh with a with a keynote by Vietel our newest platinum member uh which been using combining this full open uh open source AI stack from open stack to um to Kubernetes and other projects to provide token as a service. So stay stay in this room for for this open infra makes choosing open possible for infrastructure with software like stinging X. Stunning X uh allows you to run that stack at the edge for industrial or telco use cases and uh

**[8:55](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=535s)** this QR code that you see on the slide gives you when um Stalling X is going to be present at the project pavilion. So uh please uh please if you're interested to learn more about any of those projects, please um look at this QR code and see where you can meet with the teams that are producing it in the in the pavilion area. OpenX makes choosing open possible with software like Zuul. Zul is a CI/CD pipeline management tool invented to help for OpenStack development. got adopted by the automotive industry but today its focus on great software engineering practices is proving extremely relevant for gating AI generated code as it's being produced and finally open infra makes choosing

**[9:42](https://www.youtube.com/watch?v=e5B_JhRw97Q&t=582s)** open possible with software like kata containers which provides the necessary isolation that all of those workloads need kata containers is a secure containers runtime it's was initially built to isolate workloads from each other. But then it grew features with uh how do you protect those workloads from the host itself with confidential containers and today it's extending this trust boundary at the GPU level and to learn more about that who better than Nvidia. So welcome on stage Vonco Kaiser for speaking more about this journey.
