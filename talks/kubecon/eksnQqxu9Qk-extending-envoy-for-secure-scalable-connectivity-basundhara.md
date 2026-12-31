---
id: eksnQqxu9Qk
title: "Extending Envoy for Secure, Scalable Connectivity - Basundhara Chakrabarty & Hong Sng, Databricks"
slug: extending-envoy-for-secure-scalable-connectivity-basundhara
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Basundhara Chakrabarty", "Hong Sng"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 11
published_at: 2026-11-20T20:12:06Z
video_id: eksnQqxu9Qk
url: https://www.youtube.com/watch?v=eksnQqxu9Qk
youtube_url: https://www.youtube.com/watch?v=eksnQqxu9Qk
tags: []
topics: ["Data engineering & MLOps", "Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: true
---

# Extending Envoy for Secure, Scalable Connectivity - Basundhara Chakrabarty & Hong Sng, Databricks

**Basundhara Chakrabarty, Hong Sng**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=eksnQqxu9Qk) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Extending Envoy for Secure, Scalable Connectivity - Basundhara Chakrabarty & Hong Sng, Databricks

As agentic workloads reshape networking, extensibility has become Envoyproxy’s superpower. Demand is growing for programmable, scalable data planes, with projects like agentgateway building new proxies to run custom, memory-safe logic. Envoy now meets this need with Dynamic Modules: in-process Rust extensions for custom data-plane logic.
This talk presents two production case studies at Databricks, where Envoy serves tens of millions of VMs daily at nearly a million QPS across a multi-cloud, multi-tenant fleet. A custom cluster: Envoy’s built-in cluster types cannot model connectivity to a massive, constantly churning fleet of per-tenant VMs. A Rust dynamic module discovers endpoints and selects upstreams per request, enabling secure routing. Replacing callout sidecars: Governance logic often runs in separate services reached over the network. Moving it in-process as a Rust module removes that hop, reducing latency, cost, and operational complexity.

## Transcript

*1,894 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=0s)** Thanks a lot Rohit for introducing us. Hey guys, I'm Basu and this is Hong. >> Hi. >> We are both software engineers at Databricks and at Databricks we work on the network platform team. Today we'll be talking about how we're using the power of Envoy and of course dynamic modules for secure scalable connectivity for AI apps here at Databricks. With that let's get started. So as a lot of you might be knowing Databricks provides customers a way to manage massive amounts of data at scale and traditionally that meant that our networking layer had to support data workloads, maybe spark jobs or streaming. But now we have a new friend in town so talking about AI apps that run on agent sandboxes

**[0:47](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=47s)** and in this KubeCon we have been talking a lot about agent sandboxes. But these workloads are short-lived, very dynamic. So our networking layer had to evolve to be able to support very large feed of microVM workloads that constantly keep churning. And with that there are typically two issues that we worry about. The first is scale because there could be a very large number of these microVM workloads at a regional scale and the second is isolation. These microVMs typically belong to different tenants or different customers. So our node level networking layer needs to be able to isolate workloads. And we do that using Envoy and with heavy use of dynamic modules.

**[1:35](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=95s)** But we typically use Envoy on two layers. The Databricks user request first hits the control plane where it hits a regional ingress Envoy. The regional ingress Envoy is responsible for routing traffic to all workloads in a region. So scale is the problem that we worry about at the regional ingress level. Next the request hits data plane nodes where customer compute runs and on data plane nodes we have a single multi-tenant node envoy which handles both ingress and egress traffic coming in and out from all microvms all that node. So at a node level we worry about tenant isolation and policy enforcement. So let's get started on and let's talk a little bit about how we use a regional

**[2:24](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=144s)** ingress envoy to be able to route to tens of millions of microvms. The strawman version of this would be to use a different envoy route and a cluster per microvm workload. It's simple, it's easy to reason about. The moment a new workload comes out you just push an XDS config with a new route and cluster. But the problem is that this obviously does not scale with growing number of workloads. Imagine tens of millions of workloads. Each churn event would cause a very high volume of CDS updates and we might be knowing that CDS updates can be pretty expensive for the single main thread on envoy. It can lead to watchdog mega misses. So we went ahead with the alternative one custom cluster which routes traffic to all microvms in a region and this is

**[3:14](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=194s)** not a regular envoy cluster. It is a custom dynamic module cluster written in rust. The design of our cluster is split largely into two layers. The first layer is service discovery where envoy figures out how to discover new workloads in that region. We use the power of EDS. Our proxy talks to EDS which is endpoint discovery service and EDS pushes us a snapshot of each workload's pods whenever workloads come and go. So at any point of time envoy has a live snapshot of all the workloads that are available in a region and the set of pods that are active. The second is load balancing which tells envoy how to actually route traffic to a given workload and this layer is kind of modeled on how

**[4:02](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=242s)** envoy filter chain work. You can plug in either already available envoy load balancing algorithms or you can write one of your own and plug it in in any order of precedence. This design gives us three major benefits. Firstly, load balances are highly modular. For example, you want to route traffic to a stateful app. You can write your own stateful shard or LB which tries to pin request to specific pods and if that fails, you can fall to a terminal envoy load balancer like round robin or P2C. So you have a complete control over this chain. The second is since this is a dynamic module, you can move expensive service discovery operations of of envoy single main thread into Tokyo which is the threading runtime for rust. This is

**[4:51](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=291s)** probably the single biggest win that allowed us to scale to millions of workloads at a regional level. And the third is at the end of the day, the cluster creates envoy hosts. So a lot of the envoy native machinery like connection pooling, circuit breakers, health checks, they're going to work out of the box and you don't really need to rewrite any of them from scratch. So combination of these have really allowed us to hit the scaling numbers that we meet at the regional level, but I'll be handing it over to Hong who'll be talking about how we handled isolation on a node level. >> Hi. I'm really excited to be sharing about network security for your data plane. So as Basundhara mentioned, at Data Bricks, we have a pretty common architecture where we have a bunch of AI apps. These apps are in sandboxes, right? The

**[5:40](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=340s)** strongest isolation layer we have over here is we put them in micro VMs and we all we give them their own isolated network namespace. We use envoy proxy as a main network security layer over here and I'm going to go through briefly how we do that. So for each of these different workloads, we give them their own network space and their own kernel, right? So all of these are guests. They only access the host network um through uh virtual Ethernet cable. They talk to the host network and all their requests are redirected to Envoy on the host. So, Envoy here plays the role of a network security platform, right? It handles ingress and egress. Anything that is about to leave the node is mediated by Envoy and this is something that we want from a security perspective. So, our main goals here are firstly making sure that credentials are never

**[6:27](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=387s)** visible to any of these guests and the agents working within them, right? They shouldn't have the ability to reach their own credentials, have access to their own private keys, and things like that. Um the second one is making sure that their traffic is always isolated and attributed to a specific um network namespace. So, all of this is useful for billing. It's also useful for audit trails and security. Um lastly, any access to privileged resources like storage, like the internet, like um image registries is always mediated by Envoy, which is a service that we trust and that we that we maintain. So, how exactly does this work? There's a really elegant architecture over here where we make very good use of the modularity within Envoy. We run the same dynamic models at each of these different filter chains. So, effectively we only write the code once and we just

**[7:16](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=436s)** duplicate it to every single filter chain like this. Every one of our guests or tenants has access to their own filter chain, their own uh connection pool and things like that and their own cryptographic identity, of course, right? We apply access control based on each tenant's specific network policies. And in doing so, we were actually able to lift and shift uh the Databricks architecture from a single-tenant one to a multi-tenant one in a matter of months with just a couple of engineers. Right? So, the main merit of this architecture here is that modularity allows you to move extremely quickly without having to rewrite or reconsider many of these important security-critical decisions that you've made in the past. Um the second point I want to talk about is scalability, right? So, it's important when you have this multi-tenant situation that you're able to balance both security isolation and

**[8:04](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=484s)** also getting things to be performant from both the setup layer and on the data path. So, Envoy is useful here because we are able to parse and unforce the network policies of different guests using our own background threads, which is again something that we implemented with dynamic modules. Um the second thing is that the data path is handled by Envoy's existing parallel worker thread architecture. So, you can be assured that, you know, if you're able to scale the CPU accordingly, you can handle traffic from as many tenants as possible and ideally you they won't need to know about each other or run into noisy neighbor issues. The last one, of course, is protection of shared networking resources. This is where we talk about shared connect uh individual connection pools, um load shedding, overload management, and things like that. [snorts] Okay, a deep dive into the two

**[8:52](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=532s)** specific areas. So, I want to talk a little bit about security. We care about identity, namespace, and policy. So, identity is basically a cryptographic cert. It's only provided by the host. Uh the micro VMs have no access to it. Um the second part is about network isolation. So, again, this works with the kernel and we make sure that they are not able to bypass something that's calling from the host. And lastly, any access to storage is mediated by uh policy that's enforced by the host. Uh quick overview of our performance under high churn. We care about uh making sure that we minimize the disruptions on Envoy's main thread and any other kinds of uh latency from updates. And this is what we managed to achieve by making sure that each new tenant only updates the smallest set of configs that it needs in Envoy. I am about to wrap up our presentation.

**[9:42](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=582s)** I want to quickly say um it's great to be able to extend Envoy with dynamic modules. In my opinion, it's one of the biggest strengths of its architecture and it's allowed us to move extremely quickly at Data Bricks and also, you know, protect both security and performance at the same time. The second thing I want to call out is, you know, a general appreciation for open source. We use a lot of features that are built on a lot of what everyone else here has contributed. At Data Bricks, we also contributed things like network namespace matching. All of this code is, you know, readily available for you to view. If you want to talk about implementations and things like that, feel free to talk to any of us in our teams. We're extremely happy to share the the technology that we've built. With that, we've come to the end. Um I want to thank you very much for listening to me and Vasu. And if you want to connect with us, here are our LinkedIn contacts. We'll also hang around for any questions. And most

**[10:29](https://www.youtube.com/watch?v=eksnQqxu9Qk&t=629s)** importantly, we are going to give a live demo at the Envoy kiosk tomorrow around lunchtime. Thank you for coming.
