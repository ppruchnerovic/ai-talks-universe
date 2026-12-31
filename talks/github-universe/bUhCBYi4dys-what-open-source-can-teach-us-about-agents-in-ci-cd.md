---
id: bUhCBYi4dys
title: "What open source can teach us about agents in CI/CD"
slug: what-open-source-can-teach-us-about-agents-in-ci-cd
conference: github-universe
conference_name: "GitHub Universe"
category: "General software conferences"
edition: "Universe 2026"
year: 2026
speakers: ["Jorge Castro"]
channel: "GitHub"
duration_min: 15
published_at: 2026-11-21T15:00:30Z
video_id: bUhCBYi4dys
url: https://www.youtube.com/watch?v=bUhCBYi4dys
youtube_url: https://www.youtube.com/watch?v=bUhCBYi4dys
tags: ["github", "git", "git and github", "github tutorial", "how to use github", "github for beginners", "code", "coding", "programming", "developer", "software", "software development", "GitHub Universe", "GitHub Universe 2026", "GitHub Copilot", "agents in ci cd", "project bluefin", "Jorge Castro", "CNCF", "GitOps", "GitOps containerized OS", "GitHub Actions", "AI agents", "Cloud native CI CD", "software supply chain security", "reproducible builds", "AI agents devops workflow"]
topics: ["AI in the SDLC & engineering orgs", "Agents & orchestration", "Security, safety & red teaming"]
transcript: true
---

# What open source can teach us about agents in CI/CD

**Jorge Castro**

`GitHub Universe` · `Universe 2026` · `2026` · `15 min`

`#github` `#git` `#git and github` `#github tutorial` `#how to use github` `#github for beginners` `#code` `#coding` `#programming` `#developer` `#software` `#software development` `#GitHub Universe` `#GitHub Universe 2026` `#GitHub Copilot` `#agents in ci cd` `#project bluefin` `#Jorge Castro` `#CNCF` `#GitOps` `#GitOps containerized OS` `#GitHub Actions` `#AI agents` `#Cloud native CI CD` `#software supply chain security` `#reproducible builds` `#AI agents devops workflow`

[Watch the recording](https://www.youtube.com/watch?v=bUhCBYi4dys) · [Conference site](https://githubuniverse.com/)

## Description

What happens when you build an operating system the way you build an application? In this GitHub Universe 2026 session, Jorge Castro from the CNCF uses Project Bluefin (projectbluefin.io) to demonstrate how container images, GitHub Actions, GitOps, and open source projects unite in a reproducible software supply chain. Discover where AI agents in CI/CD help update configurations and react to pipeline events while keeping builds traceable, reviewable, and secure. Learn practical patterns for integrating autonomous agents into DevOps workflows without replacing human oversight or essential controls.

Speaker:
Jorge Castro, Open Source Community Engineer and Developer Relations, CNCF

Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU

— CHAPTERS —

00:00 Welcome: agents in CI/CD
00:57 Project Bluefin: a Linux OS
02:42 AI transforms GitHub workflows
04:45 Agents need guidance: hive solution
07:43 Hive: orchestrating agent teams
10:45 AI's dual impact on Open Source
12:47 Human oversight in agent workflows
14:15 Evolving contributor engagement metrics

Stay up-to-date on all things GitHub by connecting with us:

YouTube: https://gh.io/subgithub
Blog: https://github.blog
X: https://twitter.com/github
Insider newsletter: https://resources.github.com/newsletter/

About GitHub
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

*2,872 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=bUhCBYi4dys&t=0s)** All right. Welcome, everybody. Planet of the agents. What open source could teach us about our agents and CI/CD. My name is George Castro. I work at the Cloud Native Computing Foundation, part of the Linux Foundation. And today I'm representing Project Bluefin, my personal passion project that I took through an Agentic transformation, which sounds, I don't know, sounds like what it sounds like. This is what the Cncf looked like. How many of you are familiar with Kubernetes? Prometheus, a bunch of stuff. Lots of cool, awesome Agentic AI stuff going in there. Recommend. The one I'm going to give you today is Nvidia donated Open Shell, which sandboxes your agent. And it's very useful. Hopefully you are sandboxing agents and not doing it the way I'm doing it. KubeCon is in the next two weeks. You still have time to join us there. If you're interested. It is a very large conference and you will find me at the project Pavilion, where I work

**[0:50](https://www.youtube.com/watch?v=bUhCBYi4dys&t=50s)** on the team that helps host and mentor over 250 open source projects. So I'm a busy guy. Today I will be talking about bluefin, which is a Linux operating system for your computer. How many of you of you have used ubuntu before or understand what Linux is? If you've ever broken your ubuntu computer and typed, what problem are you having? You might see my Red wings hat and my shirt and my face. I helped start askubuntu.com, which is pre Agentic where we all tried to brute force Linux desktop support and crowdsource in the community. And that was a stack exchange. So this is an operating system for your computer. It's about five years old and is my dream version of what I want Linux to be. And I use this using a tool called Bootsie. This was donated by Red hat and is in the Cncf as a sandbox project.

**[1:40](https://www.youtube.com/watch?v=bUhCBYi4dys&t=100s)** How many of you have built a Docker container before? Okay, pretend you're doing the same exact same thing, except there's a kernel in there, so you can actually boot a computer off of that. Just to be clear, the operating system is running on the bare metal. So it's it's an actual physical install. The only difference is when I'm getting a OS updates. They come from registries, so gate.io/bluefin colon stable. So Bootsie is a fantastic project. There's lots of images built around this. The most famous is Bazett. How many of you have heard of Bazett or using Bazett? All right, Kyle is here if you want an autograph at the end. We recently are celebrating over 100,000 live Bootsie devices out in the wild. So there are real users using this and YouTubers

**[2:32](https://www.youtube.com/watch?v=bUhCBYi4dys&t=152s)** and doing all of the awesome Linux gaming things that's taken the world by storm. It is indeed. Here's your year of the Linux desktop joke. So we had maxed out what I call pre API GitHub. I'm sure GitHub has their own internal names for all this stuff, so we were doing it. So in order to make this operating system, just imagine you say from Fedora, this is what we're based on. And then you would do an ad or a copy command and you would just say DNF, install my favorite packages. And then in there I would have copy these dinosaur wallpapers into the thing or whatever. And then over time, this gradually became an operating system. And we had maxed out GitHub Actions. I had the little matrix so we could do like the lazy loading and then using GitHub cache to try to get that speed.

**[3:21](https://www.youtube.com/watch?v=bUhCBYi4dys&t=201s)** It takes about 45 minutes to build an operating system image in GitHub actions via the runners. However, I wanted more. And I showed up one day and then my world flipped upside down. We didn't know what to do it. It started innocently enough. That little Copilot button started to show up everywhere, and then all of a sudden, when I had a red action, there was a button that said, try to fix this for me. And I was like, there's no way this works. And I clicked on it and it totally worked. So I started, we started to use Copilot, but in the kind of chat mode, you can assign it an issue and fix things for you. We weren't really doing anything organized as well. So. Because I'm fortunate. I work for the Linux Foundation. You can kind of see it coming,

**[4:08](https://www.youtube.com/watch?v=bUhCBYi4dys&t=248s)** right? You can see the revolution coming. You knew that people were going to start to use this stuff, and it really caused a revolution in the project. I had people quit doing the whole how dare you sell us out thing. And in the meantime, we also had other contributors who were saying, you know, I have insurance and I would love to use this stuff. And but I don't know what to do. Right. So we were struggling with this and we literally did not know what to do. This is actually made by a real artist. We put real art in Blue Fin to kind of highlight the struggle and the duality that we're going through when it comes to our contributors and things like that. Number one rule I learned agents need guidance, right? We are all talking about how open source maintainers are overburdened. And typically the story you hear is I'm running an open source project, and then I have 500 open pull requests from people I don't know

**[4:59](https://www.youtube.com/watch?v=bUhCBYi4dys&t=299s)** who are trying to rewrite my project in rust. Always, always a crowd favorite with that one. And it's very chaotic. Right? So some projects they do the knee jerk thing, they just ban AI entirely. We kind of took a wait and see approach because we did not know how to use AI as well. And I don't like to tell someone, you know, don't use this tool if I'm not an expert. So I have to learn this stuff whether I want to or not. And, and also from the security perspective, the bad people are using agents anyway. So I have no choice but to learn the thing. So we learned the agents need guidance. And not only that, we found out that a lot of this stuff doesn't really scale when it comes to the individual. So I had a contributor in India who used an agent and I was using an agent, and if we were working at the same time, it was a disaster because I can move

**[5:47](https://www.youtube.com/watch?v=bUhCBYi4dys&t=347s)** so fast in six hours that by the time they wake up and they're ready to do their review cycle, it's too late. And if I missed a day and didn't review his stuff from two days ago, we spend another two days, you know, getting undoing all the merges and all the conflicts and things like that. So we did what anybody else did and you will see these all over GitHub Universe we started to use one of these, a DLC tools Agentic development lifecycle tools. Ours is called hive. There will be a link to this in the QR code. This one is interesting because I'm not going to tell you which one to use because there are so many and it's still early days. It's kind of like the Wild West out there in a good way. However, hive is on its way to being a Cncf sandbox project. And as for me, it's just important that we have a thing that's

**[6:36](https://www.youtube.com/watch?v=bUhCBYi4dys&t=396s)** in a foundation somewhere, in a vendor neutral place where we can all participate. So we started to use this thing. This is what it looks like. They all kind of look very intimidating in the way it works is you go in and you connect your inference, your GitHub copilot accounts to a thing, and then you might have read the blog post where other people are using these kind of tools and they're all loops, and then someone's always writing an Mmorpg or something like that, and they've spent $100,000 and you're like, that's not what my boss is looking for, but cool blog post nonetheless. So we are trying to get usable outcomes out of this. We are very fortunate that GitHub donates Copilot to our Cncf maintainer. So Kubernetes and all these projects have access to unlimited Copilot. So we use this as an opportunity to figure out how this stuff works,

**[7:29](https://www.youtube.com/watch?v=bUhCBYi4dys&t=449s)** figure out how to make it cheaper for everybody. So what we did is use frontier models where we could to design this thing, and then document the processes and improve hive itself, give feedback to the Copilot team to keep the cost down. So things like hive has built in caveman mode, for example, and the caveman maintainer is in the open source section. So the way it works is you connect a bunch of agents and these agents, they look like a software development team. There's one called a supervisor. It fires off about every ten minutes. It checks all of our repos and it says CI is red in this one repository. And then a CI agent goes. And then it goes does the business, and then it sends you a pull request. You can start off with manual mode where it just gives you advisory stuff, or you can go to full autonomy, which means having agents reviewing, landing, merging, testing and shipping to production.

**[8:20](https://www.youtube.com/watch?v=bUhCBYi4dys&t=500s)** How many of you think that it is a good idea to ship fully Agentic solution like that to live devices? Now you understand how terrified I am. This is a list of pull requests, and I have pages of this from a contributor named Kyle Rankin, who is using Local models to improve our project itself. So what we were able to do is use hive to dole out tasks to contributors who do have extra inference available. So the way this works is here's a QR code. I took a YouTube video of our GitHub repository as we move from manual mode to automated mode. And this is a visualization. You can watch it later. It's six minutes long. There's a heavy metal soundtrack just for funsies. there. But as we started to work,

**[9:10](https://www.youtube.com/watch?v=bUhCBYi4dys&t=550s)** we started to realize the importance of documentation not just for humans, but for the agents themselves. So in September, 112 contributors, 12,000 pull requests, 1400 of which were in September. Just to put this in where I am, according to other projects. Home assistant told me they had about 2000 pull requests a month. These numbers are insane. So for us, it became figuring out how to leverage this instead. So the way we did it is instead of having hive. Instead of having a random person show up and say, oh, let me go find a cool thing in this project and try to find an improvement, which is what people are doing. What we do is we actually have an Agentic contributor guide in addition to our human contributor guide that I recommend just having two for now

**[10:02](https://www.youtube.com/watch?v=bUhCBYi4dys&t=602s)** because I can't figure it out. And then what we tell them, hey, you have inference. Here are the instructions to follow your agent will get sent instructions and then will automatically work on what we tell you, you know. So instead of trying to force people to change their behavior because a lot of people, they just don't know, you think they know, but I'm an open source maintainer, right? And I was like, can't you all see you're spamming me to death? No, of course not. The same way. My dad has no idea how email actually works, you know? So we decided to basically embrace this kind of new world and just lead it head on. This led to a lot of process reviews I'll talk about in a minute. People ask me this all the time, is this good or bad for open source? The answer is yes. So documentation is the most important thing.

**[10:55](https://www.youtube.com/watch?v=bUhCBYi4dys&t=655s)** I say embrace the spam even before AI. Our feedback to the GitHub team was always like notifications. Raise your hand if you're drowning in GitHub notifications. It's even worse now. Now I just do bankruptcy and now I'm doing a combination of GitHub labeling. and, and just really finding ways to slice and dice through those notifications to get the thing that you need. We are effectively trying to build a SETI at home for agents, right? Like you see people talking, what are we going to do with this? And one of the things as an open source contributor, oh boy. Time. One of the things that frustrates me as an open source contributor is you hear people, they say, our company wants to get back to open source, but we don't know how. Right. You have to have an ospo. You have to have someone like me. It tells you everything. And it's 20 years of handcrafted knowledge. You know, there's really no manual for this other than trying

**[11:45](https://www.youtube.com/watch?v=bUhCBYi4dys&t=705s)** to talk to other people. But my boss says that I can give inference, you know, at the end of the month or whatever, and they're sitting on tons of it. You know, so how do we use that to improve open source in a way that isn't making maintainers lives miserable? I can't do this in Kubernetes because we have to protect it. Right? So this is why projects like mine are, you know, I try to use it as a experimentation. So hive coordinates the work between the agents. The people's individual agents themselves do the work, the reviewers, the agents implement this. So if Kyle was connected to my thing right now, his agent will do it and it will send a pull request. And then I have a review agent that will review all of the pull requests that come in and leave a comment.

**[12:31](https://www.youtube.com/watch?v=bUhCBYi4dys&t=751s)** And then I, as a maintainer, I go in and I get all the reviews, and by the time I get to it, it's been reviewed by five agents and two humans. So that's what we try to do. You find yourself drowning in review load. All of a sudden it's all about reviews, not so much about implementation. Humans triage. That's very important. Trying to do that. Automated haven't had good success with that. Humans still have to design the software, right? We have I have a senior guy who checks all the stuff before we're moving back to using specs like you're supposed to, because that gets better outputs out of the agents. And also my CS professor will remind me that, George, you were supposed to be doing that in the first place. And of course, humans always approve. Even though I do love all this kind of stuff, at the end of the day, it's my neck on the line and I'm the one that pushes the button.

**[13:23](https://www.youtube.com/watch?v=bUhCBYi4dys&t=803s)** We are managing queues now instead of managing issues and pull requests. So I find myself batching instead of what pull requests do I have today? It's like, what area of the code are we looking at? And let's look at all the issues and all the PRS on that section of code. And then I have to use an agent to actually aggregate all these things together because it's so much. And as always, the expertise is king. So even if you are donating inference, you still have to know what you're talking about. Because when I come back with a review and you have no idea what you just sent, I'm not going to merge it. You might have seen in Kyle's thing, we don't accept all the pull requests. We had to figure out new ways to show people charts to motivate them and things like that. So I was very proud to tell them 1200 pull requests. Great job everyone. also reminding you all that pull requests

**[14:13](https://www.youtube.com/watch?v=bUhCBYi4dys&t=853s)** don't really matter anymore. So we actually try to find new ways to do contributor leaderboards. And you want to incentivize when the human is involved to maybe override an Agentic decision. And I even took inspiration from video games to try to figure out, I don't really know, like commits don't matter anymore. Pull requests, issues, all that stuff. So what kind of things? Engagement things that I found myself finding out what video game companies are doing. Like what does Fortnite do to keep their audience engaged? It kind of feels like that sometimes. Docs for humans, docs for agents. They both need context, whether they know it or not. These are the tools that I am using. Buildstream is an Apache project that goes very, very well with boot. See free desktop SDK libraries. If you want to build your own operating system.

**[15:00](https://www.youtube.com/watch?v=bUhCBYi4dys&t=900s)** This is all available on all vendor neutral. And thank you so much. I know it's late in the day and hopefully you learned something today. Thank you.
