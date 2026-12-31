---
id: 68m9PQsSvyE
title: "Seeing Inside LLM Inference: Observability and Cost... Nili Guy, IBM & Guangya Liu, JPMorgan Chase"
slug: seeing-inside-llm-inference-observability-and-cost-nili-guy
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 16
published_at: 2026-11-20T19:59:43Z
video_id: 68m9PQsSvyE
url: https://www.youtube.com/watch?v=68m9PQsSvyE
youtube_url: https://www.youtube.com/watch?v=68m9PQsSvyE
tags: []
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# Seeing Inside LLM Inference: Observability and Cost... Nili Guy, IBM & Guangya Liu, JPMorgan Chase

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=68m9PQsSvyE) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Seeing Inside LLM Inference: Observability and Cost Visibility for llm-d on Kubernetes - Nili Guy, IBM & Guangya Liu, JPMorgan Chase

Production LLM inference on Kubernetes is distributed by design: requests flow through gateways, the llm-d Router (EPP), KV-cache indexers, vLLM workers, and Prefill/Decode sidecars. Traditional metrics miss token-level latency, cache locality, and routing decisions — and the same blind spots hide where your GPU budget actually goes. This session covers both sides of visibility. First, llm-d Observability: a component-level audit of metrics, traces, logs, dashboards, and alerts — what already works (EPP and vLLM OTel, Prometheus scrapers, inference-sim for GPU-free CI) and the critical gaps (cross-component trace linkage, missing dashboards, opaque P/D KV transfers). Then, cost: OpenCost's first-of-a-kind inference cost tracking turns those same metrics into per-model, per-token economics — allocation vs. usage cost, split input/output pricing, and KV cache hit rate as a tunable lever. Attendees leave with patterns to observe and right-size any Kubernetes-native GenAI platform.

## Transcript

*2,310 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=68m9PQsSvyE&t=0s)** Hello. So, I'm Nini Guy. I'm from IBM Research, leading the router SIG in RMD. >> Yeah, hi. My name is Guan Liu and I'm from JP Morgan. And I'm currently the SIG lead for observability. Yeah. >> So, let's move on. >> So, today I will talk with Nini about the seeing through the stack. We want to talk about the end-to-end tracing and also the cost of the observability as well. So, first I will go through the first part of observability in RMD and then I will hand over to Nini and she will talk something about the cost. All right. So, first we can take a look at the architecture here. So, and I I want to highlight two key features here. So, the first one about the end cache aware routing. So, now RMD uses a smart router to send requests to the port which already have

**[0:49](https://www.youtube.com/watch?v=68m9PQsSvyE&t=49s)** the cache so that we don't need to compute it again. And another one is prefill and decode. So, from here you can see that prefill and decode run different part, so they don't need to block each other. Now let's let's follow one request from left to right. So, the request comes to Envoy first. And then Envoy will talk with EPP for which port to use. And then EPP will check with K V cache to see like which port has a cache and how big this port is. And then pick the prefill and decode part. And then the set card will hand over the rest. So, first it will send the prompt to the prefill part to build the K V cache. And then the decode part will will pull the K V cache from GPU to GPU. And finally the decode part will

**[1:38](https://www.youtube.com/watch?v=68m9PQsSvyE&t=98s)** generate the tokens and send the tokens back to the order. So, here we can see that one prompt goes through many different components here. So, that's why we need to end-to-end observability. So, and now I will share two key features for observability. One is end-to-end tracing and and another one is about the uh log metrics and trace correlation. Um so first we can uh so first here is a uh preview decode uh diagram showing how we can do preview and decode here. So this is a sample trace and here you can see that I would be using different colors for different components like we have uh uh we have uh EPP, we have K cache second here. So you can that one request

**[2:26](https://www.youtube.com/watch?v=68m9PQsSvyE&t=146s)** actor goes through many different components here and also they uh finally land in one trace. So for the tracing you can see we have three parts from left to right. So for the left part uh it is a whole tracing across different components like the tokenizer for the prop and check the K cache for the longest prefix and then pick a profile uh run the scores and finally pick the endpoints. So from the timeline in the middle uh actually routing is very tiny part. Uh so you may see that uh the left part has been zoomed so that you can have a clear view like uh uh how the timeline uh for different phases in uh routing. And the red part in the middle is preview and decode so your decode will take a long time.

**[3:14](https://www.youtube.com/watch?v=68m9PQsSvyE&t=194s)** So the rest side are the attributes. So here I was just listing some key attributes here. So the first one is about uh uh uh so the the first one is about the longest chain. So uh this mean that uh the longest cached prefix in blocks. And we also have the top endpoints and also top scores. So this will show how parts run by EPP. And we also have some other attributes like the time to first token and also latency in queue etc. Uh this is how we do correlation. So you can that this is a correlation triangle here. So from the picture here you can see that uh I just want to highlight this part of correlation from metric to trace and we also support correlation from from trace to logs and also logs to

**[4:03](https://www.youtube.com/watch?v=68m9PQsSvyE&t=243s)** trace as well. So, for metrics to trace, we support one click from Grafana and then it will open the trace in Jaeger UI. And for log and trace correlation, uh we don't support it from dashboard yet, but cause now in the trace log in the logs, we already contain the trace ID span it there. So, if you wanted to do correlation, probably you can just grep the trace ID in the log and then you will check all the trace. So, um now I will share a demo case for how we can quickly find the root cause for slow time to first token. Uh so from picture one here, we can see there is a alert was triggered because P99 time to first token has been about 250

**[4:51](https://www.youtube.com/watch?v=68m9PQsSvyE&t=291s)** milliseconds for more than two minutes. So, from picture two here, we can see that uh now I will be navigate to the Grafana and then in here, we can that the P99 jump from about 200 milliseconds to 600. Uh and then if I hover over the diamond icon here, you can see that there is a link here like opening Jaeger UI. So, see the correlation between metrics and the trace. And then if I click the link and then in uh picture three, uh you you will see the whole trace here. So, now we can take a look at the key attributes here. You can that I have three sections including mark A, B, and C. So, in mark A, we can see that there is one part uh

**[5:38](https://www.youtube.com/watch?v=68m9PQsSvyE&t=338s)** which which catch the whole problem. And in mark B, we need to pay attention to the score with here cause the number is zero. So, zero mean that the cat part will not be counted and from the table here, we can see that the cat part get score as 3.86. And another part which didn't have catch got score as 3.93. So, the result will be mark C. Mark C mean that the part which didn't have the cache wins. And then where RAM takes about 569 milliseconds in prefill for about 4,000 tokens. So it is 10 times longer than a healthy prefill. And this means that the part spent sometime to recompute the prompt.

**[6:26](https://www.youtube.com/watch?v=68m9PQsSvyE&t=386s)** So the request didn't land in the part which have the cache. So the problem here is why the weight is zero, so we need to check. And then in finger fall, we want to see if there are any error logs. So which cause the latency in time to first token. But when we grip the trace ID here, we can see that there's no error log in the in the log. So this mean that EPP is normal and it just made a normal decision based on bad config. So here we need to check who made the bad config. So in picture file we can see a harm release. So if I use the the command line to check, we can see there are some change in the weight. So there are some bad config changing the weight from three to zero, so this cause a

**[7:14](https://www.youtube.com/watch?v=68m9PQsSvyE&t=434s)** problem. And we also did some comparison for good and bad trace. And there are two different sessions, but those two sessions with same prompt. So we can see that each prompt is about 300 3,800 tokens. And there's a fully cached in one part. So the KV cache result is same. It has about 59 blocks. And with weight three, we can see that the cache part wins and the prefill takes about 152 milliseconds. And another one is about with weight zero. The request land on the other part which didn't have the cache. And the prefill takes about 569 milliseconds, which is almost 600. So

**[8:03](https://www.youtube.com/watch?v=68m9PQsSvyE&t=483s)** the demo shows how we are using matrix trace log correlation to debug the whole problem. Uh to quickly diagnose like what's the problem and how to check that. So for other problem, you can also follow the same pattern. You can you can just like using observability to debug like what's wrong with your cluster. So now I'll hand over to Nili and she will talk something about cost. >> Yeah. So what we saw now LLM LLMD basically emits metrics that allows us to trace a request from the from when it was sent to when it was to when it was served and returned to the user. We are able to use these observability metrics that are emitted also by the LLMD router on the request level, seeing how it

**[8:54](https://www.youtube.com/watch?v=68m9PQsSvyE&t=534s)** flew, which pod was chosen. We are able to see how many tokens were cached, how many were generated. And this allows us to track as you saw and understand if there are any errors, why good decisions were made, why bad decisions were made. But also this observability which is visible through Grafana dashboard and through traces and logs and also correlated to the requested VLM allows us to compute costs. So why is cost interesting at all? We are now as Carlos mentioned in day two, LLMD was announced a couple of weeks ago in

**[9:42](https://www.youtube.com/watch?v=68m9PQsSvyE&t=582s)** PyTorch. And we are now in production. LLMD served in production and we want to understand is it worthwhile? Basically we are taking our engineers and telling them use self open weights model that are self-hosted on our on GPUs CPUs. And we want to understand how much does it in comparison to if we would have sent those requests to Claude or to a chat. So this is why it's interesting and it's interesting because the costs are high. Organization spends millions of dollars every month

**[10:30](https://www.youtube.com/watch?v=68m9PQsSvyE&t=630s)** in in in basically sending the request to outside providers. Can we do it better if we are doing self hosting, if we are using a SaaS service? So there are different kinds of costs. One of them is allocation costs meaning that we have we have the capacity, we have the model that is deployed. It can be deployed on different types of hardware. The cost is different. It can be the same model can be deployed on GPUs, can be deployed on H100, 2100 and basically we are doing it. We are deploying the same model on different kinds of hardware. We have several instances and there is the usage cost.

**[11:19](https://www.youtube.com/watch?v=68m9PQsSvyE&t=679s)** Now the user, there could be several users, several tenants using the same model. They can use the same model deployed on different hardware. We need to understand what is the cost, but not only the general cost, but in a more having more granularity of per tenant, per user and the the cost that we we have per token is basically the total cost that we have divided by the the amount of token served per again per user per tenant. So basically what we did, we took open cost. Open cost is an a CNCF open source project which allows us to calculate the cost

**[12:08](https://www.youtube.com/watch?v=68m9PQsSvyE&t=728s)** and the cost is again not only the cost of the infrastructure, how, how much the the bill we pay, but the entire cost of serving this model and combined it with the observability, the metrics that we have in LLMD, which which gives us specific cost of and and metrics that we know of the model, the serving, the tokens, tokens that were saved, that were generated, tokens that were cashed, the routing and scheduling, and we combine those both both of these matrices to deliver the costs per token in different granularity per token, per hardware utilization.

**[12:58](https://www.youtube.com/watch?v=68m9PQsSvyE&t=778s)** What does it mean? It means as if I have like GPUs, I have a certain amount of GPUs, but some of them are sitting idle. It means that I'm not utilizing my hardware as best as I can. So we need to understand these things and we need to understand how we can optimize them. So the responsibility model basically is that we are using, maybe I'll go to the next slide, we chose the the integration, how it's how it's done. So in LLMD, as we said, we emit all the the information from the from the gateway, from the scheduler, from the router, we emit

**[13:46](https://www.youtube.com/watch?v=68m9PQsSvyE&t=826s)** everything, all the metrics to Prometheus. We also have the VLLM or SG Lang metrics in Prometheus, and this is integrated with open cost, which has their own model of calculating the costs of the the entire serving, the infrastructure, the GPUs, the the energy, and those metrics from Prometheus are taken, calculated, and then we can have a another a metrics a that is emitted to Prometheus that shows us the cost in different granularities. So we are basically turning the usage matrix that we have in LLMD

**[14:36](https://www.youtube.com/watch?v=68m9PQsSvyE&t=876s)** with Open Cost and VLLM to a cost model. This is initial work. I think that there can be this is something we started doing and also on our self hosting serving in in production using we are starting to use this these metrics and understand the cost, understand what can be provided, the cost per model, the cost per workload, per tenant and see how this is something that we've just started and we are evaluating and this is evolving. So with this I will end and again say that everything is upstream in LLMD, all our contributions, Grafana dashboard, the observability, the integration with Open Cost,

**[15:24](https://www.youtube.com/watch?v=68m9PQsSvyE&t=924s)** everything is upstream. You are welcome to join us, join the Slacks and contribute yourself. Thank you very much.
