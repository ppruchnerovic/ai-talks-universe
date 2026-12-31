---
id: yJ7i1K488lg
title: "Securing the Agentic Future: Distributing... Chenyu Zhang, VMware by Broadcom & Yan Wang, Broadcom"
slug: securing-the-agentic-future-distributing-chenyu-zhang
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 28
published_at: 2026-11-20T20:03:00Z
video_id: yJ7i1K488lg
url: https://www.youtube.com/watch?v=yJ7i1K488lg
youtube_url: https://www.youtube.com/watch?v=yJ7i1K488lg
tags: []
topics: ["Agents & orchestration", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: true
---

# Securing the Agentic Future: Distributing... Chenyu Zhang, VMware by Broadcom & Yan Wang, Broadcom

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `28 min`

[Watch the recording](https://www.youtube.com/watch?v=yJ7i1K488lg) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Securing the Agentic Future: Distributing LLM Weights and Sandboxed AI Agents via Harbor - Chenyu Zhang, VMware by Broadcom & Yan Wang, Broadcom

Autonomous AI Agents running untrusted, dynamic code on Kubernetes require strict sandboxing (e.g., Kata, gVisor) to guarantee tenant isolation. However, platform engineers face two massive production hurdles: securely verifying unvetted Agent images and distributing multi-gigabyte LLM weights to isolated sandboxes under tight latency constraints.
This session explores how Harbor (CNCF Graduated) scales beyond standard containers to become a secure distribution hub for AI infrastructure. We will dive deep into:

1. Models as OCI Artifacts: Storing and versioning massive LLM weights alongside Agent images natively in Harbor.
2. AI Supply Chain Trust: Leveraging Harbor’s scanning and cryptographic signing (Cosign/Notation) to ensure only verified models execute within sandboxes.
3. Latency Optimization: Utilizing proxy caching and lazy-loading to slash sandbox startup times.
Attendees will walk away with a production-ready blueprint for a secure, high-performance AI platform on K8s.

## Transcript

*3,303 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=yJ7i1K488lg&t=0s)** Good afternoon everyone. I hope you have a a good journey in uh Salt Lake City. So um I'm Yen. Um so my [snorts] co speaker you couldn't couldn't get a visa in time. So I'm presenting for both of us today and uh we are from Bracom and uh we are uh attending a couple of uh CNC project right now like Harbor uh Dragonfly um uh mod pack etc. So for the NASA 30 minutes, one idea and AI agent is two artifacts. The model it at six ways and the sandbox it acts in. So both need the same trusted supply chain you already um build for containers. So we will show you how Harbor does that. Um,

**[0:48](https://www.youtube.com/watch?v=yJ7i1K488lg&t=48s)** and with one left ammo and uh six purse: what an agent is made of and why. Um, there are two supply chains nobody owns: the uh um model chain, model pack and, harbor that's where the demo is and then the uh agent chain sandbox is the key admission audit and how the two may in one polace plan, and last, how to get involved. So I will give you some uh context. First I tested this picture from the day one keynote. Um, the cloud native, uh, effort stack routing serving weight which

**[1:37](https://www.youtube.com/watch?v=yJ7i1K488lg&t=97s)** weights, um, scheduling accelerators, most of those rows are macho, and gateway API is still KQD. You already know how to run those. Let's look at the highlighted row: weights, module, pack, key ops, um Dragonfly Floyd, Harbor. It is newest row, and the one where the artifact itself, the model, is still in most cluster a folder of loose files. So Lyro is where this talk lives. So let's just sec set a target state. let the LM waste distributed as sign OCI image artifacts through harbor. So

**[2:31](https://www.youtube.com/watch?v=yJ7i1K488lg&t=151s)** um let's see agent. So um I will have a go a quick go through about agent. So four pieces the model uh the decision decision maker served by the uh we or instructions system prompt task constraints the runtime the loop that the plans call a code call or to read the result and goes again and running inside the sandbox and the tools the hands share file system network and MCP servers. So left heart is what the agent is. The right half is what the agent may touch. So hold on this. Today the red half

**[3:21](https://www.youtube.com/watch?v=yJ7i1K488lg&t=201s)** lives nowhere in the artifact. It's run is in run flags. It's in a compos file. It's in someone's memory. So um so follow the bias. So um inference server it is a container image and agent runtime is a image plus prompts plus tools configs and and tools and MCP servers is also image banner and as well as um packages. The sunbach image, the one you color or ja sandbox booth and the image is a plan OCI and the nearest row a

**[4:10](https://www.youtube.com/watch?v=yJ7i1K488lg&t=250s)** sandbox kit. It is a darker experimental spec a plan OCI image with one descriptor annotation. So uh we will uh spend a slide on on it later. So five of six rows are already OCI the model is odd one out loose files from hoging phase no digest no signature so and notice none of this six rules are governed together today. So this is how agent actually ship. So as for the model set we usually use the the hugging download onto a VM or a PVC or S3 bucket. No province no revision

**[4:59](https://www.youtube.com/watch?v=yJ7i1K488lg&t=299s)** pinning no scanning redownloaded per cluster and in the air gap cluster it simply fails right. So as for this agent side you can just issue a a docker pool and run with block credentials to poo at a wrong time from the public in tonight. No policy for what agent may fetch or ask. So we have already resolved all of this for container for years but agent reset the block. Um here is the uh ZZs. So one registry harbor two artifacts type so model

**[5:46](https://www.youtube.com/watch?v=yJ7i1K488lg&t=346s)** as model pack agent and their tools are plan OCI images. So and the sandbox kit which carries the agent authority is itself just a plan OCI image. So it runs along for a free uh same scan, same signature policy, same arbback rotation replication and audit. So the model is pulled from harbor into the sandbox runtime push the agent from harbor. The loops run between them. So one trust boundary nothing nothing enters the agent stack unless

**[6:34](https://www.youtube.com/watch?v=yJ7i1K488lg&t=394s)** it comes through harbor and passed the policy. So I will uh show you the in size and so the module chain starts with a format. So model pack is a uh since fumbbox um project right now and it defines how a model is packaged as a OCI artifact. So there are three uh prop properties matter. So it it's vendor neutral because it's based on the OCI 101. So any compliant registry stores it any OCI tools can pull it. So the model is the cover from the

**[7:23](https://www.youtube.com/watch?v=yJ7i1K488lg&t=443s)** surf stack. This we also provide a uh CLI tool. You can use the model ctl to build um you you also need to define a uh model file to build and push and pull your module OC artifact the same words as docker and so you can get some details from this uh um URL. Um so what does a model looks like once it's packaged? So honestly it's uh uh it's like a a container image. So on our purpose, if you are ever read a image manifest, you already understand this dice.

**[8:13](https://www.youtube.com/watch?v=yJ7i1K488lg&t=493s)** There is a manifest which a specific artifact type; we define a module or CNCF or module manifest, and there's a config, but instead of an entry point, uh, um environment, it holds the module facts, artifactory parameter size format precision, license, and so and so on. So um so and layer typed layers like uh weight with all uh um configuration is is tokenizer config.json JSON and doc it is the uh model card license or optionally the code and this side. Um so

**[9:00](https://www.youtube.com/watch?v=yJ7i1K488lg&t=540s)** so do recommend uh two recommendation in the spec they are easy to miss one weight file per layer so not one uh gen toe ball that what makes partially pull and P2P work. So and the way start the the unpressed, so they are essentially, essentially random numbers. GJ won't swap them, so you need just to pay uh, uh, they cramps them time and for nothing. So what does that buy you? The spec list the three user cases. So for the first one is registry um inspection um so um versions, metadata, parameters. You can

**[9:48](https://www.youtube.com/watch?v=yJ7i1K488lg&t=588s)** see them in the reg UI in a clean handout. So the data like the data scientist ship one digest with like let's say a B flow 16 and then the ML ops get exactly that not a folder of uh files and not just a slack message. So um so on serving a platform can read the metadata to pick the runtime because it's no more OC artifact Kubernetes can monitor directly into a part I will show you in a later slides. So container image structure module specific layers and with strack pass from registry to arenium part

**[10:38](https://www.youtube.com/watch?v=yJ7i1K488lg&t=638s)** that's the module pack. So here's what it looks like in Harbor and it's not some OA artifact. It is a model native metadata on the overview architecture parameter module car render revision and tax mapping hoging face revisions to digest a file tree to browse the tokenizer the config the individual made layers. So that means the same project same rback same policy as your images. So zero uh no uh zero new admin concepts. So your platform um team has already know how to run them

**[11:27](https://www.youtube.com/watch?v=yJ7i1K488lg&t=687s)** and how to get your uh model into harbor. So two paths. So the pass a is for a developer. You can use the the the u cli that we provided and you can define the the a uh module file is similar with uh docker file to generate and build and push your module OCI into harbor. And the other way is that for the system, for the platform and Hugging Face, we call it Hugging Face module sync. And you can regist Hugging Face at and point with a token. You could you create a sync policy, a module, a revision, and hard resolve it and pull it and then publish is as a module pack.

**[12:16](https://www.youtube.com/watch?v=yJ7i1K488lg&t=736s)** It's it's not a proxy cache. is not a uh image replication, it's a module aware sync. So both parts l the same artifact life cycle. Um so once the module in harbor uh the container supply chain applies weight so the scan this is not the CV scanning the scanner here is the module audit on this screen you and and find the the ple file with um power six system reference arbitrary code execution on low. So module security is different class of problem from CES and the C and the registry is where you catch it. So sign with cosign

**[13:06](https://www.youtube.com/watch?v=yJ7i1K488lg&t=786s)** you have have harbor reuse to serve anything outside in the other functionality. So so everything you already do for image now applies to ways. So um as for the distributing the pool once serve anywhere. So actually you can just set up a central central harbor to hold the module pack which uh sync from the upstream hugging phase. So then you can set up uh a lot of downstream regional harbor instance and set up the replication policy between them because you had already convert the the hoging face file into a OCF format. So then you can replicate them to into other harbor regional harbor instance.

**[13:55](https://www.youtube.com/watch?v=yJ7i1K488lg&t=835s)** So and below that a dragon for IP2P uh because each each rate file is its own layer nodes share layers with each other. So when 50 GPU nodes upgrade to a new model at the same time harbor serves it once so that the other uh 49 p from their neighborhost not from the registry. So the same mechanism you use for image today nothing new to operate. Um so the model in harbor so so we already have the model in harbor. So how does a pod actually use it? So four years the answer was uh the init container run the

**[14:46](https://www.youtube.com/watch?v=yJ7i1K488lg&t=886s)** hacking fist download into a empty uh directory is slow and pain the thing that break the the air gap. So now there's a native answer. to image volumes. It is the uh uh uh alpha um functionality in N61 and now it's G in N one um 30 um six. So this is a stable uh kubernetes feature today not a preview. So the volume source is an image reference and the model pack in harbor pin by digest not attack not let latest a a digest. So the animation approved is what less on the node.

**[15:33](https://www.youtube.com/watch?v=yJ7i1K488lg&t=933s)** Um so uh just one note here that make sure your automation policy covers image volumes not just the containers. Um so then the copla can pull through the CRI. Um so uh I would like to show you um um a real a live demo about the um mod. Yes. Sorry. Give me a minute. So okay. So I have already um

**[16:22](https://www.youtube.com/watch?v=yJ7i1K488lg&t=982s)** let's let me uh log in. So I have already enabled this feature in my demo instance and as you can see there's new function called model sync. So before you start to use the model sync you need to resist a hoging face any point you can just select the provider as hoging face and then you can give a um name and you also need to specify the your token for of hacking face or or or the certificate is needed. So I have

**[17:13](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1033s)** already create one. So you can see that the house is status is right now. So after that you need to create a sync policy. So um let's um jump to the hogging phase. So um I have already create one policy here. So let's compare with uh uh the hugging face. So um so, um, like this one, I have, um, when after you, you, when you try to create a, a module policy, you need to specify the hoging Face and point. You also need to

**[18:01](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1081s)** specify, specify the module, which module want, you want to sync, and uh you can, um, click this button to see, view the files, which file will be downloaded from the Hugging Face. So this list is matching exactly with the hugging face. So here's the file list. You can see the size of each. So then you can also select the target project which project you want to uh uh sync to. So uh also you can select the trigger model model or scheduled. So after you you sync this module into harbor you could see um

**[18:51](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1131s)** the details here. So like the summary tag this is the module cut it's same as um hing face. So this is the mod cup and you can also view the license and view the file list here is yeah that I shared before here the same and and beside that you can use the the model scanner to scan your your model and also you can generate a asbomb to your uh um model OC say artifact. So after that um you can try to

**[19:40](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1180s)** deploy your model from harbor. So, um, I have already um [snorts] set up, uh, a cluster to try to deploy something from Harbor. Like, as you can see here, that, um, the first I should share the status, because the, as I mentioned earlier, you need to check the, the Kubernetes version. And then, I'm trying to deploy the chain one here, and, uh, you can see where the reference point to it is a Harbor. It is the Harbor we, we just sync the model into Harbor. Then you can deploy it uh from Harbor. So then um Kubernetes will mount the model file into into uh um the path. So then last let's try to

**[20:30](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1230s)** um open the uh UI. So you can as you can see we are running the uh the chairman model right now. So, so okay. So, this is the the the module demo. So, um a service um a service does what you call it agent do what they told change the threshold in three ways. The runtime injection like the prompt is a prompt is code a prompt injection become becomes remote code execution with the agent credentials and dynamic asset fetching. So agent will pull tools from

**[21:20](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1280s)** internet um elevated privilege agent host the human level access like the GitHub um cloud and kado. So every one already sandbox agents um coax cloud code cursor etc. So and everyone of them has its own way to say what agent may touch and everyone kept it outside outside the artifact. So our scope is agent running on your platform not the CLI on your um um laptop. So, so um so as you can see in the list, so there's a new thing here that that is the um um

**[22:12](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1332s)** sandbox uh descriptor. This is the new um it's a declaration attached to the image uh agent image of what the agent is allowed to do which network destination which uh credentials which pass etc. So what matters here all three uh content addressed all three level in the same harbor project. So you do not need a second system to get the agent. You need a registry to understand one more annotation. So um I just want to uh uh uh have a introduction about the the darker sandbox case back. Uh this is a very new uh spec

**[23:00](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1380s)** and uh you may not have the the first final uh version. They announced that they will have the final version by the end of this year. And and as the uh u their uh documentation said the docker file made software reproducible but kit made authority reproducible. So kit as a plan OCI image no new media type no car. So um so what does one actually looks like? Um in the m in the middle I just put a example. The rule is simple. If a agent needs something it's on the list not on the list it doesn't get it. So let's go through the the the the

**[23:48](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1428s)** example here. So the first is the network policy. Where can this agent talk to? So you can set to harbor and NAS credential. It is the harbor robot called token and then volume the ratable path for stress space nothing else is ratable. So here's a thing I want to notice that what is not on the list provided this is a real uh capability in the spec you can ask for it the this kit doesn't and if it did it the admission will stop it. So because the descriptor lives in the manifest pin the agent by digest pins the permission two. So version um so today

**[24:37](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1477s)** uh and by the way uh today only the darker sunbas runtime read this one. So and per their uh uh session they will uh try to uh um donate this uh spec into s app. So I think be after at the donation more symbox will adopt this one. So um so uh this is uh uh the uh ecosystem is not harbor. So uh like we have general uh uh runtime isolation like the kernel boundary egress log and shortlived credential and also we just we can add a kit aware runtime raise from the descriptor

**[25:27](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1527s)** compose workload and the mixing grounds exactly what was declared. Um, so the flow on the right, the agent render, pulls from Harbor and talks to the FM server. Let's say the only place the agent can pull from it Harbor; that's what make the animation enforceable. Harbor host the keys and know and shows you what it ask for, the sambar sc it. So, um, two columns. The Harbor uh provides uh a uh profile trust and what the animation control in force like kano. So you can say allow the registry pass

**[26:16](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1576s)** harbor only the signature verification against your key sign reference the agent model must come from the harbor tool. So um this is the animation and as for the audit harbor provide audit so that it can it can tell you that who pull um which tools and when. So um so okay so the two chains here where the mate the harbor in the middle the scan signature policy arc cola etc. So middle ways on the left pull it into our orama agent to a sandbox image on the right. The kit

**[27:05](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1625s)** included running as a sandbox agent with egress only harbor and infers. So um so back to the uh two supply chain that we start with. The model with no promise model pack and unscan with you can scan agent pull anything at on runtime. So you can use egress lock and authority layers in the run locks you can use the kiss back and yeah and or um so some of this is harbor some of this is ecosystem.

**[27:52](https://www.youtube.com/watch?v=yJ7i1K488lg&t=1672s)** So um um so um I just list something that uh um include in today's session is module pack harbor sambal kit yeah we have already opened a uh proposal in the harbor community to support modules back in the next matter release you can uh go through this proposal so um thank you thank you Good.
