---
id: bJCw9Vs6rIA
title: "Adversarial Prompts Are the New IOCs + Is Attribution Dead in the AI Era? | Ep 29"
slug: adversarial-prompts-are-the-new-iocs-is-attribution-dead-in
conference: owasp-genai
conference_name: "OWASP GenAI Security Project"
category: "Security conferences"
edition: "OWASP GenAI Security"
year: 2026
speakers: []
channel: "OWASP GenAI Security Project"
duration_min: 16
published_at: 2026-12-17T19:00:48Z
video_id: bJCw9Vs6rIA
url: https://www.youtube.com/watch?v=bJCw9Vs6rIA
youtube_url: https://www.youtube.com/watch?v=bJCw9Vs6rIA
tags: ["Threat Intelligence Podcast", "CTI", "AI security", "adversarial prompts", "IoPC", "indicators of prompt compromise", "IOC", "agentic AI", "AI agents", "attribution", "TTPs", "supply chain attacks", "MCP", "agent skills", "ClawHub", "OpenClaw", "Nova", "PromptIntel", "Security Break", "Black Hat Europe", "Thomas Roccia", "Rachel James", "OWASP", "Gen AI Security Project"]
topics: ["Agents & orchestration", "Prompting & context engineering", "Security, safety & red teaming"]
transcript: true
---

# Adversarial Prompts Are the New IOCs + Is Attribution Dead in the AI Era? | Ep 29

**Speaker not identified**

`OWASP GenAI Security Project` · `OWASP GenAI Security` · `2026` · `16 min`

`#Threat Intelligence Podcast` `#CTI` `#AI security` `#adversarial prompts` `#IoPC` `#indicators of prompt compromise` `#IOC` `#agentic AI` `#AI agents` `#attribution` `#TTPs` `#supply chain attacks` `#MCP` `#agent skills` `#ClawHub` `#OpenClaw` `#Nova` `#PromptIntel` `#Security Break` `#Black Hat Europe` `#Thomas Roccia` `#Rachel James` `#OWASP` `#Gen AI Security Project`

[Watch the recording](https://www.youtube.com/watch?v=bJCw9Vs6rIA) · [Conference site](https://genai.owasp.org/)

## Description

When AI agents attack, what's left to track?

Recorded: December 2026

Recorded at Black Hat Europe 2026 in London, podcast co-host Rachel James talks with Thomas Roccia, founder of Security Break and creator of the open source Nova project, about adversarial prompts as a new kind of indicator of compromise, what agent artifacts reveal, whether attribution is dead, and how the AI ecosystem has become part of the supply chain. Defenders will get a
practical view of how CTI has to change.

CHAPTERS
0:00 When AI agents attack, what's left to track?
0:55 Meet Thomas Roccia
1:50 Why cybersecurity, and why AI?
3:01 From GPT-2 and YARA rules to a first AI agent
4:40 How does CTI need to change?
6:37 Adversarial prompts as indicators of compromise
7:09 Why IPs and domains tell you less now
7:50 Agent artifacts: skills, configs and history
8:54 Is attribution dead?
10:43 Tracking agent traces, not human traces
12:04 When natural language is the threat
12:51 AI and supply chain attacks
14:00 MCPs, skills and the ClawHub outbreak
14:37 Nova and detecting adversarial prompts

LINKS
Nova, open source adversarial prompt detection:

PromptIntel, adversarial prompt threat feed:

OpenAI threat report on covert influence operations (May 2024):

Malicious skills on ClawHub (The Hacker News):

More Threat Intelligence Episodes:

Produced by:
Gen AI Security Project - https://genai.owasp.org

with help from RumRunner Media - https://rumrunnermedia.com

All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work.

## Transcript

*2,739 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=0s)** >> This podcast is produced by the Gen AI Security Project, which also brings you the Gen AI Security Inside Track podcast hosted by project co- founder Scott Clinton. Find it on all your favorite podcast platforms. >> And attackers know that, so that's why they are compromising malicious package. Because for them, this is an opportunity to compromise organization. >> Welcome to the Threat Intelligence Podcast, episode 29, recorded live from Black Hat Europe in London. When AI agents attack, what's left to track? Security Break founder Thomas Roccia sits down with podcast co-host Rachel James. >> Thomas. I'm already a fan, so I already know a lot about you. But for our listeners, could you talk a little bit about some of your work and cyber threat intelligence, and especially in your work that our Cyber Threat intelligence listeners might want

**[0:51](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=51s)** to check out? Because I know you do a lot of open source stuff. >> Cool. So thank you very much for for the invitation. I'm so glad to be here. And in in person. It's it's even better. So yeah. So I've been working in the cyber security industry for more than 15 years now, and previously I was working at McAfee and then Microsoft and, and most recently I decided to run my own startup called Security Break. And we focus on AI and threat intelligence. So I've been my whole career, I've been focusing on threat Intel. I started as an incident responder, traveling the world and responding to cyber attacks and then moving to threat intelligence, tracking nation state cybercrime, working with law enforcement and and for the past five years, now almost five years, I was focusing really into AI,

**[1:41](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=101s)** how we can leverage the technology for CTI processes, but also how we can understand and track how attackers are targeting and using AI. >> That's fantastic. I'm really curious because it sounds like we've been in this business about the same amount of time. I also did incident response for a while. What what really interested you in this line of work? And then specifically, why did you decide five years ago? Like AI is the thing I want to focus on. >> Yes, that's a good question. So I went into cybersecurity simply because I was interesting into computer science, and I didn't want to choose, like, you know, software development or network engineering or system engineering, and cyber security is kind of like the, the field which is melting all the merging all the others,

**[2:32](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=152s)** all the others that we are of computer science. You have to, you know, to, to do a bit of everything. So that's why and, and why I actually always have an interest into data science and machine learning. Before everyone called it AI and LLM and all that stuff, and I was doing when I was at McAfee, I was doing work around code similarities to identify threat actors using similar samples and malware and so on. So I did a bit of research about that. And so always have this interest to learn about how we can deal better with the data. And mainly in CTI and it's, you know, you are dealing with bunch of information. And when AI or LLMs came out with ChatGPT, actually I tried funny funny story,

**[3:24](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=204s)** I tried the GPT two, I think it was in 2018 for writing Yara Rules. And back in the day it wasn't it wasn't working well. I think I spent like maybe two weeks on it and it didn't work, so I just decided to to throw it away. And then when GPT 3.5 came out in November 2022, then this time it was it was really something that we could use. And so I started to explore it for leveraging AI, for malware analysis and more, and then starting to build on that and by May 2023. I think it was around that time I built my my first agent, but at the time I didn't even know it was an agent and no one was actually talking about agent yet. So it was still the beginning. >> That's amazing. It's a I love the. Personally, I always loved that sort of synergy between the cyber threat intelligence life

**[4:17](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=257s)** cycle and the data science lifecycle. So it just it felt like such a natural fit with machine learning. So, so yeah, you were like one of the earliest pioneers in AI, CTI and and indicators. And I would love you obviously have been on this journey as AI itself and its capabilities have grown and they become more useful for for what we do. I'm so curious because this is something at the OWASP Gen AI Security Project Threat Intelligence Initiative that we've been talking a lot, and what our focus is going to be for the next year, and that is really helping people understand how does CTI need to change if you're a CTI practitioner and now you're in this new world, what are the things that you need to do differently? How do you need to think differently?

**[5:04](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=304s)** How do you need to operate differently? I know that is a giant question. Yes. Can you solve it for people right here, right now? >> So this is really a giant question, which is which is really fascinating. So I hope you have some time to listen to me. So there is more things. So you're right, CTI is changing and there is many things that we need to adapt in terms of threat hunting and threat intelligence, mainly because AI now revolves pretty much everywhere, like defenders are using it, attackers are using it as well. There is a new AI ecosystem we are currently putting into our organization that require a different way to defend. So there are many things. So, let me start by maybe the beginning and where where I came from around this idea of CTI and AI. So initially I think it was back in 2024 when I see the first report,

**[6:00](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=360s)** the first threat report from OpenAI, they were talking about, attackers and threat actors leveraging ChatGPT for doing manipulation, disinformation, campaign, generating false information, generating piece of malware as well multiple things. And I thought it was really interesting and fascinating to to read that. But I wanted as a CTI analyst, I wanted to get access to the information that gave us, that give us the real Intel. How attackers currently using AI and. >> Difficult outside of Frontier Labs actually sharing it with us. >> And if you think about it, when we are using AI today, everything revolves with a prompt. So that's why I came up with the idea of indicator of compromise or adversarial prompt,

**[6:50](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=410s)** where you collect the information about how attackers will prompt or use AI to conduct cyber attacks to help them into the operation. So we started to collect adversarial prompts because I think it's a it's a new form of indicator of compromise, indicator of compromise in that case. So we do we did that. And it's a bit different than traditional IOCs such as such as IP domain URL and more because in that specific case you would get information about operating method like almost like a you get the threat context of how attacker operate with AI. And that's the same thing when we talk about AI agent and offensive framework, because they are leveraging attacks or some of those offensive framework to conduct an operation.

**[7:38](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=458s)** But if you only have a look to the tools or the IPS or the domain and so on. You got something that is almost not anymore as valuable as before. >> Is this all those things so easily change? >> Exactly. And they are using agents. So the agent is doing different kind of things. And it's not any more like a human that you are tracking. It's the traces of an agent. So that doesn't mean CTI is dead. That means there is multiple things we can do. And so what we we started by collecting adversarial prompts. Now we are also collecting what what I call agent artifact, which can be skills. Agent skills that can be that can be used by an attacker, by agent could be agent that and all the configuration around the agent itself. And in some cases, the history of what the attackers have been doing with the agent.

**[8:29](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=509s)** And in that case, this is really interesting because you got the information about how the attacker operate completely. It's not anymore trying to guess what the attacker has been doing by looking at the trace. You have exactly what they have been doing. So you can see the victims, you can see the infrastructures, you can see the operating methods and more. So all that information for me is becoming like a new form of threat Intel. And we can discuss more about. >> Yeah. So I really want to double click on this because there has been so much debate on this podcast inside of our Threat Intelligence Initiative about this. There's one thought that attributions now dead right, that AI has completely enabled like it's it's because they're relying so much on these tools. And the tools are really what you are starting to attribute to. We now have trouble attributing the actor behind the tool.

**[9:22](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=562s)** The other side of the conversation is actually attribution. Being dead is because of this is sort of a good thing, because if you're using, there is some bit of predictability that's going on. If they're using the same tools like TTP fingerprinting, that does actually give us more information that's a little bit more predictable than a human is. So I'm so curious. I'm dying to know, where do you fall on this? Because I am left coming out of these conversations, not not even knowing where I fall on this spectrum of opinion. >> Yeah, right. So attribution is always has always been like a bit, a bit of how the hard question to answer simply because when you do an attribution, it's only based on what you can see. And so that's why we have a multiple threat actor naming and all that stuff,

**[10:12](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=612s)** simply because there is multiple vendors and all of them are seeing only a part of the story or part of the what they are looking at, right? >> And certainly attribution. We, like people who have been in CTI, have sort of argued about the value of attribution, and usually that sort of falls in, settles into. Well, attribution helps you sort of predict what they're doing next or know where to look. I think that's where people start to say, well, because of the tools being able to be fingerprinted, we kind of get that anyway. What do you think? >> Yeah. That's a, that's a that's a good one, I think. I think so if we, if we think about AI, CTI or AI, how attackers are leveraging AI today and, and if we think about attribution, when you have a look to a cyber attack that have been conducted by an autonomous AI agent or even an AI assisted assisted agent or something like that,

**[11:08](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=668s)** you are not looking to human traces as before. So from that, what you are looking at is really different to what we used to have. So that means like all the TTPs and all the information that we've been collected before may not be relevant anymore for doing attribution and CTI and more, but that doesn't mean, attribution is dead or CTI is dead or TTP is dead. It it means like TTP or at least CTI I should be doing we should be doing CTI differently than before, simply because the way we are looking at a cyber attack now, it's completely different than before. When you look to a cyber attack, you are now. It's when there is an AI agent. What you are looking at is traces that have been generated by an agent and not a human. That's why skills, agent.md, CLAUDE.md,

**[12:00](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=720s)** whatever agent have been used are relevant into the CTI process. >> Yeah, it is so interesting. I was thinking about I was analyzing this report about a recent attack, and they essentially used MD files as part of it, and it really made me realize a lot of what we rely on in cyber threat intelligence and cyber cybersecurity for detection isn't really built to look for, like natural language strings that are the threat or the detection that to be looked at. And so it's it's it is definitely a change in the way we have to to look for these things the way we share that information. So thank you so much on your thoughts. I want I want one more question. We might be squeezing for time, but I really am curious about this because we talk about this a lot on our,

**[12:51](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=771s)** our podcast. And that's the targeting of supply chain. Supply chain has always been such a difficult nut for us to crack and to figure out how to handle it in cybersecurity, how to track it, communicate it. Do you feel like AI has made that worse? What are some of the things that you're seeing in supply chain that people need to realize in supply chain attacks that people need to realize is is different in the world we're in? >> Yeah. So multiple things. So to me, I think supply chain is part of the AI ecosystem simply because everyone is deploying coding agent using coding agents, but no one is watching what the AI agent are doing. And that's a risk because your coding agent can decide to install a package and this package can be compromised and attackers know that. So that's why they are compromising malicious package because for them this is

**[13:42](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=822s)** an opportunity to compromise organization. So to me there is multiple thing we talk about agent, artifact, adversarial, prompt and more. But there is a whole ecosystem around AI, npm package, all the malicious packages that can be all the packages that can be compromised like that are a risk for an organization. But there is also MCPs, skills and there is public servers. We already saw it back in January when everyone was talking about OpenClaw. They were the the outbreak with ClawHub. I'm not sure if you remember the bunch of skills. that was malicious and everyone was downloading them into their agent. So the whole AI ecosystem is also a new attack surface that we need to to to be to protect and to to prepare against potential cyber attacks. And you're right. Today, the technology or at least the security tooling we are deploying are not there

**[14:34](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=874s)** yet. But I think it's coming and the industry is moving forward. That's also why we created Nova. It's an open source project for detecting adversarial prompts, where it can be used for monitoring agent and detecting the traces. So yeah, it's a it's not only about a supply chain related to packages, it's supply chain related to the AI ecosystem. >> Interesting. Awesome. Thank you so much for coming on. That was the most packed guest podcast that I think we've had in a while. Thank you so much again. And we'll keep and we'll keep in touch. We'll keep looking at your work and maybe we'll have a chance to bring you on again in the future. >> Thank you very much for the invitation. Again, thanks. >> Thanks for listening to Episode 29 of the Threat Intelligence Podcast, recorded live at Black Hat Europe in London with podcast co-host Rachel James,

**[15:24](https://www.youtube.com/watch?v=bJCw9Vs6rIA&t=924s)** co-lead of the Gen AI Security Project's Threat Intelligence Initiative. All opinions expressed by the host and guest are theirs and theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work. And don't forget to check out the Gen AI Security Inside Track podcast, hosted by project co-founder Scott Clinton on all your favorite podcast platforms. This series is produced by the Gen AI Security Project with help from RumRunner Media. I'm Dave Hatt.
