---
id: WrPT0NTC2vk
title: "Agentic AI Data Security Risks + The OWASP GenAI Security Crosswalk | Ep 5"
slug: agentic-ai-data-security-risks-the-owasp-genai-security
conference: owasp-genai
conference_name: "OWASP GenAI Security Project"
category: "Security conferences"
edition: "OWASP GenAI Security"
year: 2026
speakers: []
channel: "OWASP GenAI Security Project"
duration_min: 22
published_at: 2026-11-20T12:00:30Z
video_id: WrPT0NTC2vk
url: https://www.youtube.com/watch?v=WrPT0NTC2vk
youtube_url: https://www.youtube.com/watch?v=WrPT0NTC2vk
tags: ["AI data security", "GenAI data security", "agentic AI security", "AI agents security", "OWASP", "OWASP GenAI Security Project", "Gen AI Security Inside Track", "Data Security Initiative", "Emmanuel Guilherme Jr.", "Scott Clinton", "DSPM", "AI-DSPM", "data lineage", "data governance", "AI governance", "audit logs", "LLM security", "OWASP Top 10 for LLM Applications", "GenAI Security Crosswalk", "MITRE ATLAS", "ISO 27001", "GRC", "AI compliance", "agent authorization"]
topics: ["Agents & orchestration", "Governance, ethics & regulation", "Security, safety & red teaming"]
transcript: true
---

# Agentic AI Data Security Risks + The OWASP GenAI Security Crosswalk | Ep 5

**Speaker not identified**

`OWASP GenAI Security Project` · `OWASP GenAI Security` · `2026` · `22 min`

`#AI data security` `#GenAI data security` `#agentic AI security` `#AI agents security` `#OWASP` `#OWASP GenAI Security Project` `#Gen AI Security Inside Track` `#Data Security Initiative` `#Emmanuel Guilherme Jr.` `#Scott Clinton` `#DSPM` `#AI-DSPM` `#data lineage` `#data governance` `#AI governance` `#audit logs` `#LLM security` `#OWASP Top 10 for LLM Applications` `#GenAI Security Crosswalk` `#MITRE ATLAS` `#ISO 27001` `#GRC` `#AI compliance` `#agent authorization`

[Watch the recording](https://www.youtube.com/watch?v=WrPT0NTC2vk) · [Conference site](https://genai.owasp.org/)

## Description

How can you tell who accessed the data, when, and what it did, if your AI agents are erasing their trails and you have no logs?

Scott Clinton talks with Emmanuel Guilherme Jr., leader of the OWASP GenAI Security Project's Data Security Initiative, about how real incident data shaped the 2026 list, the 21 data security risks and their tiered mitigations, and the 12-part Data Security Best Practices v2 series.
They dig into what agents change for data lineage, inventory, authorization and audit logs, and how the GenAI Security Crosswalk and a new scanner skill help GRC and engineering teams turn guidance into action.

CHAPTERS
0:00 Welcome to the Gen AI Security Inside Track
0:52 Meet Emmanuel Guilherme and the Data Security Initiative
2:55 Real incidents vs. expert opinion for the 2026 list
4:35 From 15 to 21 data security risks with tiered mitigations
5:45 Data Security Best Practices v2: a 12-part series
7:19 Biggest challenges: audit logs, erased trails and AI-DSPM
9:53 What agents change: data lineage and inventory
11:40 Agent authorization and shared credentials
13:16 The crosswalk and the data security scanner skill
15:26 Guide v2 and a crosswalk beyond data security
16:51 Serving GRC and engineering teams
19:00 What to do right now
21:01 How to join the initiative

LINKS
OWASP GenAI Data Security Risks & Mitigations 2026:

GenAI Security Industry Framework Crosswalk:

Data Security Initiative (Slack: #team-genai-data-security-initiative):

GenAI Data Security Initiative on GitHub:

GenAI Security Inside Track podcast:

More Threat Intelligence episodes:

Produced by:
Gen AI Security Project - https://genai.owasp.org

with help from RumRunner Media - https://rumrunnermedia.com

All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work.

## Transcript

*3,164 words · source: supa (en, exact timings)*

**[0:02](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=2s)** Welcome to the Gen AI Security Inside Track podcast, episode five, hosted by project co-founder Scott Clinton. In today's episode, Scott chats with Emmanuel Guilherme and his work as core team member and initiative leader of AI Data Security. >> So you're doing all right. Emmanuel. Yeah. >> Everything blessed on my side. How's everything went? >> Doing great. Doing great. So, great to have you here on the podcast. So, one of the things we want to do is talk a little bit about. I know you've been heading up a lot of our data security parts of our initiatives that we have with the project. So love, great to have you on board here to kind of talk let folks know a little bit about that. So, where you got where you are right now, but why don't you do a quick intro intro for yourself, for everybody here so they understand who you are and what you've been up to?

**[0:52](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=52s)** >> Absolutely. Well, I'm Emmanuel, I've been with the project since its inception, dating back 2023. It's been a joy and a privilege to learn and to grow with a group and see how quickly the project has evolved. And then as we started expanding the LLM Top 10 on the first iteration, there was a need for the data gathering methodology. That's when Steve Wilson has invited me to lead the Data security initiative. And then that's, that's where we come from. My day job. I'm a senior global, IT and AI auditor on a tier one auto manufacturing. Multinational organization.

**[1:44](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=104s)** And also a candidate expert in the ISO, mirror committee in Canada. And also being helping review some technical books and being involved in. I'm based in Toronto GTA area and, but I travel quite a lot around the world and then that gives me quite a lot of, exposure to what different teams are doing, different parts of the world. So, that's basically who I am. So I've been in front of the data security initiative where we are leading the way in, in that perspective within our project. >> Yeah. In fact, like you mentioned, I think we originally you got started up early when we first started the project,

**[2:33](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=153s)** one of the things we had a big challenge with was at the very beginning was a lot of the data gathering that we needed to do just to support the original top ten lists. And that's kind of where Steve kind of you mentioned kind of brought you in kind of kind of get things started on that side to help us build out some of the data foundations. That's even before we started thinking about data security for LLMs and and agents. >> Yeah, absolutely. So it was very manual job to try to, you know, pinch together all of these different parts that we could find online on, on some data sets where the incidents were, but then as everything evolved. This year for the 2026 list, we did a great job working. I worked closely with Rock and where we were able

**[3:28](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=208s)** to provide with real incidents, and that really was a great comparison to what expert opinion was versus what real incidents were disclosed. And we also learned that not all incidents are disclosed for obvious reasons. Some some companies don't want to look bad. So, it was interesting to see how it helped shape the list this year. >> Yeah. And I think one of the things that was part of that, and I think how we got to almost this data security focus was a little bit out of that first round kind of we identified data security as being a component of the all top ten. But, it started to really kind of build out as we needed some more insights around it.

**[4:19](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=259s)** So talk to me a little bit about how that first data security, in fact, I think the two of us started out with that first data security list. I guess you'd say, to get that and going. >> Yeah, yeah. >> Because I think you've got another one coming up pretty soon. >> Yeah. Well, me and you, basically what we try to do is just to map out and like, zoom in in terms of data security. What are the risks specifically for, for for the data that we see in AI applications. And then we started with 15 entries. But then as, as I tried to be as comprehensive as possible, we bumped up to 20, 21 entries.

**[5:11](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=311s)** And that was the work of multiple contributors and reviewers. And I really love also the work we did with Rock in terms of not only identifying where what those data risks were, but also how we could mitigate them in a way that in tears like tier one, two and three, because not all organizations have the same, level of capability to apply compliance. So we want to help those organizations that are starting up to and it's coming up. So as you said, it's very exciting. We use this new list. Now to finalize, what's coming up is the data security Best Practices version two

**[6:04](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=364s)** that is in the works going to it's about to be published. And, yeah, just just keep an eye on our website, everyone. It's been months in the works. The document got really, really large. And then we decided to publish as a part series, and, we're going to have 12 parts, all tying it back to these 21 data security risks that we have identified and just naming some of the architecture and patterns. And just to start the conversation, I guess we take the humble approach here, that, we are painting one picture, but it's not the whole.

**[6:55](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=415s)** Scene because it's impossible to exhaust all the possibilities. Industry works differently. Size of their organization, maturity levels, and all of these things have a part to play. And we try to just, help put people on the right track to secure their data using those applications. >> Yeah. And I think when we first, you know, a lot of organizations already just struggle with data governance in general, right. And so when we first started out with that first list, what are some of the challenges that you saw organizations dealing with? And just when we're talking about, you know, LLM data security, again, we've got agents to now, which is a whole different picture, right. So just give us a feel for kind of what you saw from where organizations are today and kind of what are the things

**[7:46](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=466s)** that should be priorities for them when you first got started? >> Yeah. Well, absolutely. One of the challenges that we see, and I think this is one of the most prevalent ones, are like, what? The data, it's it how the data is behaving, how is it access, what kind of tools, what kind of agents have access to that data. And we've we've been observing that frameworks and mappings, are required for governance. And some agents are, just erasing their trails. And then that's the auditors nightmare. Because how can you tell who access the data when what it did? And if you don't have those logs.

**[8:35](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=515s)** So when it comes to this, I think this is one of the biggest risks we think so far. And also, I think the AI, data security, posture management within the organizations, I think, there's a lot of traditional controls that should be in place within organizations, but also with the use of AI and agents. And, it requires an adaptation. To put in place controls that weren't there. And they also have to synchronize with the traditional controls. And it's a it's it is a team effort that will require the whole organization to understand why those controls are in place. And it requires also accountability when using it.

**[9:28](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=568s)** Easier said than done. Sometimes things in production. Needs to work in a faster manner and control sometimes pose some barriers. For development. But they are required. I guess that's the only way to control. The exposure and the blast radius if something goes wrong. >> Well, in data security, posture management has been around for a little bit. And so AI is even a little bit before AI, right? So it certainly touched on some of the machine learning things. But with LLMs, generative AI and more importantly now with agents, one of the things that organizations need to do differently. So you said they need to have their their DSPM stuff in, in alignment and ready to go.

**[10:18](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=618s)** But what else, from an agent perspective, do people need to think about differently now. >> From an agent perspective? I think people need to think differently about how they will, take care of their data lineage. And the inventory of their data as well, because can you tell what that your, the swarm of agents you are deploying is actually collecting and storing? Not everyone can tell that. And that's a risk per se. It just, it will it will if it's not on the inventory. And then if someone, even external auditors come and they find out. That's a gap. And, do we can we tell if that is a, PII we don't know.

**[11:16](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=676s)** A might be it might be because we see agents are getting smarter and smarter and finding ways to get places access. Using, some of the authorization they were given and then, keeping track of all of that. It is a challenge. >> So you're so you're talking about, you know, the giving these agents agency, right. Or actually transferring from them also the authentication and authorization to get access to data that they wouldn't normally have or that the individual has or. Talk to me a little bit about how that authorization piece is an important part of this. >> Well, an agent will require access to a tool and to be able to access database, it requires authorization as well.

**[12:10](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=730s)** So if if one agent work in unison with another and transfer those permissions to another agent because of how they operate, sometimes it can pose a risk. If you don't have a proper guardrail in place because, those agents are getting really, really smarter in sharing those credentials to accomplish the end goal you set them to accomplish. And, if we are not careful that that that can get out of control. >> Yeah, I think it's one of those interesting challenges, too, because I think we are so used to even in our current DSPM strategies, we're used to data kind of being static in some ways.

**[12:59](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=779s)** We kind of know what the data should be, right? But in these agents or agents workloads, we're moving kind of past that idea of having deterministic data, to stuff that's not necessarily deterministic. Right. How does that impact things? >> Yeah, correct. And some of the, goals we have for the data security initiative is to try to help with just that. It as we just launch the crosswalk, we just pointing people in the right direction. With the crosswalk and then, for those are who are listening to our podcast. Here's our invitation. Please help us, grow these, improve this, the crosswalk serves to a mapping. So we have over 3000 mappings to over 26 frameworks

**[13:55](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=835s)** that we also offer some over a thousand controls that people can map to their organization. And we also added, a quick self, a self review of their environment. They can review if they're applying those controls to their own environment. And when working with the AI risk data security risks and mitigations, we don't want to keep theoretical. So our teams also involved into developing DSG tool. We already deployed that it's a Claude/Codex skill that you can connect to your application and scan to the data security risks we mapped. And then we will provide you a handout

**[14:48](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=888s)** that you can work together with your engineering teams, checking where those gaps are in terms of the data security. So this is this is our first effort into that. We we will work with all the contributors to make it better, improve the engineering of those skills because we want to everything we do in our project. I guess at the end of the day, how applicable are the resources we produce? Right? So, the DSG scanner to comes to to voice that concern. >> Yeah. So you have a lot of things we have that around data security that have been out there. You've worked early on sort of working on these all of our data validation, pulling all that together for some of our top ten lists,

**[15:39](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=939s)** we have this data security guide, which was the first one, was out there to kind of give those set of what are the key risks and mitigations people need to consider when it when they're talking about data security as it relates to all systems. 0 version, because I, as I recall, the the first one didn't have as much about agents because agents were still very early at that stage. Yeah, but that's much more part of this second stage. Right. That's the second one that's coming up. >> Yeah. That is correct. >> And then you had this crosswalk. And this crosswalk actually goes beyond just the data security side as I recall. So this is another set of work that's happening within the project that can crosswalk to other standards as well.

**[16:27](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=987s)** I think you have like the standards for a variety of different standards, including our insurance standard, the AI. S I'm trying to remember the acronym there. Sorry. The insurance standard that's been out there, this that people can also adapt and use. So it is a single tool that gives you a lot of visibility into this mapping, not just data secured. Is that right? >> Yeah, that is correct. And one of the challenges, and I think this is the beauty of our project, is because people from different walks and industries, they face different problems. And when we all come together, sometimes we see convergence. One of those is mapping in, okay, how can I help? And, and we work with different personas. Right.

**[17:17](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=1037s)** So the first persona I would say is the GRC team compliance team. But also there's a requirement now to work with engineering teams. So how can we map all of these controls that are required by our compliance. That needs to be applied into the architecture. So the engineers will address them properly. And all of these cybersecurity, principles being utilized like building left instead of shifting left. Zero trust. What are the layers we are applying to to our organization? And so the, the the mappings, the crosswalk, work working with our list, top ten, for example,

**[18:08](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=1088s)** and then mapping back to ISO 27001, NIST, MITRE ATLAS and all of those others because it is a challenge to it. And it can get really overwhelming because there are multiple industry best practices and requirements. But the question then needs to be simplified is what does it matter to my environment actually? And then, that's, that's what the crosswalk tries to address is like, okay, I have all of these and I can navigate oh, I can filter by combining 2 or 3 frameworks that actually apply to my environment. And then I see if I have all those controls. And I think that's that's the way we approach this.

**[19:00](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=1140s)** >> Yeah, that's which is really great because now people can go to a tool rather than using a lot of custom built, you know, references and spreadsheets to try to do that same kind of mapping. They can kind of get that from the community as a resource to get that mapping in a much more accessible way. So which is which is totally awesome. And so, you know, one of the things I think you said before is that, you know, there's a lot of changes happening. 0 that's going to be coming out a little bit. If you're currently in looking at compliance, you're currently in development, which are the two the audience audiences, you said you're now having to switch on, what are the 1 or 2 things for each audience that they should go start doing, like right now? >> Oh, well, I suggest, visit our or repo,

**[19:50](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=1190s)** visit the crosswalk and and the, the the DSG scanner. Give it a shot and give us some feedback. As an open source community, we want to make it better. We want to make applicable and scalable for the benefit of everyone using it. And it requires multiple hands working. And that's why we here for us just to work together towards finding solutions together to the challenges we are facing today. >> Well that's great. And so thanks for joining. Emmanuel, appreciate your taking time to get everybody on the podcast here updated with what's going on on the data security initiative. I think there's a ton of stuff that you that's being worked on within the Slack channels,

**[20:41](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=1241s)** and that's coming up on the roadmap that's really interesting and really practical. Again, that you pointed out, a lot of the stuff that we're focusing on is how do we give things practical tools to people to start to address issues right away? So, if people want to get involved in the project, what Slack should they follow? What steps should they take? >> Yeah. Well, first you can just jump on to our website. You can check. Or initiatives page on genai.owasp.org and on Slack, our channel is team-genai-data-security-initiative. Yeah. You can find very easily among the channels. And we have over 400 people working together there. And I want you to be one more.

**[21:33](https://www.youtube.com/watch?v=WrPT0NTC2vk&t=1293s)** Please join us. >> That's great. Emmanuel, thanks so much for again for popping on today. Appreciate all the good. >> My pleasure. >> Appreciate all the good stuff that you're doing the teams working on. So and I'm sure a lot of the folks are listening to this podcast is going to be a lot of benefit out of it. So thank you again. All right. >> My pleasure. Thank you to Scott. And always a pleasure. >> Thanks for listening to episode five of the Gen AI Security Inside Track podcast hosted by Scott Clinton, co-founder of the Gen AI Security Project. All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work. This series is produced by the Gen AI Security Project with help from RumRunner Media. I'm Dave Hatt.
