---
id: aaqYVR_fems
title: "OptimizationJob: Hyperparameter... Aniket Shaha, Nutanix & Ricardo Aravena, CNCF / Nunchux AI"
slug: optimizationjob-hyperparameter-aniket-shaha-nutanix-ricardo
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 17
published_at: 2026-11-20T20:06:08Z
video_id: aaqYVR_fems
url: https://www.youtube.com/watch?v=aaqYVR_fems
youtube_url: https://www.youtube.com/watch?v=aaqYVR_fems
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# OptimizationJob: Hyperparameter... Aniket Shaha, Nutanix & Ricardo Aravena, CNCF / Nunchux AI

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `17 min`

[Watch the recording](https://www.youtube.com/watch?v=aaqYVR_fems) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

OptimizationJob: Hyperparameter Optimization at Scale with Kubeflow Trainer - Aniket Shaha, Nutanix & Ricardo Aravena, CNCF / Nunchux AI

Hyperparameter optimization (HPO) is often what unlocks a model's real performance but as training scales to distributed, multi-node, tuning it efficiently becomes a real bottleneck. OptimizationJob is a new CRD that brings HPO to Kubeflow Trainer by running each trial as a TrainJob. So each trial is a full distributed training job - multi-node, multi-GPU, any framework (PyTorch, DeepSpeed, JAX), gang-scheduled on shared clusters. You define your search space, algorithm, and budget in one resource and the best trial surfaces right in the job's status. With multi-objective optimization, pruning, and early stopping on the roadmap, this talk goes deeper into the design decisions and tradeoffs behind OptimizationJob so you leave knowing both what it offers and how to build modern HPO on Kubernetes.

## Transcript

*1,626 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=aaqYVR_fems&t=0s)** Thanks for coming. Um, excited to be here to talk about uh a new feature from KubeFlow uh from the KubeFlow trainer. Uh, hyperparameter optimization support of first-class citizens uh support for for that feature. So, uh here quick quick show of hands uh uh who here has actually tuned hyperparameters on Kubernetes? Uh, just a few hands there. So, okay keep your hands up if you really enjoyed that. Okay, so this is what this talk is about. So, that feature that will help you um make your life easier. Uh, so we're going to we're going to talk about optimization job, the CRD.

**[0:48](https://www.youtube.com/watch?v=aaqYVR_fems&t=48s)** The the new CRD in KubeFlow. It's a new API. Uh, it's a KubeFlow trainer that runs hyperparameter tuning for you. Uh, it's it's right inside that trainer, so there's no second system. Uh, we'll cover why, how, and show it running. Uh, a little bit about myself. I'm Ricardo Aravena. I I run AI infrastructure at a company called Nunchucks. We do AI inference. Uh, I'm also on the CNCF TOC and I come from the platform side. So, I'm the person who keeps the GPUs busy and also the person who gets billed when they actually sit idle. Uh, and my co-speaker is Aniket Saha. He's in the video. He's not present here, but you'll see his demo or the demo of the

**[1:36](https://www.youtube.com/watch?v=aaqYVR_fems&t=96s)** feature. All right. So, let's start uh with why this really matters. Um, tuning is very expensive. Say you got like three hyperparameters and you want to to try four values for each. Four times four times four that's that's 64 trials. Now, say each trial is H-GPU job and it runs for two hours. You do the math and you're at about a thousand GPU hours just for This is just for one tuning run. And every one of these trials is a full training job. Uh so whatever runs them should do the things really well. It should use the training stack you

**[2:23](https://www.youtube.com/watch?v=aaqYVR_fems&t=143s)** already have, so nothing new. It It should make it easier. And it should tell you which trials is is actually winning while that that tuning is actually running. So in real time. So So you know what's happening, right? Okay, so here's what that has looked in the Q in Q flow until now. So um on the left is your training stack. You have train job, the trainer controller, uh runtimes, job set, and K Q. And on the right is what you add for tuning. That's That's Cative, right? It wraps your train job in an experiment and trials. And it brings its own controller, web hooks, suggestion service, metrics collector, and a database and a UI.

**[3:13](https://www.youtube.com/watch?v=aaqYVR_fems&t=193s)** Now Cative works, right? And lots of people run it, but it's two installs, two APIs, and your metrics live outside your job. For a platform team or platform person, that's two things to upgrade, to manage, to get page in the middle of the night at 2:00 a.m. So we don't really want that. So for this new feature, we didn't actually throw Cative away and start from the beginning. Uh this is really the next step in in Cative. Cative has been around since 2018 and it's grown quite a bit. Last year, it could even run a train job as a trial. But the one that really changed things is this uh specific cap uh cap 2779. It put training metrics right in the

**[4:02](https://www.youtube.com/watch?v=aaqYVR_fems&t=242s)** train train job status. And once every train job reports its own metrics, tuning doesn't need its own system. It can live inside Trainer. That's optimization job, the the the main feature here. That's CAP 3562. Same suggestion engine, train job native API, and the AutoML uh working has merged into this uh working group training. With that, I'll hand it over to uh Aniket and he he's going to explain how this really works. So I'm going to go and play a video. >> It gets the trial

**[6:21](https://www.youtube.com/watch?v=aaqYVR_fems&t=381s)** which then writes the data straight to the And then the controller reads those and updates the It triggers every solution. When it triggers, it first reads the latest Next, it evaluates When it makes a decision is the based on that Finally, it sends the new trials to the and the

**[7:28](https://www.youtube.com/watch?v=aaqYVR_fems&t=448s)** Second, Uh thirdly, Next, >> for the training of the time.

**[8:17](https://www.youtube.com/watch?v=aaqYVR_fems&t=497s)** We set the priority to maximum in this case and then we do the compounds instead of putting numbers we say trial somewhere and trial three which means We know that Inside the We push our final Now let's We can find this

**[9:17](https://www.youtube.com/watch?v=aaqYVR_fems&t=557s)** Research algorithm then sees those results Yeah on we done Now after all the results Because this is entirely When I run the same Find that in the screen A learning rate of and the max width of 10 Each In this

**[10:08](https://www.youtube.com/watch?v=aaqYVR_fems&t=608s)** We just have to >> on the left All right, so yeah that was the demo.

**[11:49](https://www.youtube.com/watch?v=aaqYVR_fems&t=709s)** So to close that demo notice that you didn't see no or you didn't see database no metrics collector no second UI just train jobs and just one more controller. So now back to the platform side because somebody has to really run all of this. So trials are just trained jobs. So they reuse what you already have. That means runtimes, job set, GAN scheduler etc. If you use KQ, put the queue name label in the template and every every trial gets it. Each trial is queued like any other train job.

**[12:35](https://www.youtube.com/watch?v=aaqYVR_fems&t=755s)** And on the right, parallel trials is four, but the queue only has room for two. So two runs or two run and two wait. And here here's the the gotcha. The the waiting ones still count towards parallel trials. The suggestion part actually runs outside your quota. There's no metric stack to run and if you're air gapped, you mirror exactly one extra image. And that's suggestion- optuna version 0.19. Okay, now the honest part. Phase one is small and that's on purpose. It's random search with one objective. If one trial fails, the whole job fails. Both feature gates optimize optimization

**[13:26](https://www.youtube.com/watch?v=aaqYVR_fems&t=806s)** job and train job status are alpha right now and they're off by default. So status keeps only the the last metric value. So if you want full training curves, parallel is something like MLflow. And right now it's YAML only and the SDK is still in design. So we want to have this like full notebook experience, easy for data scientists and machine learning engineers to learn or to or to use it. So this shipped in trainer 2.4 which just came out. So honestly, this is the best time to try it, break it, and tell us why it broke. We'd love to hear what what you have or what how you can use it.

**[14:15](https://www.youtube.com/watch?v=aaqYVR_fems&t=855s)** And then we we can take that feedback in and incorporate it into fixes and improve the project. So where does this actually go from here? There are three buckets. So we have smarter search and that means like by using search, early stopping, online metrics, and multiple objectives. Then uh we have some more resiliency as so tolerate fail trials, uh keep trial history. For example, survival suggestion uh service restart and mutual TLS. And also we want to make it easier to scale. A Python SDK which I mentioned earlier that we're the user experience for data scientists or machine learning engineers will be

**[15:02](https://www.youtube.com/watch?v=aaqYVR_fems&t=902s)** very intuitive. So you just call something like train trainerclient. optimize like Python code uh plus share setup across different trials. Now this is a direction but not actually the dates. But if any of you oh this is your problem, you know that that you know trying to figure this out, come talk to us. There's a trainer call every two weeks in the community and we're in the Qflow trainer CNCF Slack. And that's it. Yeah, thanks. And the docs are on trainer.qflow.org or just scan the QR code. Uh we got a maybe a couple of minutes if you want to ask some questions, we'll we'll love to

**[15:49](https://www.youtube.com/watch?v=aaqYVR_fems&t=949s)** take anything that you may have. >> Any questions? >> Hi, I saw on the roadmap the upcoming MCP integration. Can you talk more about that? >> Maybe you you can talk >> Hi. Uh so could could you repeat the question please? >> Uh the upcoming MCP integration. >> Yeah, >> so I think >> And the reason I ask is I I think a lot of these jobs are likely to be kicked off by by someone in a terminal in cloud code or something like that. Um so I think MCP is an important direction to go. >> Yeah, yeah. So I think um so we have a initiative within Kubeflow, the MCP Kubeflow initiative. So I think the

**[16:38](https://www.youtube.com/watch?v=aaqYVR_fems&t=998s)** answer is to actually work directly with the integration. >> Uh yeah. Oh sorry. Sorry, sorry, sorry. [laughter] Uh hello, hello. Yeah, great question. Actually we have a Kubeflow MCP server, the one that I mentioned in the beginning. So it integrates with Kubeflow SDK which allows you to kick kick off optimization job which basically agents can already work with optimization job to spin up those trials and get the results. So it's already there. The question what should be the next tools for us with MCP server. Yeah, but like the guys working on right now to migrate from Katib API to optimization job API so I have this native integration. Yeah, but skills and MCP server they are they are to you know to to let agents work with it. >> Thank you very much.
