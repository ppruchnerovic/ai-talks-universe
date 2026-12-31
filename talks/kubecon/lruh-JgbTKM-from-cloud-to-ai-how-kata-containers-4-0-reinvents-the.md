---
id: lruh-JgbTKM
title: "From Cloud To AI: How Kata Containers 4.0 Reinvents the Sandbox for the Agent Era - F. Li & X. Niu"
slug: from-cloud-to-ai-how-kata-containers-4-0-reinvents-the
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["F. Li", "X. Niu"]
channel: "PyTorch Foundation"
duration_min: 25
published_at: 2026-09-24T20:34:20Z
video_id: lruh-JgbTKM
url: https://www.youtube.com/watch?v=lruh-JgbTKM
youtube_url: https://www.youtube.com/watch?v=lruh-JgbTKM
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: true
---

# From Cloud To AI: How Kata Containers 4.0 Reinvents the Sandbox for the Agent Era - F. Li & X. Niu

**F. Li, X. Niu**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `25 min`

[Watch the recording](https://www.youtube.com/watch?v=lruh-JgbTKM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

AI agents need more than Linux. Kata Containers 4.0 delivers a universal secure sandbox for the agent era. A new Rust-based default runtime replaces Go for superior safety and speed. Multi-hypervisor support — QEMU, Dragonball, Cloud Hypervisor, Firecracker — adapts to any infrastructure. Template-based instant startup achieves sub-100ms sandbox launch, enabling elastic agent scaling at cloud speed. Confidential Computing via Intel TDX, AMD SEV-SNP, Hygon CSV, and DCU protects sensitive workloads at hardware level. And for the first time, Kata breaks beyond Linux: Android, OSWorld, and Windows sandboxes unify under one runtime, powering diverse AI agent environments securely and instantly. The future of sandboxing is multi-world — and it starts with Kata 4.0.

## Transcript

*2,678 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=lruh-JgbTKM&t=0s)** Okay. Uh let's begin. Uh hello everyone. Uh good afternoon. Uh this is Fan and my co-speaker is your way. We all come from and group and today we'll give a topic about uh ka containers. It's called uh from cloud to AI how ka containers 4.0 zero the event the sandbox for the agent error uh first uh I will give a introduction about the background uh it's about the agent error background and then uh we'll give a simple introduction about what is card containers and uh uh then we will give a introduction about color

**[0:50](https://www.youtube.com/watch?v=lruh-JgbTKM&t=50s)** container 4.0 zero and it will introduce its uh key features uh for 18 box and then uh Hui will give a live demo about Kata uh containers 4.0 zero. Uh and last uh we'll talk about uh color containers not only for agent box but also for other uh workloads and last we'll give a jun map about the color containers. Now first uh I'll give a simple background about the agent sandbox. As we all know uh the AR agent AR has come true and from about two 2020 uh the CH GPT has uh come out and both of us we

**[1:44](https://www.youtube.com/watch?v=lruh-JgbTKM&t=104s)** use the uh chatbot to chat with the uh AI agent and in 20 about 20 23 uh isopic they copal which used the uh the last language model for our coding and from last year especially in the beginning of this year uh the agent sandbox agent has come to which about the uh uh uh open claw then uh I will give a simple introduction where the traditional contenders for salt. Uh first we will uh talk about the isolation. Uh the

**[2:37](https://www.youtube.com/watch?v=lruh-JgbTKM&t=157s)** traditional containers with use the C groupoup and name space to isolate their uh workloads. But uh as we all know uh the transition container they will share the same kernel and if uh there's some CV or defects and the workloads will easily to break out from the containers then they can break the others containers on the same host. So that's why uh we invent the C containers. Uh the C containers is uh come from about uh uh 27 and which uh this project come out from two projects uh which used

**[3:29](https://www.youtube.com/watch?v=lruh-JgbTKM&t=209s)** which we called the interinder from the entire company and the other one it come from the ZMV uh from China. uh we combine those projects into the C cutup container project and we contribute to the open infer. So compared with the traditional contenders, we cut containers used a VM to isolate our tasks. Uh compared to the traditional container, uh cutter containers will first will boot up a VM and then it will use the cutter agent to put uh traditional containers in the VM. Thus, if your your

**[4:19](https://www.youtube.com/watch?v=lruh-JgbTKM&t=259s)** workloads uh break up from the traditional containers, it can't break out from the VM. And this year uh it's about last month we uh released our K cleaners 4.0 cut cleaners uh with 4.0 Z we invented the our cleaners architecture uh in the uh cleaners z uh 3.0 we uh we used about uh two process or even much more processes to worked for the containers project but in cutter uh z 4.0 zero. We rewrite our containers use

**[5:11](https://www.youtube.com/watch?v=lruh-JgbTKM&t=311s)** the rust program for each cut agent and the shim. It also include about the hypervisor we resite use with the rust program. Thus we will combine all of the ka containers uh project uh compon components into only one process. Also uh kakinders will support uh mati hypervisors. Uh it can support the cumu and coliser and uh dragon ball which we contributed by Alibaba cloud and and group to the kata community. Uh so that's I said color containers can

**[6:01](https://www.youtube.com/watch?v=lruh-JgbTKM&t=361s)** support most of the hypervisor from the community and it also uh they write the hypervisor components and if the customers wants to support their own hypervisors you can easily use the color container interface to resite to support their own hypervisors. uh except that uh color containers also supports the uh TDK TDX also about the AMD SEMP and other uh confidential computer architecture. Uh

**[6:50](https://www.youtube.com/watch?v=lruh-JgbTKM&t=410s)** so what's the special for the color containers 4.0? First uh we will use uh the web template to boost the color containers speed up. As we know uh the traditional web boot will from the uh bars and load the kernel and then boot the USB systems. It's almost uh take about uh uh 1 minute uh 1 minute to uh 1 second but it's not useful for the workloads for the agent. As we know the agent workloads we must need to boot up very quickly. So if uh we want to meet this

**[7:39](https://www.youtube.com/watch?v=lruh-JgbTKM&t=459s)** requirement we made kakinas 4.0 zero to support the template boot. By now uh we can support the template boot from from cliser firecracker and the jug ball. uh compared to the uh code boot uh the template boot and it time only cost about 20 m to boot entirely real from uh from start and also as we know uh the sandbox agent will also need another important feature with a called checkpoint and resto and

**[8:28](https://www.youtube.com/watch?v=lruh-JgbTKM&t=508s)** uh The kubis community also had support partly support the chall for the C containers which use CIO but uh they normally didn't support the cutter containers and we have cooperate with the PBS community to support the checkpoint restore for cutter containers and uh this page has been sent and it's under review by now in the uh Kubernetes community. So uh how this work for the chap restore for color containers? Uh first if you want to checkpoint uh color containers port you first need to boot a port

**[9:16](https://www.youtube.com/watch?v=lruh-JgbTKM&t=556s)** normally use color containers and then if you want to uh checkpoint this ports you need to make a checkpoint uh C and then this C will tell the Kubernetes operator it will tell it to checkpoint the cut in the VM and the VM will the VM's boot entire memory will be dumped on the local host and if you want to uh migrate this port to other uh nodes and you can also um boot you can also send this memory memory file to other nodes and uh you can restore this port from the other

**[10:03](https://www.youtube.com/watch?v=lruh-JgbTKM&t=603s)** nodes. So uh I will introduce my co-speaker to give a demo. Uh uh there are two demos. The first we will show uh the template boots. We so how fast is the template boot will from uh beginning to boot entirely the color containers and then have we also uh how use the ki to make a checkpoint and restore the entire port. everyone. Um uh thanks for pan uh and I will demonstrate uh the two demos. Uh the first part is uh template boot. Uh so I will so um

**[10:52](https://www.youtube.com/watch?v=lruh-JgbTKM&t=652s)** uh it it will uh it will uh boot uh boot from a template for uh VMs that uh color containers supports now. So let's get start and uh I I I read a script uh for this. So uh the first one is to show the uh config configuration of containerd because uh cloud hyper and cumul uh uh must use uh vertile block uh vertile block uh device to uh for for uh root fs. So uh it had it must config uh device mapper. Yeah. Uh and I like to uh uh show you the

**[11:45](https://www.youtube.com/watch?v=lruh-JgbTKM&t=705s)** version uh I'm using. So uh there are uh three uh uh VMMs. Uh the first is Dragon Ball which is the uh default uh hypervisor for Kata and the second one is cloud hypervisor which the version is uh uh 51.1 and the cumul is uh uh 1101. Yeah. and uh kernel we uh we will use uh VM Linux uh 6 uh uh uh uh 18 u but uh uh Dragon Ball needs some uh private uh patches for uh upcore and uh other stuff. So uh it it just applies some uh uh uh patches. So it it has a Dragon Ball uh experiment ex

**[12:36](https://www.youtube.com/watch?v=lruh-JgbTKM&t=756s)** experimental and yeah so uh Dragon Ball Dragon Ball so Dragon Ball's uh template pass is uh two uh one is this and uh second one is Vertile FS uh and uh Cloud Habe's uh template pass is here and the cumul uh block uh template pass is here. Okay. Uh so I bind the all uh process uh to my uh host CPU uh two uh two to five to make it make the result look stable. Uh so my com uh my my device has uh 20 CPU cores but the uh CPU architecture is

**[13:26](https://www.youtube.com/watch?v=lruh-JgbTKM&t=806s)** quite uh old but the relative uh resource is still uh very uh good to reveal the performance of the uh VMs. Yeah. Uh okay. So the next uh next is uh list my host environment and uh so skip this. Uh then uh uh this step is create a template state. Uh so uh uh uh code uh will be booted and the memory will dump to the uh local uh file file system. So the uh guest specification uh the memory is 2 GB and uh the state is uh uh

**[14:18](https://www.youtube.com/watch?v=lruh-JgbTKM&t=858s)** is uh persistence files for VM uh for VMs. So uh there are four four configs. Uh then uh uh the fir the first uh the first steps of uh uh restore from boot is warm up is start uh start uh VMM from uh template to verify the result the the the the envir environment is right and the second step is to measure process. uh it will run uh boot uh boot from template 10 times to end uh calculate the uh time. So uh here we are is uh run three of 10.

**[15:29](https://www.youtube.com/watch?v=lruh-JgbTKM&t=929s)** Uh it takes some time. Okay. So, uh here here are the result. So, uh so uh please note that the cloud hypervisor and cumulo uh are not supported uh virtual uh boot uh boot from template with vertical fs right now. So um so uh so uh le let's take a

**[16:21](https://www.youtube.com/watch?v=lruh-JgbTKM&t=981s)** look the first one uh is Dragon Ball with uh block device. Uh the the the time of the uh VM restore is uh six uh six u ms and the the the right the right the right value is the A2E uh time is time from uh CTR command uh start and then the the the command exit. So the total time is uh 20 uh two 221 ms. Uh the second is the Dragon Ball uh vertical FFS. Uh the VM res the VM restore time is uh uh 20 ms and the

**[17:12](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1032s)** total time is extremely fast. Uh it's only takes uh uh 160 ms. Uh the next one is uh cloud hypiser with block device uh and uh the time is here and uh the cumul is the heavst uh vmm. So the overhead of the cloud habiser is the uh is uh IPC and uh the VMM is has a full support of of the PCI and etc. So the cloud hypervisor is slower than the our building uh dragon uh VM Dragon Ball and the cumul is a heav. Yeah. So the time is takes a long and the the the the bottom the bottom

**[18:04](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1084s)** one is a cold start. Uh it's a uh boot without any uh re template. So the the time is uh the real time is uh uh show here. Okay. So this is my first uh demonstration and the second one is uh uh integrate kata uh with kubernetes environment uh for agent agentic uh workload. Uh and this work uh uh is done by my colleagues. uh so I uh I I I help him to demonstrate to for us. So um but please note that some uh work is still working in progress. So uh but the patch will be uh uh uh uh but but

**[18:54](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1134s)** but the patch has been uh submit to the community uh but it's under review now. So uh we have uh uh three YAML files. Uh the first one the first one the first one is uh uh start a code uh that that uh that run without template it is the source of the uh the source of the VM and uh the the port do uh the port entry entry point is a bash command. So hey uh this file uh print the time stamp uh at the uh be before the checkpoint save the

**[19:46](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1186s)** checkpoint uh and uh redirect the result to uh temp uh template uh file uh also it has a counter to um uh to plus one uh forever in a loop. Yeah. And the second one second one yamo is the kind is p checkpoint. So and the name uh and the name and the s source code name is kata cr prove source uh seem like this and the third one and the third one third one uh the can kind is pulled again and uh the restore form form is kata crp

**[20:41](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1241s)** uh just like this. Okay. And I'll show you the script. Okay. So there are three phrases. The uh phrase one is a source code. Uh it use the first yamo and phrase two is checkpoint and it use the second second yamo and the phrase three is restore. Uh yeah. Okay. Run this. Okay. Phase one. Uh the the result is uh

**[21:34](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1294s)** uh six o'clock uh uh seven se 7 seconds. Yeah. And the checkpoint show the same result and the checkpoint show the same result. Second uh seven 7 second and the restore uh show the seven second as well. And the counter uh the source p counter is six and the checkpoint counter is seven because after the uh uh saving the track uh checkpoint the port is still running. So the counter will uh is plus one in the loop and the phrase three restoration. So the counter is still continue from 6 to 8 to 11 to 14. Okay. So my demo is finished and welcome

**[22:29](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1349s)** Fan for the next part. Okay. Uh second for his demo. Uh last but not least uh I will show how color cleaners will support other uh workloads. As I said before, color cleaners cannot uh we have supported multi hypervisors and both of the and clockiser they cannot only support running the Linux Linux systems but they are also can run Windows OS. So uh for color containers it uh it not only can support the Linux containers but but it also can support to run the uh Ubuntu or the Windows OS

**[23:19](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1399s)** on the color containers. uh expert that uh also Kak can support the Koko project which we call the confidential computing and by now we can support the AMD SEMP and the Intel TDX and also the ARMS CCA is also coming soon. So next for the agent sandbox layer uh the color containers can support multi sample layer for every agent frame framework such as the launch chain and

**[24:08](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1448s)** the code imperator and even the GPU workloads can also support on the cutter containers. So the last one is how we integration the calcators in the clan stack. First we can show that uh the high level is the kubernetes and the second one second level is kd or also supports the cryo for from the red height and then we use ka shim tool to launch our ka containers with other hypervisor such as cumu oriser. If we if you use the dragon ball which is built in hypervisor in the kata shimui tool. So

**[24:56](https://www.youtube.com/watch?v=lruh-JgbTKM&t=1496s)** if you select the dragon ball you can only use one process to the to run the entire contain container port. Mhm. Uh that's all. If you oriented the color containers, you can scan the scan or you or visit our slack to contact with us.
