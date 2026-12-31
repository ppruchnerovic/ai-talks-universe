---
id: 2yL0MY5xNHI
title: "Dynamo and SGLang: Scaling Agentic Inference and RL Rollouts | SGLang Summit 2026"
slug: dynamo-and-sglang-scaling-agentic-inference-and-rl-rollouts
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: []
channel: "LMSYS Org Official"
duration_min: 24
published_at: 2026-12-08T00:21:19Z
video_id: 2yL0MY5xNHI
url: https://www.youtube.com/watch?v=2yL0MY5xNHI
youtube_url: https://www.youtube.com/watch?v=2yL0MY5xNHI
tags: []
topics: ["Agents & orchestration", "Enterprise adoption & strategy", "Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Dynamo and SGLang: Scaling Agentic Inference and RL Rollouts | SGLang Summit 2026

**Speaker not identified**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=2yL0MY5xNHI) · [Conference site](https://www.lmsys.org/)

## Description

Ria Jain, Biswa Ranjan Panda and Hyunjae Woo trace an RL rollout through SGLang, NVIDIA Dynamo and Miles. They explain how the Rust frontend changes the request path, how Dynamo routes requests to workers that hold their KV cache, and how ModelExpress updates policy weights across regions.

Chapters
00:00 Connecting Dynamo and SGLang
02:14 The Rust frontend’s request path
05:54 Running Dynamo as a sidecar
08:27 The RL training loop with Miles
09:49 Routing a turn to its cached state
12:31 When KV pressure limits the fleet
13:59 Recovering from a failed worker
16:27 Swapping weights during rollouts
18:29 How ModelExpress delta refit works
21:17 Installing a new policy on rollout workers

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*2,831 words · source: supa (en, exact timings)*

**[0:09](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=9s)** Hi, everyone. I'm Ria. I'm a deep learning algorithms engineer at NVIDIA, and today I'll be talking about some of the work that we've been doing with large-scale, high-performance inference, uh, on NVIDIA TensorRT, and some of the integration with SG Lang, some recent collaborations that have been going on for the past couple of months. Uh yeah, so we've also been working on helping them build out their front end. So this is a image of what the front end used to look like a couple of months ago. So SG Lang's like legacy front end was a Python front end, so they have their tokenizer which talks to the scheduler and the back end, which was where the model was executed. Um the key point is is there's a lot of different paths through the front end. Um Python originally exposed all of its functionality over HTTP. So any sort of client that was connecting to the SG Lang engine could reach these different

**[0:56](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=56s)** HTTP endpoints with those various own set of endpoint handlers. Uh and then later on when the Python front end was integrated with gRPC as a second protocol, it followed a completely separate path for its own listener and adapter. Um and also later on due to performance issues uh the SG Lang team wanted to bring up the Rust front end. And so this is kind of project that the SG Lang team has been working on for a minute now. Uh and it only integrated with HTTP. So uh in general, this kind of design ended up bringing a few limitations. So as you can see, there's a lot of different paths and different types. So as people start contributing to SG Lang and adding new features, new model support, new flags, uh especially because there's lots of different things now going on in the inference space this is a bit of a messy design and can be hard to unify what things look like in the entire

**[1:44](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=104s)** front end. So you can imagine something as simple as a generate request might look different between a Rust HTTP client and a Python gRPC client, which just makes it a little bit harder for maintenance and as a developer kind of adding features. Uh another key limitation is that gRPC didn't integrate the Rust front end. So um because Rust is performant, it's nice to have gRPC integration. So this is kind of where the design team got involved um and kind of wanted to help design the Rust front end, especially because Rust is intended to be more performant. And so we worked really hard with the S G L A team to come up with this new design, this kind of multi-protocol integration uh where you have both HTTP client and a gRPC client um largely re-using the Rust front end logic. Uh so there's a couple of key components in this design that we worked

**[2:30](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=150s)** with the S G L A team to design. The first is this API.v1 proto. So the S G L A team spent a lot of time refactoring what their contract kind of looks like and coming up with a a set of uh types and functionalities to expose to any client uh organizing this into a proto that's kind of comprehensive and can be used all across the Rust front end. And so because gRPC anyways works over protobuf, this naturally defined what the contract looked like between the gRPC client and the engine. Um the other thing the S G L A team did was also enforce this across the HTTP client. So rather than having these loose JSONs floating around in the Rust front end, they're now a little bit more strongly typed, which just kind of helps the design um and cleans things up going forward. This also means that protocol specific processing and logic is kept very

**[3:18](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=198s)** minimal um and just kept to what needs to be done for differences between HTTP and gRPC. Um and finally the key front end and request lifestyle lifestyle stuff is shared. Um and so this means certain semantics around cancellation, queuing and all that as well as tokenization is shared between both protocols, which just from a development and design perspective is just kind of what things should look like. Um and yeah so the key I guess takeaway here that we collaborated with them with is dividing the S G L A API contract. Um so now this is a single source of truth, API.v1 proto kind of defines what the S G L A engine should expose. Um and I previously kind of talked about how this integrates with the Rust front end, but it that also integrates with the Python front end and kind of unifies what types and functions look like across both.

**[4:06](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=246s)** And so it defines a standard gRPC service contract that exposes kind of everything that an external client would need to run with SGE Lang, so that it covers generation and serving, control, pipe hash management, and also metadata and discovery. So all sorts of things you would need to run a very simple deployment or something even more complex that spans multiple nodes or multiple DP rings for instance. Um and yeah. So as on the Dynamo side of things that video we would consuming the Rust front-end and helping to clean up what these functions look like and define what this uh contract looks like. And so the nice thing is this is now published and available on crates.io. So any kind of the external gRPC client can uh just directly pull this crate that now SGE Lang defines and exposes publicly um and run with SGE Lang. So moving on to the Dynamo side of

**[4:53](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=293s)** things um Dynamo just as a quick primer is a high performance distributed inference framework and it sits one layer above all the different inference engines. Uh it's kind of nice because it adds uh data center scale functionality and orchestration such as KV cache routing or auto scaling. And traditionally when Dynamo was first integrated with SGE Lang this is kind of what it looked like. So the Dynamo front-end would capture some sort of state of what the different SGE Lang workers look like um and when actually running an SGE Lang engine it would fully wrap that engine in the process. Um and so as you can see it's a little bit messy and there's no clean like interface between the Dynamo worker and the SGE Lang engine. Uh a lot of the communication happened over internal APIs. So for from the development side of things if SGE Lang changed what that API looks like things would be really break on the Dynamo side. Or for

**[5:41](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=341s)** instance it's pretty common for people to have their own customizations added on top of SGE Lang. Um and so if something breaks and not all send doesn't work with Dynamo you have this very messy integration which is why recently we've been trying to move towards this sidecar approach. Um and so this is kind of a new way we've been building out Dynamo, the Dynamo sidecar. It's currently experimental but basically it runs as a separate CPU only Rust process that runs right alongside the S3 link engine and all of that communication rather than happening over internal APIs that happens over this public native gRPC api.v1 interface. So in general you get cleaner integration and better process isolation. Um yeah it's a lot easier to deploy rather than having to run Dynamo with S3 link as a Dynamo maintained command. You can run the original S3 link server however you already run it and then run

**[6:29](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=389s)** the Dynamo sidecar as a separate process right on top. And it can be even as simple as just adding this CLI flag to your existing uh S3 link module Uh and another key benefit that kind of comes almost for free with just switching from the Dynamo in process version to this Dynamo sidecar is we also see a performance benefit just because the old version of Dynamo used the rust for for the Python front ends and the new method uses the rust front end. So it's kind of a nice perk switching to the Dynamo sidecar. Uh yeah that's kind of an overview of some of the recent work we've been doing with the S3 link team uh and some refactors on the Dynamo side. Thanks. [applause] >> Thank you so much

**[7:17](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=437s)** Everyone this one part of the Dynamo team and work on large scale Today I'm going to walk you So whether it's difference or RL training both of them have similar bottlenecks because underlying machine whether it's RL training So let's take a look at one RL training step. So in general about 70 to 90% of the wall clock time is spent on rollout generation. Rollout generation is the multi-step and it also shares some of the bottleneck with a large scale Now let's look at the serving layer for rollout

**[8:05](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=485s)** for RL frameworks. So you can see in the middle And we bring performance from the trainer The and which sends those requests which

**[8:54](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=534s)** and whenever there is a new weight update from the It publishes it through which is used for fast model weight updates. Now, let's look how this works into the So, there's only one flag which And we have kept the the generate weight update exactly same. This the life cycle of a single request. So, so whenever a the KV router routes the request to the

**[9:43](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=583s)** and streams back any responses through And in front of that, we have KV which keeps track of all the KV blocks cached across all the the So, if you have a cluster with thousands of they send the KV events and Dynamo router keeps track of them, and its primary task is to route a rollout request to the appropriate worker so that we can maximize not overloading any of the workers. So even if the samples of like one rollout prompt will stay together and

**[10:32](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=632s)** brand new sessions request, they go to Now let's scale it out to planet scale. So as RL training workload scales out, we we need it might not fit within one cluster. We might have like GPUs across multiple cluster which are deployed in different geographical So we have developed a global router which gets all the cache summary both from each of the data centers and it's in a way similar to the local cluster that we have seen in the previous slide, but it's it considers the entire worker pool across multiple data centers

**[11:23](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=683s)** as a single unified pool and the cache never moves one single data center, but for each rollout prompt, global router decides which data center to forward the request to based on the load and the cache summary So this helps us scale it beyond one single cluster to multiple cluster required across Now why this is important for a RL training pool? If you can see if we have, for example, in this case shown there are four different data centers and the apex center has older GPUs. So every RL training step requires all the rollout to be completed before we can proceed to the next step. So in that case, once straggler on the

**[12:12](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=732s)** halts the the RL training steps >> And with Dynamo global we've now considered the four different data centers as a single global pool of workers. And as you can see it brings about one third it brings about one third shorter All this is assuming the KV cache fits a But what happens when we increase the number of concurrent Along with that the if KV cache memory increases and it might exceed the the SPM memory capacity. In that case, we have four different strategies based on where exactly you are in that. You can see that as

**[13:00](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=780s)** the trajectory increases, the KV cache hit rate is is flat until the trajectory is, and after that, there's a huge. So, among these four, I'll talk about one of the clever tricks, which is KV cache offloading. As you can see testing high cache enables us to move the KV cache across multiple tiers starting from GPU memory, host memory to this. And Dynamo KV router is aware of the tiers. It knows where each for each of the blocks it knows which tier holds that particular block. And based on the the tier speed like given full credit full credit for GPU memory or like a partial credit for host memory for

**[13:49](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=829s)** smaller credit. And based on those information we now give to particular workers. This allows us to stretch beyond the the CPU's SPM memory. Now the next challenge that we see during this large scale is failures. With thousands of GPUs and each RL roll out taking many hours we need to ensure fault tolerance. So a worker dies during a roll out, we might use all the KV cache sitting in that worker. So, Dynamo does a smart thing where we want to keep track of all the tokens that we have generated and we migrate that particular session to a new worker. And by that way you get to keep all the

**[14:38](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=878s)** tokens that you have generated and not lose that lose the tokens. So, when a worker fails, Dynamo will spin up a new worker and it will give a route each of these requests to that new worker. So, that way you don't lose the whole roll out, rather you just lose one token and the request can be migrated. So, based on the failure a request can either be fully rejected or we can or migrate into a different worker or we can cancel it the result frame of level level. And if a worker crashes, then we'll pick up a new worker immediately. But the challenge with RL training is we need to ensure that

**[15:27](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=927s)** this new engine has the latest or the current model policy. So, we have a Dynamo component called Model Express which enables with which which was a challenge by copying the CPU the weight of the model from its peers in a So, now RDMA based quick transfer which helps reduce worker start button. And Dynamo puts that only the only after model version has been Yeah, in this screen I'm showing that

**[16:15](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=975s)** the top row is how mines uh So the top different states of So when one was the update of We do not route requests. We do not route the infinite requests for worker and between the pause and resume steps. And model express is the central which helps update a new worker with model policy. So whenever the trainer in general without the trainer will push the model weights

**[17:03](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=1023s)** to all the engines. And if there is a slowest engine and we block the model update. So where model express helps is the trainer can push So instead of the blocking with model express enables all the engines to pull the model weights and based on based on exactly which export layers based on the tensor parallelism and export parallelism each engine pulls only the relevant weights and and and which which helps us increase the time to push a new weight. Case of

**[17:49](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=1069s)** we have seen a in model weight transfer. And there are three different ways that we can push weights. One is through trainer to worker. Secondly, we can a worker can weights from its peer. And thirdly, the In terms of I think the delta weight update facing and I'll hand it over to >> I I you were in the last video. >> Okay. So, I don't know. Yeah, >> There's a quick sequence diagram of by

**[20:47](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=1247s)** explain on trainer side. So the trainer side will update will send the weight and the actual storage. And then once that's all done. We also support full checkpoint allow users to full checkpoints so that Roll out side is similar you fetch you get the from the storage and then you can

**[21:35](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=1295s)** construct it by It's just This is pretty interesting. The roll out side when replica either comes up or wait and first looks for the peer is running the same If it does that the delta reconstruction download from the storage which is straight gets from the If not the storage quickly as well. And we also support applying like full chains of deltas like replica and we we allow the applying deltas here replica is coming new then we support applying from the latest

**[22:51](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=1371s)** >> Also on top of this And besides the cross regional And please check it out

**[23:46](https://www.youtube.com/watch?v=2yL0MY5xNHI&t=1426s)** [applause] Thank you everyone for joining our table
