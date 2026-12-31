---
id: vQRqfzQOYYE
title: "FinBot: The Juice Shop for AI Agents + AI Bills of Materials | Ep 9"
slug: finbot-the-juice-shop-for-ai-agents-ai-bills-of-materials
conference: owasp-genai
conference_name: "OWASP GenAI Security Project"
category: "Security conferences"
edition: "OWASP GenAI Security"
year: 2026
speakers: []
channel: "OWASP GenAI Security Project"
duration_min: 25
published_at: 2026-12-10T15:00:23Z
video_id: vQRqfzQOYYE
url: https://www.youtube.com/watch?v=vQRqfzQOYYE
youtube_url: https://www.youtube.com/watch?v=vQRqfzQOYYE
tags: ["AI security", "agentic AI security", "AI agents", "FinBot", "FinBot CTF", "capture the flag", "prompt injection", "memory poisoning", "multi-agent security", "AIBOM", "AI bill of materials", "Agent BOM", "SBOM", "CycloneDX", "SPDX", "Agent Control Standard", "ACS", "AI supply chain", "Hugging Face", "OWASP", "OWASP GenAI Security Project", "Gen AI Security Inside Track", "Helen Oakley", "Scott Clinton"]
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: true
---

# FinBot: The Juice Shop for AI Agents + AI Bills of Materials | Ep 9

**Speaker not identified**

`OWASP GenAI Security Project` · `OWASP GenAI Security` · `2026` · `25 min`

`#AI security` `#agentic AI security` `#AI agents` `#FinBot` `#FinBot CTF` `#capture the flag` `#prompt injection` `#memory poisoning` `#multi-agent security` `#AIBOM` `#AI bill of materials` `#Agent BOM` `#SBOM` `#CycloneDX` `#SPDX` `#Agent Control Standard` `#ACS` `#AI supply chain` `#Hugging Face` `#OWASP` `#OWASP GenAI Security Project` `#Gen AI Security Inside Track` `#Helen Oakley` `#Scott Clinton`

[Watch the recording](https://www.youtube.com/watch?v=vQRqfzQOYYE) · [Conference site](https://genai.owasp.org/)

## Description

Scott Clinton and Helen Oakley discuss FinBot, the OWASP GenAI Security Project's "Juice Shop for Agentic AI": a deliberately vulnerable platform where you can practice attacking AI agents. Can you secure AI you've never tested?

Helen, original creator of the FinBot Capture the Flag platform and co-lead of the project's AI Bill of Materials and Agentic Security initiatives, explains how players work through prompt injection, memory poisoning and multi-agent weaknesses, and how AIBOMs and Agent BOMs show what's really inside your AI systems.

The idea builds on OWASP Juice Shop, the deliberately insecure web app long used for security training. FinBot brings that hands-on approach to AI agents. Listen for what defenders can learn and how you can contribute.

CHAPTERS
0:00 Can you secure AI you've never tested?
0:38 Welcome and meet Helen Oakley
2:26 FinBot: the Juice Shop for AI agents
4:30 What players learn as agent risks grow
6:25 From finding weaknesses to mitigating them
7:45 Google Summer of Code and project hardening
10:50 How to contribute to FinBot or run it locally
13:05 AIBOM: what's inside open models
15:20 Agent BOM: what your agent is made of
16:19 Where Agent BOM meets Agent Control Standard
18:23 Testing ACS releases with FinBot
19:42 Help wanted: CycloneDX and SPDX experts
22:41 Final thoughts and thank-yous

LINKS

FinBot CTF, hands-on agentic AI security:

FinBot CTF on GitHub:

OWASP Juice Shop, the web app that inspired the approach:

Agentic AI Threats and Mitigations guide:

OWASP Top 10 for Agentic Applications:

OWASP AIBOM Generator:

Agent Control Standard (ACS):

CycloneDX:

More GenAI Security Inside Track Episodes:

Produced by:
Gen AI Security Project - https://genai.owasp.org

with help from RumRunner Media - https://rumrunnermedia.com

All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work.

## Transcript

*3,851 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=0s)** This podcast is produced by the Gen AI Security Project, which also brings you the Threat Intelligence Podcast, hosted by Rachel James and Dr. Bryan Nakayama. Find it on all your favorite podcast platforms. Welcome to the Gen AI Security Inside Track Podcast, Episode 9. Can you secure AI you've never tested? Helen Oakley, original creator of the Gen AI Security Project's FinBot Capture the Flag program, and co-lead of its AI Bill of Materials and Agentic Security initiatives, joins Scott Clinton to talk hands-on learning and AI supply chains. >> Welcome to our Gen AI Security Inside Track podcast. So we've been getting this going this year to kind of make sure we're getting the outreach for all the different projects we're working on,

**[0:49](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=49s)** keeping people up to date, that sort of thing. So, why don't you do a quick intro? I know we're here to talk a little bit about FinBot, right? Or that's the one we're talking about. You're involved with so many of our projects. I think that's our topic for today. Right? >> FinBot or AIBOM? AgBOM. You know, it's all about agents and security, and they intersect together. So we may touch on several topics today. >> Yeah. And that's great. So why don't you do a quick, quick intro for people who don't know you. >> Thanks, Scott. So I've been with Gen AI project for probably a couple of years now. Started with Agentic Threats and Mitigations guide, working with the team on that and then, involved in several work streams by now. So one of them is FinBot CTF.

**[1:41](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=101s)** So this is like a Juice Shop for agents educational platform. Then also co-leading work stream for AIBOM, which is artificial intelligence bill of materials generator that we have as part of a project as well. And last but not least is Agent Control Standard where I'm also co-leading this work stream of AgBOM and what comes with that. So it's like a next level of supply chain in AI systems. >> Get people up to speed on these projects, specifically around the AIBOM initiative and FinBot, because both of those have been really popular projects that have been picked up. And so let's help folks understand a little bit more about those. >> Yeah. So let me start with FinBot and then AIBOM will also make sense. Yeah.

**[2:32](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=152s)** So FinBot is like I mentioned, educational platform for people to understand. The idea came for this platform from our Threats and Mitigations guide. And basically we saw the challenge in the industry that we provide documentation. But it's really difficult to properly grasp all this information without putting it in practice, actually trying things. And how can you try things if industry is still evolving in development, if you never have done that, right? So this is how FinBot platform came in play. So we started with small challenges. You know, the prompt injection, how when you play the agent to provide to approve an invoice. So it's like a finance agent. It's like business replicated platform.

**[3:23](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=203s)** And it gained a lot of positive feedback. People came back and said like, wow, this really helped me understand the problem that we're trying to deal with here. So over the years, we have evolved the platform, we added more challenges, and we have so many users right now. And even companies, organizations are using it for educational purposes, for demo purposes. And we keep evolving it going forward. >> Yeah, I think it was one of the first projects, one of the first additional open source projects we started with the project. So to your point, we were talking a lot around what are the risks, what are the mitigations and educating people on that. But you know, hands on, there's no substitute for getting hands on in learning this stuff. And there really wasn't anything agent focused at that point, right? >> Yes. Like I said, we know Juice Shop and all of us for many,

**[4:17](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=257s)** many years to learn about web security vulnerabilities. But this is like Juice Shop for agents. So it helps us learn about the weaknesses in agentic systems hands on. >> Yeah. And the first sort of use cases you kind of put out there were, as you mentioned, things like, you know, prompt injection, and other scenarios that we would run on the FinBot platform. But the risks around agents have really kind of blown up around that. So we have these lists of risks and mitigations we have. But when you get down to actually dealing with it on a hands on basis, it's more challenging than that. What are the things that you're seeing that people are really getting out of this Juice Shop or using? And what do you think are some of the things that it's going to need

**[5:07](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=307s)** to start to address some of the new risks that are coming up around agents? >> I think, first of all, it's education. So people understanding the risks better. It means that they can plan for mitigations much better. They can link the risk to the mitigation control in a very practical way. So when they go through challenges, and we started with the simple manipulation through the prompt injection, then we added like memory poisoning and multi-agent vulnerabilities. So we have mapped them to specific top ten risks of OWASP. Top ten for Agentic Applications, but also for Top ten LLM and other industry standards like MITRE ATLAS, and so on. So when it's relevant to help people understanding what those

**[5:58](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=358s)** risks are in practice, how they actually show up in the systems. So that's the primary and the most important aspect that I see what people gain from this platform. And of course we're also evolving into discussions now. Okay. So we understand the weakness. Now how do we implement the measure, the mitigation for that weakness. So this is a next step for us for the FinBot. >> Yeah. So right now you're getting people hands on to do it in a safe way so that they can start to play with agents and not end up with a Hugging Face incident experience for themselves. So that's a good start. That is the next part about how do you start to provide some guidance around these mitigations. To your point, where do you see the priorities for that project in terms of its next set of mitigations or things that it's looking to address?

**[6:50](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=410s)** >> We are prioritizing the roadmap. So there are many challenges and many risks. We are actually covering most of the top ten and multiple aspects of them. And now we need to prioritize which vulnerabilities are we going to add as a challenge for implementation as part of the FinBot, and what else we are looking at, how to extend the technical scalability of FinBot platform for enterprises, because we see more and more enterprises willing to use it for their educational purpose as well. >> Yeah, I think we've seen this really pretty broad adoption of it for organizations. And sounds like you got a lot of things already backed up in the plan in terms of what things we need to go work on for next. How's your contributions going? I understand there's a lot of people

**[7:41](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=461s)** jumping in and helping support and contribute to the project as well. >> We had many students over the summer who helped tremendously to move this project forward. >> So yeah, that was a great opportunity for us to kind of connect up with, partner with Google on that Google Summer of Code. We're talking about doing it again this next year as well. So talk about some of the results from that. >> It's really great. You know, people come and go in contribution of open source projects, but we still see a few folks sticking around almost a year later or a year later. Now since we started actually, and the main contributions were in open source, often we try to push the features out and we need to kind of catch up on a good hygiene and practices and test. Right. So all the software development practices that we often skip

**[8:35](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=515s)** in the beginning. Right. We need to gain that good hygiene practice over. So we really strengthened our test systems and how we implement our features and so on. So that really helps the students. Some of them also help with fixing bugs and actually implementing some of the features, additional features. I would say that we have moved significantly since the summer. We had actually the big release, the first release in March with RSA, but six months later we established good hygiene, good test systems, regression sets, and good practices for moving forward now.

**[9:27](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=567s)** So we have additional challenges that we want to push out for adding more multi-agent weaknesses, and working on a roadmap for next year. So this year we are pushing minor improvements and fixes just to clean up current functionality, improve documentation as well. And what also I'm working on and I will be sharing soon is the summary for the whole year, which will highlight everything that we did and what this platform actually provides, including the data for the usage and how many people are accessing and progressing through challenges that we provide. >> That's great. I mean, that's great because one of the things

**[10:20](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=620s)** we do on a regular basis is we update our roadmap for the project, and we're due for that Q4 update. So I'm kind of asking that question out of a need as well. So, it will be great when you pull that together. And then also for those who are watching, we're all putting together our annual report. So we're putting out a report for the project this year, which will show all of those types of things across all of our projects. So, share that information. We can get that out as part of that annual report. Will be great. So for people who are looking to contribute, where do they get started? How can they contribute? Let's say I'm another developer. I didn't get to participate in the Summer of Code, but I'm really passionate about agents and I want to have this testing and education platform. >> Well, you can always jump to our website, which is linked from the project as initiative, but also easy to remember, owasp-finbot-ctf.org.

**[11:17](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=677s)** So that website has all the links to GitHub and the work stream and back to Gen AI project as well. So whoever is looking for information knows where to go and how to start contributing. We meet on biweekly basis and we also work offline through the Slack channel when we need to push some updates or do some changes. >> And then also when you put together your roadmap, you'll have sort of the things that you are going to be working on. So looking forward into 2026, so people can reference that from the website, also to see if they want to kind of jump in and get started on some of those things. Which is great. And then, so if I want to just start getting involved, you start using the platform.

**[12:08](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=728s)** Just hop on the website, go to our GitHub and start to work with the project. I think we've got it running already. Anybody can hop on and start working with it. Right? >> Correct. So you don't need to install anything locally. You can just go to our hosted platform for FinBot. But if you want to work locally in your organization or your educational facility and maybe look more deeply into code and so on, you can download and you can fork the repo and do it locally as well and install it locally. >> That's awesome. That's great. So yeah, so that's a tremendous amount of progress we've made on that. And I'm glad to hear you've got so many contributors and so many users of the platform. So that's just one of the projects that you've been working on.

**[12:59](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=779s)** So starting with FinBot, let's talk a little bit about AIBOM, because that's another critical initiative. When we look at supply chain, especially around agent systems, it says AIBOM. There's also like Agent BOM kind of things floating around. So help us understand a little bit more about AIBOM and what that's addressing. And then how that fits into our agent world that we talk about today. >> Absolutely. Love to explain. So, if you take a step back and look at the FinBot, FinBot has agents and agents call models, right. So we want to understand what kind of risks we bring into our system by using certain models. And you can use open source, open weight models or proprietary models. So AIBOM Generator as part of the project is focusing on generating AIBOMs

**[13:54](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=834s)** for the open source and open weight models that are hosted right now on Hugging Face. And users who generate these models can look at the content documentation model, and they can use this in the machine readable format. Right now, we provide CycloneDX support for the latest published releases, 1.6, 1.7, so that you can also upload that into your SBOM management system to see if there are any risk in third party or other components that are part of the model dependency, and then can be infrastructure or other files. So we are working on adding more data extractors to generate more complete AIBOMs for the models. Right now it has some limitations.

**[14:47](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=887s)** The documentation of models is very inconsistent and not all use cases are 100% covered. And this is where we need help. So AIBOM helps to understand what model, what kind of risk model can bring into us. And maybe if there are a lot of unknowns, then whoever consuming that model needs to decide, are they okay to accept that unknown as a risk? Yeah. And now if you talk about Agent BOM. So if you look at the FinBot, we have models that are using but also the agents that have their own components and what we call a composition of agent. So it has a memory. It is calling models. It's calling tools. It may be more than one model, that it's working with other agents and services and so on.

**[15:40](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=940s)** So all this composition needs to also be transparent. Otherwise we don't know what we're dealing with. And this is where Agent BOM comes in place. It has a reference to AIBOM as a dependency, because agents depend on the models. So we kind of bring that as part of the supply chain. But we're also looking at Agent BOM as a snapshot, as a, let's say as a startup snapshot when the agent is deployed and then how it's changing in runtime and what it uses and what becomes as part of runtime agent composition. >> So is that going to be something part of the project that you're working on? To kind of address that from an agent perspective, is AIBOM kind of bridging that?

**[16:28](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=988s)** >> So AIBOM will remain as a separate project for the AIBOM Generator, because that is still important as its own, because not all applications implement agents, they can just use model for whatever else. Right, right. But then Agent BOM is actually part of Rock's project, Agent Control Standard, because this is where we are connecting it with other evidences and controls that we want to implement. So Agent BOM will play a very important role there to also provide the snapshot and composition as a whole of the agent that we are working as part of that project. >> Yeah, I think that's part of the cool thing when we have these different projects that are working together under this kind of umbrella,

**[17:19](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1039s)** we have this ability to kind of cross-pollinate between them, kind of share those ideas. And so things that came out of the AIBOM tooling initiative can also then influence what's happening in ACS. So the one I think you're referring to with Rock's project is the ACS, Agent Control Standard, which is really focusing primarily on that. And as I said before, if you want to listen to the other podcast, Rock and I went into some more detail around what that's actually doing, the role of the Guardian and how we're coming up with a wire protocol for engagement with agents. And there's a broader set of things around that, like the Agent BOM that you talked about, that's kind of coming out of that work and then tying back to that. So, it's another interesting area. I don't think we've got it carved out as a separate work stream yet.

**[18:09](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1089s)** I think that might be something to look at going forward, because there's a lot to do there. But it gets one of those places that I think the project helps, having this connection between these different work streams. >> And you are so right about connecting, because also we use FinBot a lot in our demos to test our other initiatives and projects. Like right now we are testing ACS releases with FinBot because it has an agentic implementation. So we want to see how it works. And definitely, we don't know right now if AgBOM will branch out and be its own initiative. Maybe that will happen. Right now it makes sense to work together with ACS because we are in a very deep research area. I'm actually working on pushing something out as a small tool

**[19:02](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1142s)** that will help with that work, and we'll see where it lands later. Right. But we are planning to continue using FinBot to support other projects that will help us with moving forward with our implementation. >> Yeah. So I think these are really important projects for people listening. If they're starting to get engaged in this, the FinBot, from an education perspective, getting your hands dirty and being able to contribute and work and understand how to package AI models, as you said, there's a variety of different models, there's different characteristics around that. But all of these things then connect back to how we're dealing with agents. And so getting involved in these different areas is awesome. So if somebody wants to get involved in the AIBOM initiative, how do they go ahead and get involved in that one?

**[19:53](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1193s)** We already talked about how to get involved in that same story. >> For AIBOM. Yeah. So it's a little bit more complicated. What we learned during this year, and it's great. You know, we learn, we do and we learn. So we launched actually AIBOM Generator in the beginning of the year. And then we released some updates and cleanups and fixes and so on. What we've learned, that it's not as easy as FinBot to contribute for the reason. Because FinBot primarily requires you to understand the software development. AIBOM requires you to understand SBOM topic and how SBOM is being represented in CycloneDX and SPDX formats. So the tool itself is nothing difficult, right?

**[20:48](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1248s)** But how exactly data extraction needs to work and how it's implemented. So this is where we see a challenge. Because we need those experts who understand this topic to help us testing and moving it forward. Right now we have a few people who are working, of course, on this project, but I find it a little bit slow, and maybe it's okay, right? We just need to make sure that we align with the standards, and we gradually move this forward together with the standard, which we do with CycloneDX for sure. Yeah. >> Yeah, I know I was talking to Steve, who runs the CycloneDX project for OWASP, and we were talking about some of the collaboration between the two projects. And so it's great to see if we can get some other folks

**[21:38](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1298s)** from that side to participate. It's also great if we can find some more folks who might be listening to this podcast and say, hey, I really know a lot about SPDX format, I know a lot about CycloneDX. And I've lived, you know, this world, and I've been tasked with now doing this for both agents and for AIBOM, and I think it would be great to get those folks, if you're interested in listening, to contribute, to jump on and help with the project. That's a lot of where the overall project came from, which was practitioners kind of addressing the issue right in front of them and bringing that to the broader community. That's a great way for you to contribute and find ways to contribute to it. So that's great to hear that there's some clear opportunities for people to contribute on the AIBOM initiative.

**[22:27](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1347s)** >> AIBOM and agent, Agent BOM as well. Right. That's right. So it comes to the use cases that we need to cover for the data extraction and representation in the format. >> That's great. All right. So I want to thank you for coming on the podcast. Any last words for folks looking to be part of these or utilize any of these projects as we kind of go forward? >> Yes. I welcome everybody to try. Even if you don't implement this particularly in a daily basis, it's a great opportunity to learn about vulnerabilities, risks and how to implement them. And also, I want to give a shout out to all people who are currently working on contributing in this project and leading them. It's a lot of work that we do as enthusiasts in the field,

**[23:20](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1400s)** and I would like to thank everybody who is actively working on this contribution for this important project. >> So. Well, thanks, Helen. Yeah, I'll double down on that. Both yourself and everybody who's been part of this two and a half, almost three years journey we've been on to help focus on how do we secure AI and agents, make it easier for people to deploy them. Appreciate all of your help. Everybody else's work on this as well. Thanks for joining, and we'll catch you on Slack. Probably, I guess so. Thanks, Helen. >> Thank you, Scott. >> Thanks for listening to Episode 9 of the Gen AI Security Inside Track Podcast, hosted by Scott Clinton, co-founder of the Gen AI Security Project. All opinions expressed by the host and guest are theirs and theirs alone and do not necessarily reflect the opinions of the organizations

**[24:11](https://www.youtube.com/watch?v=vQRqfzQOYYE&t=1451s)** with or for whom they work. And don't forget to check out the Threat Intelligence Podcast, hosted by Rachel James and Dr. Bryan Nakayama, on all your favorite podcast platforms. This series is produced by the Gen AI Security Project with help from RumRunner Media. I'm Dave Hatt.
