---
id: SKwn_3OqCvM
title: "Lima as the Universal AI Sandbox - Akihiro Suda, NTT"
slug: lima-as-the-universal-ai-sandbox-akihiro-suda-ntt
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: ["Akihiro Suda"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 29
published_at: 2026-11-20T20:15:02Z
video_id: SKwn_3OqCvM
url: https://www.youtube.com/watch?v=SKwn_3OqCvM
youtube_url: https://www.youtube.com/watch?v=SKwn_3OqCvM
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# Lima as the Universal AI Sandbox - Akihiro Suda, NTT

**Akihiro Suda**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `29 min`

[Watch the recording](https://www.youtube.com/watch?v=SKwn_3OqCvM) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Lima as the Universal AI Sandbox - Akihiro Suda, NTT

Lima (Linux Machines) was originally designed in 2021 as ""Linux-on-Mac"" for running containers.
Later it was redesigned to support non-Mac host operating systems and non-container workloads.
In 2026, it even gained support for non-Linux guest operating systems, including macOS and Windows.

Now Lima can run almost any guest OS on any host OS.
This is particularly useful for sandboxing AI agent workloads: even if an agent is deceived by malicious instructions found on the Internet (e.g., fake package installations), any potential damage is confined within the VM or limited to the files explicitly mounted from the host.

Meet us in this session to learn about the use cases and recent updates:

v2.0:
- Plugin infrastructure
- GPU acceleration
- MCP server

v2.1:
- macOS guests
- FreeBSD guests
- Improved CLI UX for running AI agents

v2.2:
- Windows guests

v2.3 (planned):
- Windows-native VM driver

Project website: https://lima-vm.io/

## Transcript

*2,903 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=0s)** I'm Ateshiro Suda from NTT. Today, I'd like to introduce Dima as universal AI sandbox. So, why do we need sandbox for AI agents? It's because AI is still not trustworthy. AI may still remove your files even with the state of the art models this year. So, users are saying that even with GPT 5.6 so, the AI may wipe their home directory because of bad expansion of the environment variable of the home directory. And another user saying that Cloud Fable

**[0:49](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=49s)** 5 wipe their home directory too. So, it's a really bad news. So, it's all gone, they say. And there is attack called slope squatting. So, AI may install malicious patches due to hallucination. So, attacker may register a harmful library under a plausible name. For example, hugging face CLI on Python's package registry. And a victim's AI agent may install such malicious patch due to the hallucination. And AI can be deceived

**[1:38](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=98s)** via prompt injection. So, this year there was a vulnerability in AWS Kiro, which is IDE similar to Visual Studio Code. So, attacker may hide malicious instruction in readme document or webpage that can be reached by web service tool of the AI agent. And then the agent may silently write dot preschool slash tasks JSON with a task that runs when the user opens opens the file folder. And the attacker's command could run with the user's privilege when the project was reopened in the IDE of AWS Cloud.

**[2:32](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=152s)** So AI agents often come with built-in sandboxing technology such as Landlock on Linux or sandbox exec on macOS. But these sandboxing technologies are not as strong as virtual machines. And sandbox exec has been deprecated for a decade. Apple recommends up sandbox, but it's not direct replacement. So in this talk, I introduce Lima as a universal sandbox for any AI agent. With this sandbox, any potential damage stays inside the VM or in the files you specify to mount into

**[3:21](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=201s)** the virtual machine. So let me introduce Lima. So Lima stands for Linux virtual machines for running containers and AI agents. Despite the name, now Lima supports running macOS and FreeBSD and Windows as well. And Lima supports automatic host file system sharing and port forwarding. So these are designed for use case with container containers. For AI agents, these features can be danger, so these features can be safely object out. And Dima supports integration of several container engines

**[4:10](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=250s)** such as Containerd as the default engine. And we also support Docker, Podman, CRI-O and containerd. And here is how to get started. So on macOS you can just use Brew to install Dima package and run Dima CTL start to start the instance. And in this instance you already have Containerd and nerdctl. Nerdctl stands for Containerd CTL. Uh it's a command line client for Containerd to run containers with a command interface that is very similar to Docker. So the uses of nerdctl is almost the same as Docker. And you can also specify to use Docker

**[5:00](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=300s)** or by specifying template files such as Dima CTL start template colon Docker or template colon KHS. And here is a comparison to similar projects. So WSL2 is very similar to Dima, but WSL2 only supports Windows hosts. And it's also similar to Apple Container, but Apple Container strongly focus on macOS hosts. And it's also similar to HashiCorp's Vagrant, but Vagrant is not proprietary, while Dima is open source. And Vagrant doesn't support automatic port forwarding.

**[5:48](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=348s)** And Dima is also similar to Docker Desktop, but Docker Desktop can on only run Docker containers and it's also proprietary. And here is brief history of the project. So we started Dima five years ago as Linux on Mac for running containers. But project scope expanded as the community grows. So now we support several container engines including Docker, Podman, Kubernetes and containerd. And we support non-container workloads such as AI sandboxes and GitHub actions. And originally we only supported Linux

**[6:38](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=398s)** as a guest OS and the Mac as the host OS, but now we support several host operating systems and guest operating systems. So for a host operating system you can choose Linux Windows And for guest operating system you can choose macOS previously and Windows. And we launched a project five years ago and then joined CNCF Sandbox in 2022 and we were promoted to CNCF interpreting project last year. And we are looking forward to applying for CNCF graduation soon. And on GitHub we have more than 22,000 stars

**[7:26](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=446s)** and we have more than 240 contributors. So we appreciate those contributors. And there are several third-party projects based on Dima such as Colima. It's it's a alternative CLI for Dima. Let's talk about default. They have more than 31,000 of GitHub stars. And Suja built their product called Rancher Desktop by composing Dima and K3s and their GUI like this. This is the GUI of launcher desktop. And AWS built their product called Finch using Dima.

**[8:15](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=495s)** This can be used for local development with AWS services such as AWS SAM. And there are also several third-party projects such as Dima GUI based on Qt based GUI. And we have a plugin for Podman desktop to manage Dima virtual machines just like Podman machines. And we also have Xbar plugin for menu bar icon for macOS. And this is Zero Ma which is another GUI. And other people also built Dima DevBox. This is Cloud Code skill for sandboxing

**[9:05](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=545s)** AI agent using Dima virtual machines. And other people are also using Dima for software defined radio and WordPress. And we have a lot of other adoptions. And this year we are seeing a lot of adoptions in the category of AI agents. So such as Rock Mux with 3,000 stars on GitHub and Open CoWork with 2.3,000 stars on GitHub. So Rock Mux supports Dima as a sandbox and they create one VM per

**[9:55](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=595s)** and with Dima CTL shell they install Cloud Code Codex or Open Code inside it. And Open CoWork is similar but they folks on desktop or Windows and Mac OS. And for example, they use AI for generating office files and they run agent commands inside Lima VM on Mac OS and WAC too on Windows. And this year we are seeing very lot of adoptions such as Trail of Bits Kube. This is also

**[10:42](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=642s)** agent sandbox using Lima. And a couple of days ago Dev VM HQ released Dev VM. This also VM for AI agent. And other people are using Lima as CK8S CK8S label on a laptop. And China Unicom also built agent harness using Lima. And we also have a lot of other adoptions including 5G simulation laboratory and other agent VM. And we also have other GUI called Hana Lima. So this year we are seeing very lots of

**[11:30](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=690s)** adoptions and I'd like to show our operation appreciation for using Lima. And Lima is also useful for GitHub actions. So you can test compatibility with SUSE Linux for example using Fedora virtual machines. And also you can run multiple virtual machines for simulating multi-node cluster of Kubernetes inside GitHub actions. And we have lots of adapters including Docker container kind not city builder and clear and DBeaver and Uutils which is rust implementation of core utilities and run utility. So

**[12:19](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=739s)** almost all container runtime projects using in their CI. So the next next topic is how to sandbox agents with So there are two options AI agent inside or outside AI agent inside means running Claude code code X or Copilot inside and optionally you can also run LLM inference inside the with GPU acceleration. And AI agent outside means you put AI agent outside the VM

**[13:06](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=786s)** and connected to Lima via MCP server. And you can also use VS Code and remote SSH for connecting into and you can also use Copilot in VS Code. Here's example of running AI agent inside So in this example you specify mount only current directory with W. This means only the directory is mounted in read-write mode. Outside directories are not visible from the and you can run AI agent such as Claude inside this

**[13:54](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=834s)** VM. And also instead of mounting you can also use sync mode. So synced directories are written back to its host only after user confirmation. So this prevents AI from accidentally deleting every files, including directory. So, you specify the mount now to disable mounts and you run command with to sync the current directory and launch some agent to implement something. And when the agent exit there is a question, do you want to

**[14:42](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=882s)** accept the changes? Yes or no or view the changed content. Yeah. So, let me show a demo with open code and the inside the So, this is a host OS, Mac OS and in the current directory I have hello This just prints hello world. And now I run dash sync current to sync the current directory into the virtual machine. And now I can use open code and open code is connected to the

**[15:31](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=931s)** model running inside the VM with GPU acceleration. And I can type some prompt replace hello world in hello to hello Yeah. Takes time sometime. Takes time thinking. Yeah. And so they the AI replaced hello world with hello Yeah. so hello is updated to print hello And now I leave this

**[16:20](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=980s)** virtual machine. And now I'm asked to accept the changes. Yes or no or view the change the contents. And I can check change the content like this. And now I can choose not to accept or the change change in this example. So skipping sinking back to the changes to the host. And as I show in the demo the VM has virtual GPU. So this is virtual your GPU. And the uh speaks

**[17:07](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1027s)** to use this GPU. And there's a library called on the host. This library translates to Apple Metal for Apple on the physical machine. In this example I'm using on this MacBook Pro. And the next is running AI agent outside the with tools. So Lima exposes such as list directory, read a file, write a file, replace and run shell command. So these are just like built-in tools of AI agents but these tools sandboxed using virtual machines. And

**[17:56](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1076s)** so Lima was originally made for running Linux or macOS, but now we support several host operating systems. And we have a lot of virtual machine drivers including BZ for and QEMU and and and on Windows. And for guest uh we support almost all major Linux distributions including Ubuntu, Fedora Debian. And we now support macOS and FreeBSD and Windows as a desktop operating systems. And let me show present updates. So last year we released version 2. Uh

**[18:45](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1125s)** this was uh major update uh with a plug-in infrastructure to allow implementing new features without modifying Dima. So we have plug-in infrastructure for virtual machine drivers and command lines and URL schemas for fetching uh virtual machine templates from uh remote location. And we supported GPU and MCP. And we released version 2.1 in March this year. And we added dash dash sync so that you can review file changes before writing back the changes to the host file system. And we added support for macOS and

**[19:33](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1173s)** FreeBSD guests. And 2.2 in July we added support for Windows guests and TPM emulation uh which is required for running Windows 11. And for Linux guests uh we support opting out of password less sudo inside the guest. And for Windows host we switch the default driver on Windows from WSL 2 to QEMU. And for macOS host we added support for branch demon uh which is like systemd on macOS. And we added support for Dima CTL screenshot command. And uh this month uh we released

**[20:21](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1221s)** version 2.3. So for Windows host uh we support native VM driver it's called HCS host compute system. This doesn't need extra dependencies such as And on Linux host now we support real IP networking which I describe later. And on macOS host now we support attaching USB disks. And the menu which is a menu based UI. And for sandboxing we support hiding secrets. And blocking connections to the local host on the host operating system. So version 2.3 we now have host computing system

**[21:08](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1268s)** HCS. So this is a Windows native virtualization technology beneath beneath and above Hyper-V. So now you don't need to install or Windows host. And on Linux host now we support real IP networking. So the problem was that a virtual machine was not accessible from the host by IP address. So you still have port forwarding on loopback IP address. But you couldn't use real IP address for connecting to virtual machines. And now we support assigning real IP address to virtual

**[21:57](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1317s)** machines. And for first iteration you have to generate ETC through a file using And then you can use network shared to assign real IP addresses to VMs. So this works on macOS as well as on Linux. And for macOS now we support attaching host disks, such as USB or SSD with dash dash proc device option. And in this release, we added demasctl menu, which is a menu based user interface. So demasctl menu

**[22:45](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1365s)** to show the menu interface. And you can choose instance and choose to start shell or starting or stopping the instance or restarting or showing the information about instance. And in this release, we also support hiding secrets from agents with demasync ignore file, which is similar to git ignore or docker ignore. And in this release, we also support protection of host loopback. So local databases and other server processes

**[23:33](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1413s)** running on the host can be protected from the virtual machine by setting host loopback option to false. And we also extended the support for MCP, which is replaced to so you can edit files inside the guest more efficiently. And we had LFX LFX mentorship program. And we like to appreciate the mentor Mia Tokunaga for joining the mentorship program and implementing support for Windows guests in version 2.2 and Windows host in version 2.3. And we have

**[24:24](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1464s)** future ideas such as extending HCS driver and supporting GPU on Linux and Windows hosts, not just macOS hosts. And we need more virtual machine drivers such as managing remote instances on cloud. And we are planning to support composing multiple virtual machines. Uh this idea is called Lima Compose, which will be similar to Docker Compose. And we also plan to apply for CNCF graduation. And we welcome contributions to the project. So you can find good first issues on GitHub and you can also propose new feature ideas and you can share your

**[25:13](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1513s)** use cases. And we welcome pull requests with AI. But please make sure to review and test the code by yourself. So we do not accept AI slope that is not tested by human. But as long as you review and test code by yourself, we we welcome your pull requests. And we have project pavilion on Thursday morning. So if if you have questions or if you have use cases or feature requests, please feel free to talk to us in the pavilion which is P9A on Thursday.

**[26:01](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1561s)** And we have website and GitHub and Slack and X and Mastodon accounts. And we have Mastodon meeting on Zoom. And you can visit our website using this QR code. And you can send me feedback using this QR code. Thank you. [applause] Yeah, so if you have a questions please use that microphone. >> Uh you mentioned that Lima is a valid alternative to something like Vagrant.

**[26:49](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1609s)** Um is it possible to compose a a template file similar to a Vagrant file? Um I ask because I'm looking to move off of Vagrant now that it's being deprecated. >> Sorry, composing what? >> Uh a a templated virtual machine for Lima. >> Yeah, so Lima template and Vagrant templates are different. Uh so you have to translate your Vagrant template into Lima template. >> Okay. >> And usually you can just use some AI and you can just say translate this Vagrant file into Lima template YAML and it works very well in in my experience. >> Cool, thank you. >> Hi, thanks for the project. We use it

**[27:38](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1658s)** pretty extensively for some AI sandboxing actually. It was funny to find this talk this week, but but also for testing which has been fantastic project. Um one question I had is that we we use it for sandboxing and we do a lot of mounting from the host because it's very convenient to work in a Git repo and have changes to review back on the host. Have you seen any like attack vectors that exploit that aspect of of host mounts? Um you know that that could you know gain access to further things on the host that you're worried about? >> Yeah, so actually we had some vulnerabilities in in the past and you can check it on our GitHub. Yeah, so you can check past vulnerabilities on yeah

**[28:25](https://www.youtube.com/watch?v=SKwn_3OqCvM&t=1705s)** GitHub repository. >> Okay. Okay, yeah maybe I'll maybe I'll check it out then. Thank you. >> Any other question? Yeah, thank you so much for listening. >> [applause]
