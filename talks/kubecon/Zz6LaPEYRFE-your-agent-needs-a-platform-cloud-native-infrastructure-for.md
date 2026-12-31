---
id: Zz6LaPEYRFE
title: "Your Agent Needs a Platform: Cloud Native Infrastructure for Multi-Agent... Soham Ghadge, GenbaNEXT"
slug: your-agent-needs-a-platform-cloud-native-infrastructure-for
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 13
published_at: 2026-11-20T20:13:24Z
video_id: Zz6LaPEYRFE
url: https://www.youtube.com/watch?v=Zz6LaPEYRFE
youtube_url: https://www.youtube.com/watch?v=Zz6LaPEYRFE
tags: []
topics: ["Agents & orchestration", "Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# Your Agent Needs a Platform: Cloud Native Infrastructure for Multi-Agent... Soham Ghadge, GenbaNEXT

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=Zz6LaPEYRFE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Your Agent Needs a Platform: Cloud Native Infrastructure for Multi-Agent AI Systems - Soham Ghadge, GenbaNEXT

Everyone is building AI agents. Almost no one is thinking about the infrastructure layer underneath them.

This talk reframes AI agents as cloud native workloads and shows how to build a production-grade multi-agent platform on Kubernetes. Topics covered: modeling agents as K8s custom resources, durable execution and retry semantics with Dapr, event-driven inter-agent messaging with NATS, and end-to-end observability using OpenTelemetry traces across agent hops.

We go beyond LangGraph demos to tackle the hard problems: failure recovery, agent scheduling, concurrency limits, and audit logging — the same concerns we solved for microservices, now applied to agents.

## Transcript

*2,079 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=0s)** So, let's begin. The talk today I'm presenting is your agent needs a platform and the basic gist of the talk is how to use cloud native infrastructure for building agentic AI systems. So, a bit about myself, I am Soham Khadge. I am the founding AI engineer at Genba Next, which is a Tokyo-based startup. So, going into the talk. So, the problem the entirety of this talk is based upon the problems I faced while building agentic systems at my organization. So, it's like more of a walkthrough of the problems and how I found the solutions in cloud native. So, the problem is that the in the demo version of the agentic system, everything works perfectly because you set it up sequentially, you set it up according to your needs, the person asks a question, the agent asks the model and

**[0:48](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=48s)** an answer comes back. But in everyday use where the agent is deployed in production systems, we face a lot of problems like the agent crashing halfway through the task, the AI model is slow. This has been occurring a lot of time or the AI model refuses requests when it hits the rate limits. Retry repeats work and when an agentic work is repeated, the cost of LLM incurred for that task is incurred again. So, that is that is the thing. So, and the next problem is if hundreds of tasks arrive at the same moment, then the model gets overloaded and again the rate limit error is hit. And the most important part is observability of agents. So, it is a bit more trickier than the observability of microservices because you know the

**[1:36](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=96s)** execution call of microservices, but in agents nobody can tell what happened, when did it happen and why. So, all these problems I faced in my organization while building agentic systems. So, the talk focuses on how to mitigate this. So, my I am an AI engineer by profession. I am new to cloud native, but I found the solutions for these problems in cloud native technologies. So, how that's what I'm going explain. So these are not new problems. These problems were already faced in microservices from a long time. So all the cloud-native infrastructure which is already developed, it is developed to mitigate these problems inside microservices. So this talk focuses on how to reuse this existing infrastructure for agentic systems without reinventing the wheel. So the problem and the solution and the tool

**[2:23](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=143s)** which which can be used is given here and will go into detail of each and every tool. So the problem running agents, the solution is to describe each agent as an Kubernetes object and the tool is Kubernetes CRD. Recovering from a crash, Dapr workflow, agents talking to each other through NATS JetStream, too many tasks at once, Dapr and NATS limits and for observability of course open telemetry and NATS. So the whole platform, how does it look? This flow diagram explains how it looks. So firstly, agent definitions. Now we as the standard practice of agent definitions is we write system prompts for the agents, correct? So instead of the system prompts, we can write agent definitions inside of a YAML file,

**[3:12](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=192s)** restricting the abilities, restricting the scope, giving it proper permissions. So everything is defined. Then the agent operator, the operator inside Kubernetes starts them. Multiple agents can be operated simultaneously using Dapr. The messaging queue can be operated via JetStream and then the AI model will only do the tasks after this whole performance loop is completed. So going into the first part, so describing each agent as a Kubernetes object instead of a system prompt file or a .md file. So how does this work is we can see the simplified agent definition. So the kind, the metadata, the spec, the replicas, the how many copies are default running, how many max tasks at once every copy can handle, what does it reads from, what does it

**[3:59](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=239s)** write to. So everything is defined particularly in this file. So we know what is happening, we know where it is happening. So Kubernetes stores it just like just like its own built-in object. So that's why the definition is important. And then the program called as operator will read the file and then start the agent according to the configuration mentioned inside this file. And if any agent stops, Kubernetes can if any agent crashes, Kubernetes can start a new copy of the same agent based on these same definitions. So this mitigates the problem of every agent having the same configuration. This this will help every agent have the same configuration. We will know that every agent is doing the same task the same way. The because the main problem in agentic system is the non-deterministic things LLM. So we don't know what the

**[4:46](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=286s)** output is, we don't know how it is started. So this helps mitigate that. So the second part, agent scheduling. So we have observed, I have observed in my line of work is that agents consume a lot of memory. If you are running on-prem LLMs, that is an added layer, but in general for the context management for every task, a lot of memory is consumed and then the agent crashes many a times due to memory error. So Kubernetes, as we all know, we Kubernetes can automatically allot machines for all the agent tasks, the extra memory machine for the bigger agents and all. So the if there are a lot of waiting tasks, the number of tasks has increased, the agent copies can be added so to ensure that the system doesn't crash.

**[5:33](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=333s)** So all the agent copies will again be same because of the agent definition we wrote as a Kubernetes object. So the priority and the scaling as we can see, it can be handled automatically via the orchestrator. Moving ahead. So this is the most important part which I want to focus on now. So how many of you have been building agentic systems and face this problem that there are n number of tasks which have to be happening sequentially in an agentic system and agent crashes midway. So I think a lot of us have this problem. What happens after agent crashing midway is that the session state or the state of the agent running is not stored anywhere because the execution in normal microservices we know what service has been executed, what function has been called. But what

**[6:20](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=380s)** happens inside an agentic system is that the large language model is calling the functions. So we don't know the exact order of execution. We don't know where it crashed. So what happens is by cloud native principles we would just rerun the pod and begin everything from start. But inside agentic system that costs you money because of the additional LLM calls. So how to save the we have to figure out a way to save the progress outside of the pod. So the progress is saved not inside the pod. So if it is crashed the logs are saved outside and when the next rerun is done it can read from the saved logs and then start from the process which had crashed initially. So put every AI model call inside a saved step and after a restart Dapper can use the saved answer. So for the first three

**[7:08](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=428s)** steps are successful we store the responses of the agent of the model and when the pod restarts again it will automatically restart from the first step again. But we don't have to do an LLM call again because we have the answer stored outside of the environment, running environment. So the saved answers can be used. So moving ahead retry rules can be defined inside of Dapper. So after every try after every failure we know what has happened before and we can check the retry according to the previous scan. So the agent queue is basically like a Redis queue wherein agents don't handle every request directly. It works through a scheduling queue so that the task if if there are three agents executing simultaneously if one agent crashes the it can be resumed from the previous

**[7:56](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=476s)** agent. So that subsequent agent doesn't fail. So we can handle a we can maintain a queue of what task is to be sent to what agent after what iteration. So So was the before after uh I which I actually did. So it's fine. So these are the concurrency limits thing. So the concurrency limits as I explained a lot of tasks coming together. the queue can hold the task, make uh copies of the agents as required and then the assign the task to the respective agent. Observability, this was the most important point. We maintain the state and the logs of everything outside of the pod inside of open telemetry or any other observability software so that uh once we have to retry, once we have to restart, everything is visible inside

**[8:44](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=524s)** the software. Okay, so the basic gist of this talk is that like microservices, we have to identify the points of failure inside an agentic system. Now as for me, I understood these points from my own experience when building agentic systems. So once these points of failure are identified, how do we use existing cloud-native infrastructure to mitigate these points? So just revising if that agent crashes in the middle of the task, the queue will give the task to another copy of the agent. The machine running the task restarts, Dapper will continue from the last saved step. The same action is retried. The key will stop it from running twice the saved action. The model is too busy. The retry will increase the weight every time to so as not to hit the rate limits of the AI

**[9:31](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=571s)** models. And last was open telemetry. Open telemetry for the observability so as we have complete visibility as to what is happening and the logs. So the final outcome of this talk is to treat an agentic system just like a distributed system. So we agents are not much different from microservices and we have to treat them like microservices and implement these infra points which we talked accordingly. So that I am I had Okay, so it has been cut short. Apologies for that. Okay. So that's it today from my side. I had a scanner. I had lot of things, but it's fine.

**[10:19](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=619s)** So if anybody has any questions, I'm open. [applause] Thank you. >> I have a question. >> Okay. Sure. >> What kind of agents you are running there? Is it like harness like codex or The question was what kind of agents you are running? So is it like or is it codex? >> It's like harnesses. >> And then how do you

**[11:08](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=668s)** manage like multiple users or there are no users in your system like you know you deploy your agent. Who is running that agent? Like there was no security in your talk as far as I could see. >> Right. >> No identity of agents, no checking their authorization, no sandboxes, nothing like that. Correct, right? >> Correct. So my talk was not about agent security. So this in my my system we have integrated using Lang graph. So my agent service is standalone from the actual backend of the system. We have a SaaS product which has a Spring Boot backend and the validation, everything is done by the Spring Boot backend and then the request is sent to my agent service separately. >> So there is no risk that prompt injection or you know

**[11:57](https://www.youtube.com/watch?v=Zz6LaPEYRFE&t=717s)** things like that that could happen. >> No, we have we have implemented guard rails. We have protected it from prompt injection, but identity mapping and everything we have not implemented it because we the agents in my system are triggered by the backend service itself. No user is triggering the agent. So we have given it like a functionality, that agent functionality. The only thing we have where the user interacts directly with the agent is a chatbot. I can disclose the details, but it there is a chatbot in which we have implemented the prompt injection guardrails. >> Thank you. >> Thank you. Any other questions? Okay. Thank you. Thank you so much. >> [applause]
