---
id: qxQia43QS9E
title: "Who Controls Your Inference? A Field Guide to Sovereign AI - Bjorn Hovland, CIQ"
slug: who-controls-your-inference-a-field-guide-to-sovereign-ai
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Cloud Native AI + Inference Day 2026"
year: 2026
speakers: ["Bjorn Hovland"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 10
published_at: 2026-11-20T01:39:48Z
video_id: qxQia43QS9E
url: https://www.youtube.com/watch?v=qxQia43QS9E
youtube_url: https://www.youtube.com/watch?v=qxQia43QS9E
tags: []
topics: ["Governance, ethics & regulation", "Inference, serving & GPU infra"]
transcript: true
---

# Who Controls Your Inference? A Field Guide to Sovereign AI - Bjorn Hovland, CIQ

**Bjorn Hovland**

`KubeCon + CloudNativeCon` · `Cloud Native AI + Inference Day 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=qxQia43QS9E) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Who Controls Your Inference? A Field Guide to Sovereign AI - Bjorn Hovland, CIQ

“Sovereign AI” means everything from “we don’t train on your data” to “you hold the weights, the runtime, and control of the infrastructure.” For teams making a deployment decision, that ambiguity is a problem. In June 2026, a US export-control directive forced Anthropic to disable its most capable models for a class of users with no notice.

This session replaces the marketing term with an engineering one: AI sovereignty is a control architecture defined by four things an operator must own: the model, the inference stack, the data path, and the update cadence. The talk maps each onto cloud native building blocks, from open-weight models served with vLLM behind KServe to Kubernetes scheduling, the Gateway API Inference Extension, network isolation, and GitOps-governed updates.

It closes with the tradeoffs. Sovereignty guarantees control, not capability or lower cost. Attendees leave with a vendor-neutral framework for deciding which workloads belong on infrastructure they own.

## Transcript

*1,854 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=qxQia43QS9E&t=0s)** Thank you everyone. So, this is a talk on a field guide for sovereign AI and inference. So, the opening question I want to start with is if your model went dark tonight, who decides when it comes back? So, in June we had a really good illustrative example of why this question matters. So, on June 12th, 2026, Anthropic received an export control restriction from the United States government, which mandated that only US citizens be allowed to access its latest Mythos capability model. Now, with no ability to determine nationality, citizenship, and enforce that, Anthropic had no choice but to completely remove that model from production. Now, this was already in production worldwide for some of the largest companies in the world, and the teams who were depending on that

**[0:46](https://www.youtube.com/watch?v=qxQia43QS9E&t=46s)** infrastructure had no notice, no decision, and no vote in whether or not that got pulled back. So, as a result they had to adapt. Now, this is an architectural dependency that is worth both understanding and interrogating. My name is Bjorn Hovland. I am the president of CIQ. CIQ builds open production infrastructure for production AI. Um, we are the base of Google's sovereign cloud GDC. Some of our largest customers are some of the largest governments in the world as well as five of the Fortune 10 and about 25 of the Fortune 50. And a question that we get very often really centers around ownership of sovereign AI. And so today I would like to make sovereign AI very concrete and ask which decisions can your team make and which decisions are

**[1:34](https://www.youtube.com/watch?v=qxQia43QS9E&t=94s)** being made by others. So, sovereign AI can describe many different promises. A company might promise to not train on your data. It might promise to allow you to use your own region and choose your own region. It might also give you the weights and the decision and the ability to operate the model itself. And each of those promises gives you a different kind of control. So, for me the question of sovereignty comes down four key questions. One, who holds the model? Two, who operates the inference stack and who controls runtime? Three, where can your data travel? And four, who approves changes to production? Now, there is no one-size-fits-all answer for this question, and you may have different answers to that depending on different workloads that you may be running.

**[2:21](https://www.youtube.com/watch?v=qxQia43QS9E&t=141s)** The goal really comes down to understanding what authority authority you retain and then choosing deliberately as a result of that. So, I'd like to start and talking about various layers of these of sovereignty and those four questions. So, we'll start with the model. Um so, if an upstream service becomes unavailable, can you still run the version of your application that is that that depends on? Um and so, what is required to keep that model running? It means ultimately keeping the weights on the storage you control, pinning the revision, and understanding what the licensing allows. Now, for the Kubernetes practitioners in the room, this is a very familiar implementation. You're going to keep the artifacts on a registry or controlled object storage, and then you're going to serve them with a VLLM or KServe. But you also need to prove that the model works for your

**[3:09](https://www.youtube.com/watch?v=qxQia43QS9E&t=189s)** application so that if you have to swap it out, you're able to do so. So, for the rest of the the presentation, I'm going to use a very simple um example for an agent, which is an internal document assistant, which is something we use all the time. Um so, can it for example, can it find the right information in your documents? Does it answer accurately? Does it know what evidence is missing? Now, that's an evaluation that determines if a particular model is going to be useful for you. Uh in Fuzzball, which is one of CIQ's flagship products, the model is a workflow parameter, which makes substitutions easier to manage for us. But each replacement still has to pass the Evals and tests that you set for it. So, you may find in some places that a frontier API provides compatibility you need. Um and you as a result, you want to keep that option. But it's important to make the dependency an explicit choice so

**[3:57](https://www.youtube.com/watch?v=qxQia43QS9E&t=237s)** that you know what decision you're making and you have the ability to fall back in the event that model is removed. Owning the inference stack. Once you have the weights, you need a stack that can run them reliably. So a container image is still going to depend on the host kernel, GPU drivers, and libraries underneath it. Kubernetes ultimately determines where the workload runs, but the serving and router layers are going to determine how requests are made to reach available capacity. And ultimately, these are all operating decisions, and these are stuff that the people in the room are undoubtedly very familiar with. So KServe and VLLM can give you the serving components. A gateway API is going to support inference aware routing, but underneath that you're still going to need a compatible operating system and GPU software stack. So

**[4:44](https://www.youtube.com/watch?v=qxQia43QS9E&t=284s)** we deal with these questions with our customers all the time. If throughput drops or latency spikes, can your team identify the problem? Can your vendors help you identify the problem? And can you change the configuration in real time to recover the service in prod? So at CIQ, RLC Pro AI addresses the operating system and the GPU stack. Our Stratum Kubernetes engine, or SKE, handles the cluster, and Stratum Pro had handles fleet management at scale. So across each of these layers, the practical test is whether your team has access and expertise to operate the system, and whether or not you can do so in a truly sovereign fashion. Holding the model is going to give you an artifact, but operating the stack is what actually makes that model useful in prod. Did that move slides?

**[5:32](https://www.youtube.com/watch?v=qxQia43QS9E&t=332s)** Okay. So now we'll go to the data path. So we're going to go back to our very simplistic um document assistant uh agent. So what data goes into that? You have the user prompts, the documents receiving uh info as part of the context. You've got embedded services, and you've got the logs and traces that um are going to be created along the way. Each is a place where information can cross a security boundary. Now you can host the model yourself and still send documents to an external embedding API, or you could connect an agent that 's going to forward the cluster logs to a hosted model. As part of this exercise we do with our customers, we ask everyone to draw the complete path of an agentic data workflow. So network policies, whether it's Cilium egress controls to enforce authorized connections, you need to

**[6:20](https://www.youtube.com/watch?v=qxQia43QS9E&t=380s)** scope the identities of the information that each of these agents in these systems need. We we end up then keeping the retrieval store and audit records where the workload captures them. And all of this is done locally or in a place that is easily accessible regardless of changing system requirements. Fuzzball will provides one implementation for running inference and document retrieval inside of your environment. There's many ways to do this. We obviously believe that we have one of the best ways too. Now agents and agentic workflows make this incredibly important. So Stratum and Fuzzball exposed tiered MCP tools. Those tiered needs permission those tiers need permission and network controls underneath them. And I cannot emphasize this enough because this is something we deal with our customers all the time. Read-only access can still reveal sensitive information. It is one of the biggest areas for security vulnerabilities that we encounter. So

**[7:08](https://www.youtube.com/watch?v=qxQia43QS9E&t=428s)** the test ultimately comes down to a really simple analysis for any bit of data. Uh can you enforce and understand every single place that this workload sent your data? So in the interest of time I'll go a little bit faster here. So the force changes when production changes here. And this is the decision that we think matters the most. So your applications behavior can change when nobody on your team merges a PR. A model revision can change. This happened to me this morning when we updated to to 6.2. The behavior in prod can change regardless of whether or not you intended it to. And those changes belong in the release process. You need to pin the model and the serving configuration and then you need to evaluate the candidate against your workload. You need to approve it, deploy it and with

**[7:57](https://www.youtube.com/watch?v=qxQia43QS9E&t=477s)** health checks, and then make sure you preserve a tested rollback path. So Stratum Kubernetes engine release packages brings these pieces together with components pins as a tested set. But for our hypothetical document assistant, that means that a new model reaches users only if it passes the evals and tests that we approved as part of the change. So for any model change or agent deployment, you should be able to identify the production version, explain why it was approved, and restore the previous version through rollbacks when necessary. So it is important to note the control has operating costs. So I've described a series of steps that organizations can do to pull their data back and pull sovereignty into the company. But sovereignty isn't free. In many cases, sovereignty isn't even cheap. So there's

**[8:46](https://www.youtube.com/watch?v=qxQia43QS9E&t=526s)** capabilities. A frontier model may be able to do things that the other self-hosted models cannot. Now it should be noted I do not expect this to be true for the next after about two years from now. Most of us do not need to solve the Navier-Stokes equation and we do not need to do the type of jobs that are going to only be done by the frontier. But today that is still the case. The second is economics. You end up with steady demand, which is good for self-hosted, but the moment you get into bursty demand, it may become cost prohibitive. And then we have people. It does ultimately take a staff and a team of people, no matter how agent-enabled you are, to manage this at scale. The flip side though is that the cost of not doing it can be catastrophic. One of the reasons we increasingly have the world's largest companies coming to us

**[9:34](https://www.youtube.com/watch?v=qxQia43QS9E&t=574s)** to do self-hosted inference is because a down GPU system for a week could tank the company and could lose all credibility they have with the market. So it's really important to remember that ultimately you are deciding which dependencies you can accept and which responsibilities that you're prepared to take on. >> I don't think the slides are advancing. >> Oh. What are we at now? No. I'll just wrap. The final one is a is is just a ending slide. So what I would say is take one workload back to your team. Oh, I'm out of time. Thank you.

**[10:20](https://www.youtube.com/watch?v=qxQia43QS9E&t=620s)** >> Thank you.
