---
id: kJ95bsLYA5c
title: "Serve, Measure, Tune: SGLang on Crusoe Managed Kubernetes | Martin Cala, Rohit Kalmankar"
slug: serve-measure-tune-sglang-on-crusoe-managed-kubernetes
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Martin Cala"]
channel: "LMSYS Org Official"
duration_min: 75
published_at: 2026-12-10T22:47:06Z
video_id: kJ95bsLYA5c
url: https://www.youtube.com/watch?v=kJ95bsLYA5c
youtube_url: https://www.youtube.com/watch?v=kJ95bsLYA5c
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Serve, Measure, Tune: SGLang on Crusoe Managed Kubernetes | Martin Cala, Rohit Kalmankar

**Martin Cala**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `75 min`

[Watch the recording](https://www.youtube.com/watch?v=kJ95bsLYA5c) · [Conference site](https://www.lmsys.org/)

## Description

Martin Cala and Rohit Kalmankar lead a workshop on serving Qwen3-8B with SGLang on Crusoe Managed Kubernetes. The lab pairs a baseline deployment with changes to the KV cache and batch settings so participants can compare throughput and latency on the same GPU.

Chapters
00:00 Serving, measuring and tuning on Kubernetes
00:44 Workshop plan and benchmark exercises
03:36 The Crusoe Cloud platform
05:22 Managed Kubernetes for GPU workloads
06:44 The latency and throughput tradeoff
08:01 Demo of the workshop notebooks
13:52 Deploying a Qwen3-8B endpoint
16:29 Workshop access and setup
25:04 Launching the deployment notebook
43:37 Testing the deployment and building a chat interface
01:01:24 Comparing benchmark results on the leaderboard
01:03:04 Switching the KV cache to FP8
01:12:27 Managed inference deployment options

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*5,063 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=6s)** I think we can go ahead and get started. Well, um thank you everyone for coming. Uh we we weren't sure like what kind of turnout we would have, but it's great to see that uh not only we were oversubscribed, but there was a whole waitlist outside. So, appreciate you guys taking the time to to come uh hang out with us for for the next 90 minutes. Uh my name is Martin. I'm on the Solutions Engineering team here at Kruso. Uh I've been here uh you know, coming up on almost 3 years, um helping customers onboard onto Kruso Cloud, uh joining me is Rohit and Vivic uh and Patrick who are also on our uh Solutions Engineering and and Developer Advocacy team. Um Great. So, to give you guys an idea of what the next 90 minutes will look like, uh we'll spend the first part of the section just logging in. Uh so, this has to do a little bit with what the piece

**[0:53](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=53s)** of paper that you guys just just received. Um I'll go through a couple slides just about a a little bit about who we are at Kruso, who Kruso is, uh what makes us uh unique, and a little bit about the services and infrastructure that you actually be um be deploying on. Um, and then after that, we'll kind of just turn it over to you guys, show you how to get started with the workshop; but the workshop is intended to be, uh, basically a go go at your own pace, Jupyter Notebook style, uh, workshop where we're deploying SGLang on on a on a Kubernetes cluster. Um so, we'll we'll walk you guys how to do that. Uh and then throughout the the workshop, what we're going to be trying to understand is like what what does it actually take to optimize inference on on on Kruso. Uh so, we'll be fine tuning a Quant AP, or not fine tuning, but at

**[1:43](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=103s)** least alter the SGLang parameters of a Quant AP model. Um if you guys want to get creative and try models outside of Quant AP, uh we do have a shared Kubernetes cluster of H200 nodes, so you know, uh it can serve larger larger models as well. Um uh and then at the end we'll we'll wrap up, uh compare how everyone did to each other. You know, as you work through the notebooks, everyone's going to get a a leaderboard essentially of like uh how how much their engine performed compared to other users here. Um and then we'll just wrap up with some Q&A. Cool. So, diving into it uh what is Crusoe Cloud? Uh maybe show hands, anybody familiar with Crusoe? Raise your hand. We have one person? Okay. Okay. Cool. So, a lot of folks who are

**[2:31](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=151s)** new to who we are. That that's okay. Um so, Crusoe is a vertically integrated, sustainably powered AI infrastructure company. Um so, what that means, what I like to tell people is really there's two core business units to to our company. One is our data center infrastructure group where we're actually going out, securing land, power shell, and building data centers from the ground up. We have in-house manufacturing arms that are cutting sheet metal for for switchgear um in the US and also deploying uh renewable cloud uh footprint around the EU. Um and on top of these data centers, we deliver Crusoe Cloud. So, what we'll be interacting today is our, you know, manage Kubernetes offerings, which is how a lot of our customers today are interacting with compute on Crusoe Cloud. Um and on the top of the stack, we also have managed AI services. Uh so, these are managed inference endpoints

**[3:20](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=200s)** for frontier open source models both from the US and China, uh as well as reinforcement learning and uh and fine-tuning services as well that allow people to train their own custom models and also deploy them uh without needing to worry about the underlying infrastructure. Yeah. And a little bit about our stack, but uh everything on the left is what Crusoe Cloud offers from an infrastructure standpoint. So, uh we offer VPC networking, um similar to most hyperscalers today where our customers are building on virtual machines, uh managed Kubernetes environments, uh managed Slurm environments for customers who are more focused on on HPC and research. Um and we try to create a developer experience that makes it uh truly easy to interact with cloud resources. So, uh say line, Terraform provider, even an MCP server, so you can hook it up to

**[4:07](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=247s)** your agents and and start building uh your infrastructure stack as well as your your software and application delivery stack on top of Truso. Um and on on the right, this is our our suite of intelligence foundry managed services where on the inference layer, uh we have uh three flavors of serverless inference. You get a token, pay by the token based on the the model or prices. One is a a self-serve endpoint where if you wanted guaranteed capacity, dedicated GPU capacity behind an endpoint because you expect some level of steady production traffic, you know, we make it easy to deploy these fine-tuned and open source models directly onto the platform. Uh, and then lastly, for our companies that are looking to like scale production inference workflows, serving hundreds of millions of tokens a minute to to users around the world, uh that's where our team actually works hand-in-hand with our customers' engineering teams to to optimize their

**[4:55](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=295s)** deployments, um, and get them the best, uh, best throughput, best latency, as low as as late as they can, uh, given given the infrastructure. Um and as of last week, uh we did relaunch our reinforcement learning platform as well. So, if there are customers who are uh building their own their own reinforcement learning pipelines to try to post-train models uh and go something beyond keyword fine-tuning, uh we recently launched that uh with MLFlow. Cool. So, a little bit about Kubernetes, maybe another show of hands. Has anyone worked with Kubernetes or played with Kubernetes before? Okay, we have quite quite like about 50% of the crowd. Um that's great. That's actually more than I expected. Um so Kubernetes is uh kind of like the world's like leading uh container orchestration framework. So, if you're scaling web applications, uh

**[5:44](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=344s)** you're likely doing it on Kubernetes. Um it's it's it has a suite of benefits, mainly being portability. So, if you're running on Kubernetes on an Azure, AWS, or some other new cloud, right, and you already have a container and a deployment that works, you can port that over to to to uh clouds like Truso very, very quickly with our managed Kubernetes offering. Um so what you guys will be interacting with, we'll get through it a bit, uh but will be a Kubernetes cluster where you'll each be isolated into your own namespace uh within within Kubernetes. Um ultimately what what that means, what makes it a managed service offering is Kubernetes architecture has a control plane that manages how applications and and resources get uh scheduled and executed on on the cluster. Um and that's a a managed component that that we provide as a service. Um and then as a customer, what'll just be

**[6:32](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=392s)** interacting with node pools, right? Defining like what are the the infrastructure, like actual server uh resources they're using, whether they're Nvidia or or AMD accelerators. Um yeah, and then uh another theme, we're at SG Lang conference. Um so you'll see in in the in the workshop, we are uh actually looking at how do we fine tune SG Lang to get better uh throughputs or time to first token and at different batch sizes at at different concurrency limits on the engine. Um and you know, some of you may be aware of this concept of the frontier. Uh but at the end of the day, whenever we're deploying inference, whether whichever accelerator it is, it it's this constant tradeoff between interactivity and throughput of of the physical hardware constraints, right? At the end of the day, like whatever chip

**[7:19](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=439s)** you're on, it's it's rated for a certain amount of flops, certain amount of performance. Um and you know, the hardware will only take you so far and then it's really the software optimizations that happen from the engine, from from the kernels, whether they're CUDA kernels or Aider kernels from AMD, that actually squeeze out every every inch performance out of the GPU. Um and that's something that Kruzho does uh for for our customers today. So in our managed uh inference offerings, we're doing a mix of custom kernels, uh disaggregated pre-filling, uh smart routing, uh KV KV warm routing, uh and even like wide expert parallelism, right? Uh to to be able to serve larger and larger models while while maintaining uh more uh consistent uh SLA and experience for our customers. Cool. Um I will go through a quick demo of what the what the workshop will look

**[8:08](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=488s)** like just so that we um everyone gets an idea. Um and I'll try to be super quick given the Okay, so if you guys Oh, one thing I would recommend also, uh as you guys start building, if you can connect to a hotspot, I've found hotspots to be better. Um if it's available to you, uh the Wi-Fi in the conference may or may not uh have what you need. But the the first step will ultimately be to uh pull a repo from GitHub. Once you have a repo, we'll we'll share a QR code as well to get there. But once

**[8:57](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=537s)** you have it downloaded, ultimately, um once you have UB set up and follow the repo, we're going to launch uh Jupyter Lab. So this is going to run locally on your laptop. Um and then there's two notebooks that we'll be going through. One is a deploy notebook. This will actually deploy your your quant deployment onto onto the cluster and allow you to interact with it. Um and then there's a tune uh notebook. Um so we can start here and I'll and I'll just show you. Uh I recommend as you go through this to to read through it and try to understand what's happening. Uh but the idea is we want to make this as easy as possible, right, for you guys. Um you know, especially if Kubernetes is a new thing, it it may sound a little a little complicated, but this Jupyter notebook really is intended to just run cell by cell. Um and then get the output from it. Um

**[9:47](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=587s)** And what we're what we're we'll get into a little bit more, but what we're deploying uh we're using KServe, which is like a popular uh framework for delivering uh Kubernetes AI compatible endpoints in production. Um and an SG Lang as as the engine to actually serve serve the model. Um yeah, and then this is the the manifest of of what it will look like. Um I am actually running it against an AMD cluster. Uh but the only difference in mine is it's just an accelerator. All the code accelerator and in a container, right? All the code, whether you're deploying on uh video or AMD, is intended to be like just a one line change. Okay. So, running this, we see our client server is ready. How is that?

**[10:49](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=649s)** Does this look a little better? Okay. Only thing I'm showing is that we have a a running model. And then here, we're sending a a quick request to chat with it. And here we go. We got a response for the model. Um now this next one, we are uh just asking it a reasoning question. Yep. No 20 is not prime. So, we see we got 205 tokens per second on the MI355. Uh and it it took uh 716 milliseconds to to get the first response. Um so, I won't go through every block here, but by the end of it, right, you can kind of see that uh what the the models or what the notebook's intended

**[11:37](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=697s)** to do here is to show you the difference between serving one user, uh batch size one fund engine, to going all the way up to 256 concurrent users as well. And so, you know, when you're serving inference production, the idea is you're constantly doing this this tradeoff analysis of how many concurrent requests can you serve given your your SLAs, right? And so, we're constantly looking at things like time to first token and then the time per output token. Uh naturally, as you increase concurrency, you are going to get more throughput out of your servers, but that comes at a at a cost of higher SLAs. Um and yeah, I mean, I think it make a lot more sense if you guys went ahead and started building. So I'll go back to the slideshow and let Raul take it over and walk you through how to get started. >> Can you guys hear me? All right. Who is

**[12:31](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=751s)** excited for new quad SG Lang today? All right. How many of you have deployed SG Lang inference engine on your laptop or any open source inference engine on your laptop? Picture of hand. One, two. Not many. Okay, keep it keep it up. Have you guys deployed inference engine on multiple GPU accelerators? Just one? NVIDIA, AMD, right? So what just Martin showed is the deployed manifest that you need to be deploying on NVIDIA. The intention here is to be able to deploy the same manifest on NVIDIA, Martin demoed AMD, and then to be able to tune

**[13:20](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=800s)** uh some of the steps such as prefill and decoding. How many of you are aware about prefill? What is prefill and decoding? Okay, a few. Okay. Jupyter Notebook helps you to understand what is what is prefill, what is decode, and why it is important. Um so what you're going to be deploying, what what you're going to be doing is, you know, three things: deploy, benchmark, and tune. And then uh Jupyter Notebooks are available. If you want to use those Jupyter Notebooks later, you can use it. Oh okay. So this is just a high level. The question is uh Martin talked about uh Kubernetes and uh so what you see on the on the left is your laptop. Okay? Your laptop will have cube cuddle. Okay? And Jupyter

**[14:12](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=852s)** Notebooks. You're going to be starting your Jupyter Notebook. And uh you know, you're going to port forward. Port forward essentially connecting to the cloud. That's it. So far with me? All right. On the On the left side is your Kubernetes cluster. Okay? And within Kubernetes cluster, you're going to see two things. One is KServe and second is a pod. How many of you are aware about what is a pod? A few. Okay. It just a container to isolate your environment that you can deploy on a Kubernetes cluster. So today you're going to be deploying inference engine on your pod. So we have H200s and you're going to be deploying pod and

**[15:04](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=904s)** that pod is basically using one GPU, one GPU for each one of you. What do you think? All right. H200. I I was at I was at KubeCon and there was this term everyone was using GPU poor. Have you guys heard about this term? GPU poor. Are you GPU poor? That's what people were asking and I'm like, yeah. Yeah, but we got some GPUs for you guys. Anyways, uh so moving on. Uh so KServe is basically helping us to There are two services and by the way, I'm explaining this because I want you to understand it as well. So there are two things. One is LLM inference service that literally helps you to deploy the H2O LLM engine. And then there is second service, storage initializer. It is helping you to deploy

**[15:52](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=952s)** model weights. You guys are familiar with model weights, right? All right, perfect. Great. And then this is your pod and in your pod you're going to be deploying 3. So that's your pod name. And you got like one H200. So H200 got 141 GB memory. Okay? And uh you're going You're going have H2O LLM server. I have displayed the image, H lang image that you're going to be deploying and the GPU and what is the node configuration. So for it me All right. All right. So before you start, so this is where we're going to get into the workshop mode, okay? So you got your passcode. Anyone missing the passcode?

**[16:42](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1002s)** Raise your hand. Okay, perfect. So this passcode is basically allowing you to connect to the Kubernetes cluster that I showed you earlier. Okay? And the question is how? And the answer is here. So there are three things you need. First, uh UV tool, cube cuddle, and Git. And then post 5 to 15 minutes, we're going to be helping you to connect to the ClueSo developer hub. You can use this QR code or just use Google and search for Cruso uh developer hub. First or second link should should pop out. So I'm going to take a pause. You guys should be entering into the workshop mode now.

**[17:33](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1053s)** that you need to basically flow the ClueSo developer hub repository. Yes. >> So all you need to do is uh just clone the repository. >> Yeah, clone the repository. That's like step one. Please raise your hand if you're not

**[18:22](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1102s)** able to clone. All we want you to do is just clone the repository. >> Sessions are started. >> How many of you have cloned the repository, can you just raise your hand? We will wait for a couple of minutes. Yeah. Yeah, this is the important step and afterwards everything is going to be smooth, okay? And if you're having trouble with your Wi-Fi, connect your >> So you might need a UV to be installed

**[21:28](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1288s)** in your uh laptop. So just make sure that you install UV. >> Yeah, so Git, UV, and KubeCtl are our three requirements uh for for the labs to run properly. Git you should have. Uh UV you may or may not have depending on how much you work with Python. Um and then KubeCtl is used to interact with the Kubernetes API. Yeah, and if you are on Mac, brew install KubeCtl, brew install UV. Uh your favorite package manager should be able to find these.

**[22:17](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1337s)** >> Anyone need help with uh >> So once you do git pull uh and then read the instructions uh Now let me open the >> Any issues here or

**[23:33](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1413s)** >> Okay. How many of you are on this page? Or not on this page? Once you're on this page, you should be good to go. Then just follow the instructions here before the session. Uh and then the next one is login to your Kubernetes cluster. So this is where your password So we gave you the password, right? So you're going to be using your password here. Just replace this passcode with your sheet or the password that we gave you. And then >> Hey. >> once you execute this step, that should

**[24:20](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1460s)** launch Jupyter notebook. >> Are you doing fine? >> Okay. Anyone still >> Git? Git pull? I can help. Don't be shy. >> Everyone of you are able to login? >> Okay. Yeah. All right. So, uh once you're here, you should just start like, you know, first 5 minute of the session is basically able to connect your Kubernetes cluster. I see some of you have already opened the Jupyter notebook. So you should just start uh executing the steps. So once you launch, you should see some

**[25:07](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1507s)** you should see this first deploy Jupyter notebook. And then you're going to just start reading and then start executing the steps. If you have any questions uh or if you're stuck, let me know. Oh, no, that that's fine.

**[27:16](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1636s)** >> It It was not specifically for LDM, it's general Kubernetes. >> So it doesn't like >> You need to use like Yeah, reverse proxy. >> Yeah. >> Envoy proxy or NGINX ingress, that kind of. >> So yeah, you should >> I'm saying if you have like 10 models, you can define your KServe spec file to forward to specific pods based on the request URL. >> I'm curious like why >> Just for simplicity. This is just to show LGM

**[29:16](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1756s)** >> All right. >> Okay. Um we know some of you guys are

**[30:13](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1813s)** getting SSL cert errors. I guess one thing that I would just recommend trying is if you are on a VPN, maybe try disconnecting. Cuz um uh the idea is to pull a a gist from GitHub and for some of you it's working. It looks like some of you it's failing. Uh Maybe show of hands. How many people has it worked for? >> What? >> The you you >> pulled the the password? >> Yeah. >> You you ran launch successfully? YouTube too? Okay. >> Yeah, exactly.

**[31:58](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=1918s)** Yeah yeah. >> Okay? Are you able to log in for the post? Anyone of you? >> Yeah. >> Yes? Okay. >> working with it. I know that that was shared? Anyone uh

**[34:46](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2086s)** got stuck? Please raise your hand we'll come. Okay, one. Okay. Anyone else? >> It will take couple of minutes. >> Uh around right. Yeah. Yeah yeah.

**[36:58](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2218s)** >> Yeah, yeah. I get the work around. Perfect. >> Yeah. >> Oh, there you go. >> Yeah. >> Yeah.

**[39:12](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2352s)** >> So how you say still So >> Yes.

**[42:35](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2555s)** >> Oh, yeah. Okay, perfect. Yeah, while it comes up, you can just It's not ready. Yeah, you can >> All right. Uh I know you guys are trying

**[43:34](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2614s)** trying to run the Jupyter notebook, but just to set context, what you're doing right now is deploying the H-Lang using Kubernetes, okay? So I know you can run those steps, but you also want to follow what exactly you're trying to do, right? So deploy the H-Lang point forward, okay? And then you are also interacting with it. That's your deploy step. >> The the last step of the first Jupyter notebook has you build a chat UI with the quant model you deployed. So this should be your your Gradio post. >> That's a good question.

**[44:42](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2682s)** Yeah. Yeah. LMM could be other options. So >> Like a single >> It can control multiple nodes, you need like >> Okay. >> Because >> But if I have a >> Yeah, because you can create multiple outputs >> Yeah. >> Because is like >> But it cannot control different >> That is correct. Because each provider brings up with their own stack >> Yeah. >> and networking or the drivers are different. So

**[45:33](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2733s)** So this is not like >> It's not routing >> No, so that's going to be your part of the Right. Yeah, S2N is basically >> This

**[46:27](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2787s)** >> So that's going to be part of your Exactly. Exactly. But you can bring your own let's >> Yeah, that's the >> So you can you can add a connector. >> So the idea is right? >> So offloading it's not exactly the CPU,

**[47:27](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2847s)** you can call them like host. So you got the GPU, DRAM, so it's it's a it's a different Turing but GPU than you got host memory and then you got >> So that's like >> That is correct. That is correct. And if you go to the tube, there is a high cache, the hierarchical cache that excellent words. You can try that. >> Yeah, so every time you like

**[49:25](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=2965s)** >> Um. >> 我在 剛 打 下來 這個

**[53:06](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=3186s)** >> What she want to do? >> This one. >> Yeah.

**[57:33](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=3453s)** >> Yeah. >> So I just

**[60:54](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=3654s)** Should I Should I Should I [laughter] >> All right. Uh just quick update. Uh you know, I have built this leader board where I can see how you guys are doing. So I see there are only 40 submissions. That means pretty solid. It looks like most of you are good.

**[61:44](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=3704s)** And uh and I also have another leader board where I can see what was the baseline and what T99 T99 TTP you brought. So I see JCM. I don't know who that person is. Can you just raise your hand? JCM. Oh okay. Oh, there you go. So this is the ranking. You can ignore moving. Yeah. Yeah, and uh yeah, this is just fun. Um and by the way, this has nothing to do with uh your optimization. It has something to do with uh your GPU and you know, what what is that thing? What is the concurrency? There are a number of variables. Um So this is just a leader

**[62:33](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=3753s)** board. Questions on this? I'm going to keep it open just for follow. What's that? Oh, zoom in. >> Who's JCM? JCM, you've you've gotten through the second two numbers. I see you you have a an entry for changing the KB cache to FP8. So just from changing the KB precision, you got 10% improvement, right? In your total in the system. Okay, and I was I was chatting with some

**[63:23](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=3803s)** members of the audience here, and I realized that this may be a little nebulous, like what are what are you guys actually interacting with? Um and I realized we didn't show you like the actual fruits of the cloud. Um so maybe I'll just go here and real quick, uh right now everyone is interacting with this Kubernetes cluster that's running in Iceland. So it's powered 100% by hydro. Oh, make it bigger? Yeah, yeah, yeah, yeah. Okay. So here is uh the Iceland. There's a node pool of eight Nvidia H200 machines. So we've given everybody a namespace and quota for one GPU, but everybody is ultimately scheduling pods, these Kubernetes workloads, against this Kubernetes cluster. Um and there's eight nodes in here, right? So eight 8 * 8 = 64 total GPUs in

**[64:13](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=3853s)** the cluster. Um and then, you know, within within our cloud console, you can go and see the topology of how those nodes are spread up within the fabric, the Broadcom Infinity fabric, and also get to see the the metrics. So in the last we we see you guys are cooking, right? Like in the last hour, see a lot of teraflops going up in the cluster. So uh this is good to see. I I would love to see this like maxed out and everybody can get all 64 GPUs. That that would be that would be really cool. Um but yeah, if anybody >> I live in Seattle.

**[68:38](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=4118s)** >> Uh well I'll work you >> You what? >> I I work Oh nice. Yeah yeah. I I myself >> Yeah. Yeah.

**[71:52](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=4312s)** >> Okay, everybody. I think we are starting to get some close close to the end of our session. Um walking around, it looks like most of you have been able to complete through all if not like at least at least the first Jupyter notebook. Um so thank you all for for coming. And then we're just going to finish it up with some some closing thoughts here. Uh but this this Jupyter hub, you guys can feel free to take it home and keep playing with it. We will keep the cluster live till end of day tonight, frankly. Tomorrow will definitely be destroyed. So if you guys want to keep playing with the cluster, um explore Kubernetes and just like run run some commands, get try to get a a larger one deployment or a different model deployed, like encourage you guys to play around with it. Take a look at both Crusoe and BenSg lang documentation

**[72:40](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=4360s)** here. Um I don't know if we'll be able to share this, but you know, your your agents and and a Google search will will go a long way. Um and also, you know, we were talking about like compute more. You know, what if what if, you know, not everybody's going to be able to come in and get eight H200s and 64 GPUs on on demand on Crusoe Cloud. This is truly a unique experience we're able to give you guys. Uh but let's say you don't want to actually pay for a GPU and host things with SGLang yourself, uh we also have Crusoe serverless, right? So if you just want an API key and test different frontier, open source, American and and Chinese models, uh fine tune them and and deploy them on dedicated compute, uh you can do that today. Um and I I did this kind of last minute, but if you look up like Crusoe cloud uh

**[73:30](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=4410s)** sign and request like encourage you all to to go create an account and and get started with with the platform. And lastly, if everybody could actually pull up their phones real quick and and take a take a photo of this QR code. Uh it is a workshop survey. So if you could please leave your honest feedback, tell us what we did well, what what you would like to see in future workshops, uh what we you would like to see improved. You know, we we love your feedback. >> Yeah, just one thing, once you sign up, we can give you some free credits so that so that you can try and reserve cloud. So reach out to us. Okay? Don't just sign. And please leave the feedback. It's

**[74:17](https://www.youtube.com/watch?v=kJ95bsLYA5c&t=4457s)** going to be, I promise, less than two minutes. It helps us. >> Thank you all for your time again, right? But uh there's technically like five minutes left, so if any you have questions, want to chat, please come come introduce yourself. You know, by myself and my colleagues are here for questions. Hope you all enjoyed the workshop. >> Thank you guys. [music]
