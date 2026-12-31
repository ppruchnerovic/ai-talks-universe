---
id: 3znREaM4PCE
title: "OWASP KubeFIM: Detecting File Integrity Threats With EBPF & AI In Kubernetes - Abhijit Chatterjee"
slug: owasp-kubefim-detecting-file-integrity-threats-with-ebpf-ai
conference: owasp-global-appsec
conference_name: "OWASP Global AppSec"
category: "Security conferences"
edition: "Global AppSec Vienna 2026"
year: 2026
speakers: ["Abhijit Chatterjee"]
channel: "OWASP Foundation"
duration_min: 16
published_at: 2026-10-21T17:19:42Z
video_id: 3znREaM4PCE
url: https://www.youtube.com/watch?v=3znREaM4PCE
youtube_url: https://www.youtube.com/watch?v=3znREaM4PCE
tags: ["owasp", "appsec"]
topics: ["Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: true
---

# OWASP KubeFIM: Detecting File Integrity Threats With EBPF & AI In Kubernetes - Abhijit Chatterjee

**Abhijit Chatterjee**

`OWASP Global AppSec` · `Global AppSec Vienna 2026` · `2026` · `16 min`

`#owasp` `#appsec`

[Watch the recording](https://www.youtube.com/watch?v=3znREaM4PCE) · [Conference site](https://owasp.org/events/)

## Description

-

Managed by the OWASP® Foundation

## Transcript

*2,360 words · source: supa (en, exact timings)*

**[0:03](https://www.youtube.com/watch?v=3znREaM4PCE&t=3s)** So Abhijit, today I'll be talking about one of my vast project called Q frame. Uh It What it does is it detects the file integrity threats inside the Kubernetes. And also it has AI component because everyone is talking about it nowadays. So yeah, as we were saying, so here we are not building a LLM. Uh some kind of a some different kind of AI that I'll be talking about. So before we go into the project, I will just discuss like what eBPF is and what are the current challenges and what is the problem that we are going to solve. And then how to use that project and how do you contribute? So we all know like eBPF is We call it extended Berkeley Packet

**[0:50](https://www.youtube.com/watch?v=3znREaM4PCE&t=50s)** Filter. What it does is it runs a compiled program in your kernel. So if you want to make some changes, like if you want to read the kernel events that you can do it without making changes inside your Linux system. Like otherwise, like it's very difficult to control the Linux system, right? You don't want to install anything inside the cluster. The history and evolution, it was first introduced in 1992 and then lot of things happened. The 2022 to present is where people mostly started using it. And a lot of companies are already

**[1:39](https://www.youtube.com/watch?v=3znREaM4PCE&t=99s)** coming up with their eBPF version of their product. Cilium is the one. Uh and many enterprise solutions are also coming. And how eBPF works, it hooks into your kernel events. And that you can dynamically insert. So what you just you just run a program in your Kubernetes cluster and you just get it done with it. And yeah, it executes in the kernel space. It also uses the BPF map for the data storage. And we have like two spaces in a system, user space and the kernel space. User space is where your application runs. Suppose you're running a Java, Python, or it could be anything that runs in the user space. And then you have something

**[2:27](https://www.youtube.com/watch?v=3znREaM4PCE&t=147s)** which goes inside the kernel. Like whatever you are doing some kind of activity, you're actually asking kernel to behave in certain way. This is a rough diagram. You can see like we have the user space and then the kernel space. Now, the BPF program it it is reading the system syscall from the kernel and then it is giving the output. Now, what a typical system calls looks like. So, you can see like we have these are like two separate system calls. So, system calls are set of instructions for kernel. So, if you want to delete a file or suppose you

**[3:16](https://www.youtube.com/watch?v=3znREaM4PCE&t=196s)** are doing some network activity like you're opening a in the browser you're opening something or you're just downloading a file from remote. It just makes a system calls for the kernel to understand. But, kernel doesn't understand what we write in the C or other languages, right? It it has some formatting where you need to talk to the kernel. So, trace point syscall, syscenter, fshonnat, and then unlinkat. These are like there are many syscalls are there. These are like two examples of syscalls. Now, there are many tools are available which checks the file integrity monitoring. So, [snorts] why I came up with this project is I was consulting

**[4:05](https://www.youtube.com/watch?v=3znREaM4PCE&t=245s)** with one of the fintech company and they had a requirement of going through SOC and PCI DSS and other fintech compliance. And FIM is mandatory there. Like you need to have a FIM. Now, the traditional FIM solutions, they are mostly the VM based. So, if you have your applications running inside a VM or mostly the monolithic applications, there are many solutions out there. I will talk about that. But there is actually there is none for the Kubernetes. You can see like there are few solutions out there like uh Tetragram, Tetragon. Yeah, I think Tetragon was the one. Another Falco is there. But they are mostly focused for the detection, but they're not exactly

**[4:53](https://www.youtube.com/watch?v=3znREaM4PCE&t=293s)** focusing for the FIM. So, they they provide a very broad level of things. Yeah, I just talked about why the traditional FIM is not a good thing for the Kubernetes because in the Kubernetes we use the containers. So, containers are They You can just kill a container anytime and the new container comes up, right? So, the memory is not a uh fixed there. Like you you your container is constantly changing and similarly your resource constraint and scalability is also a factor because containers can go up to like today you have like 10 containers, tomorrow you have a workload. For that reason like probably you're running thousand of containers. So, how do you manage

**[5:41](https://www.youtube.com/watch?v=3znREaM4PCE&t=341s)** those? So, the traditional solutions are exactly not a fit for the Kubernetes environment. It's pretty easy to install KubeFrame in your cluster. If you want to do it, you create a service account. And in the service account, you can just give it any name. So, I'm giving KubeFrame eBPF service account, yeah. And I'm creating that service account in the KubeFrame hyphen NS. So, first you do that. Then, obviously, your programming programming is listening from the kernel. So, you need to have a restricted role because it will have a privileged permission in your node. So, you just create a cluster role. And in the cluster role, you give all

**[6:30](https://www.youtube.com/watch?v=3znREaM4PCE&t=390s)** the rules that you want this eBPF program to have. And then you create a cluster role binding to that service account. So, that this service account will have the role and permissions that you mentioned earlier. Now, when you are deploying the KubeFrame agent, at that time you can use this service account uh to deploy it inside your cluster. I'll show it to you. And how do you deploy? So, there are two ways you can do it. One is daemon set, another is sidecar. So, sidecar runs with your application as a separate container, but that's not a best way of doing it. So, what I'm doing is uh I'll be using a daemon set. So, if you install a daemon set, then all the

**[7:21](https://www.youtube.com/watch?v=3znREaM4PCE&t=441s)** nodes that you are having in your Kubernetes cluster, all the nodes will have at least one copy of uh KubeFrame running in them. So, you can actually control like whole cluster. Like, you don't have to worry about like one it is running, probably it is running in one node, or then you are missing metrics from the other, right? But, if you're running it as a daemon set, then you make sure that your container is running in all the nodes. Then there are few things we have to do. Uh eBPF also requires to install the Linux kernel headers. Those are not uh coming automatically. So, if you're using Kubernetes uh enterprise platforms like GKE uh EKS, so those Linux headers are not there. So, what I'll be doing is I'll be

**[8:11](https://www.youtube.com/watch?v=3znREaM4PCE&t=491s)** using an init container. So, when you do the run the daemon set, uh it will spin up a container for a very fraction of time. Like it's a temporary thing, and it will install all the things, and then it will come up your original eBPF uh container. So, that's why I'll be having one init container, and another one is Wasm Q f container. >> [snorts] >> And how do you deploy Q f? You can directly apply the YAML files, or you can also use Helm chart, or also customizations. And if you don't want to do any of these, you can use Kubernetes operator. So, if you use operator, you can uh just install Q f.yaml. It will deploy everything like daemon set, config map, uh service account, uh

**[9:00](https://www.youtube.com/watch?v=3znREaM4PCE&t=540s)** whatever is required for the Wasm Q f to work, and then it will be having the eBPF agent pods that will be running in your node. This is uh some kind of uh policy that you can create. So, you can also create exclusion policy, because there are few behaviors you already know, like this is happening, and it's fine to have like probably the APT uh dpkg, because these processes generally make changes in the file system, and you want to avoid the noise. So, you you just create a exclusion policy. And similarly, you can also you would add a inclusion policy if you really want to monitor some sensitive file. So, here you can give the file path.

**[9:49](https://www.youtube.com/watch?v=3znREaM4PCE&t=589s)** So, I'm using var/lib/kubelet or /etc/kubernetes. So, these are like very main file system inside the Kubernetes. So, if something is happening in those file system, you want to get it notified as soon as possible. So, you can also create a inclusion policy for that. And now the interesting thing, we all talk about the alerts and logs, right? But what here I'm trying to build is so cube with cube frame, I'm trying to build a security knowledge graph. So, it will not just raise the event, but it will also track the event like what happened after like suppose you have a container. So, container A is writing something in this directory temp backdoor. Then

**[10:38](https://www.youtube.com/watch?v=3znREaM4PCE&t=638s)** there is a process called Python which is executing something. Then internally Python is executing another process called bash. And lot of things are happening and then it is running inside the payment API service. Payment API you can think of it as a container and then it is running the production name space and this is the and whole thing is running inside the worker three node. So, this is some kind of knowledge graph where you don't just track individual alerts, but you also try to follow what happened next what happened after, yeah. So, when you are creating a graph, so in the graph when you store the graph, we can store the graph in so, we are

**[11:28](https://www.youtube.com/watch?v=3znREaM4PCE&t=688s)** storing the graph in Neo4j. You can also use database graph databases. And this Python this command becomes this embedding so with some number, right? Because you don't care about the process name anymore. You are talking to graph now. Similarly, the this file system path temp backdoor also becomes a graph in the graph database. And then we have the transformer. So, what transformer does is it actually try to understand and correlate event that you have in the graph. Sorry. Yeah and

**[12:16](https://www.youtube.com/watch?v=3znREaM4PCE&t=736s)** And this is very new. So, I I just did it like couple of months back. So, we are we are just trying to understand like how we can improve the graph transformer where you can have better knowledging and create a graph. Probably, you can also have some kind of visualization on top of it. And you can also monitor it with monitoring tools like Prometheus if you want to So, Cube Yeah, Wasp Cube FIM is already having that Prometheus endpoint. You can see that I have a config map for Prometheus and then I have a target and this target and this is the port 2112 is the port where my service is running. So, it will the Prometheus will start scraping the metrics from the Cube FIM.

**[13:10](https://www.youtube.com/watch?v=3znREaM4PCE&t=790s)** Yeah, you can connect me on LinkedIn or if you have some discussions or any follow-up questions, you can always Slack me on Yeah, I have a Slack channel, but there are very few people out there. It's not much active. And then we also have the Wasp project page where you can see the latest update. Yeah, thank you. >> [applause] >> ANYONE QUESTIONS FOR ABHIJIT? >> UH >> [snorts] >> SO just uh [clears throat] so that I confirm that I understood. You are basically using that graph in order to uh

**[13:56](https://www.youtube.com/watch?v=3znREaM4PCE&t=836s)** specify an entropy on multiple containers and how they communicate and then generate some alerts that um spike that entropy? >> Yeah, correct. So, that is why like I'm installing that that EBPF agent at the host level. So, it can one host can have multiple containers, right? So, we can actually get to know like which container is doing the name of the container. Uh yeah, and the name space, the node where did that container is deployed, we can also detect that. >> And what are you using to understand the baseline of those containers and what's the learning phase? For example, you are monitoring those containers for 2 weeks, 1 month, or how how how long to uh determine that? >> Yeah, it depends on the organization. So, if you are using it like you you

**[14:43](https://www.youtube.com/watch?v=3znREaM4PCE&t=883s)** will already have some soft tool available, right? You can also get the metrics in CloudWatch uh or Elastic. You can also send the metrics there. Uh it depends like like it will take time to have your model become mature so that you know like okay. Uh so, if you see here where I'm talking about graph, right? So, if you see like this graph embeddings, Python is executing some file. And similarly tomorrow you see there is another process called Perl. Perl is also executing the similar file and they are very close interpreter, right? So, you know okay. so I know the previous event was an attack where some malicious activity was happening. So, that the next one, the pearl, is also probably going to do the same kind

**[15:32](https://www.youtube.com/watch?v=3znREaM4PCE&t=932s)** of uh malicious activity. So, this is this also depends like how well your graph embeddings are. Like the way you were collecting, and it's very difficult to get the real-world data, right? So, what I am currently doing is like just making the random data uh to mock the activities uh and then trying to make some sense. >> And you mentioned that you are using Neo4j. Do you also support some open-source graph DBs like Janos or >> Yeah, Neo4j. Neo4j. Yeah. That is That is just to store the graphs. >> Thank you. >> Yeah. Thank you. >> Anyone else? All right. Thank you, Abhijit. >> Thank you.
