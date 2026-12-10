---
id: 43nnDQ8kMis
title: "Startup Stage: AI Infra - Vasilije Markovic, Co-founder & CEO, Cognee | Slush 2026"
slug: startup-stage-ai-infra-vasilije-markovic-co-founder-ceo
conference: slush
conference_name: "Slush"
category: "Business & industry events"
edition: "Slush"
year: 2026
speakers: ["Vasilije Markovic"]
channel: "Slush"
duration_min: 10
published_at: 2026-11-27T08:04:08Z
video_id: 43nnDQ8kMis
url: https://www.youtube.com/watch?v=43nnDQ8kMis
youtube_url: https://www.youtube.com/watch?v=43nnDQ8kMis
tags: ["Helsinki", "Finland", "Startup", "Pitching", "Scaleup", "Technology", "Entrepreneur", "VC", "Investor", "Tech", "Festival", "Event", "Conference", "Nordics", "Scandinavia", "Europe", "Venture Capital", "Innovation", "Growth", "Business", "Slush 2026"]
topics: ["Enterprise adoption & strategy"]
transcript: true
---

# Startup Stage: AI Infra - Vasilije Markovic, Co-founder & CEO, Cognee | Slush 2026

**Vasilije Markovic**

`Slush` · `Slush` · `2026` · `10 min`

`#Helsinki` `#Finland` `#Startup` `#Pitching` `#Scaleup` `#Technology` `#Entrepreneur` `#VC` `#Investor` `#Tech` `#Festival` `#Event` `#Conference` `#Nordics` `#Scandinavia` `#Europe` `#Venture Capital` `#Innovation` `#Growth` `#Business` `#Slush 2026`

[Watch the recording](https://www.youtube.com/watch?v=43nnDQ8kMis) · [Conference site](https://slush.org)

## Description

Vasilije Markovic, co-founder and CEO of Cognee, presents an open-source memory platform that turns a company's data into a secure, shared "company brain" that AI agents can reason over. He explains how memory lets smaller, cheaper models perform like top-tier ones, without GPUs.

Slush is the most founder-focused event on Earth, delivering actionable company-building advice while bringing together the who’s who in startups and tech.

Slush will be back on Dec 1–2, 2027 in Helsinki, Finland.

Stay in the loop:
slush.org
x.com/slushhq

## Transcript

*1,856 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=43nnDQ8kMis&t=6s)** [music] >> Hi everyone. Thank you for coming today and I'm going to talk about Cogni and what is it that we do. So when you try to use frontier models from OpenAI or Anthropic often enough you have a problem that they are very very general. Um they are very expensive for what they offer and they don't have really the domain understanding of your company. What I mean by that is if you let say say what is our revenue in the past year, your revenue could have one definition. Past year could be fiscal financial year year in Delaware starting in March. And um everything that you want to defined and predefined you need to always explain to the model every time you start doing something. If you use these models and you send

**[0:54](https://www.youtube.com/watch?v=43nnDQ8kMis&t=54s)** them some private data, it's going to end up on some servers in US and you might not be able to secure it. And the companies and their policies often enough want to keep the data to the back to the company, keep it private, proprietary and they don't really want this data leaked and and fine-tuned on someone else's models. These models also have no concept of time. They do not understand if you said something and your coworker said something, who should actually act on it and what would be the truth. Um there is a lot of this conflict resolution, temporal awareness that you need to build into them and effectively guide them through it. And they really serve a great need. They help with coding, they help with a lot of things and they've moved the needle forward. But our hypothesis is that this is just not enough. So memory is a shortcut to actually get

**[1:44](https://www.youtube.com/watch?v=43nnDQ8kMis&t=104s)** through these types of problems and where we excel is in complex reasoning cases to make a secure product with no GPUs needed. What do I mean by this? If let's say we have a marry that needs to sign some type of a contract, three agents would need to supply to Mary to effectively be able to complete her task, the project specs, the legal framework, and the pricing. All of these are changing facts. They can evolve. We might need new requirements to be added to the system. We might have the legal framework changed and something renegotiated at at any change at any time. The pricing might be adapted. So all of this requires constant refresh and update of the data system that needs to provide the agent with information. And it all needs to be secure. It needs to be

**[2:34](https://www.youtube.com/watch?v=43nnDQ8kMis&t=154s)** hosted locally and managed by us because this might be some secure defense contract we need to sign. And the problem is also that we might need to do that on a really large volume of data. Let's say we have 15 terabytes of data. Just managing that with GPUs right now is pretty much impossible or is going to cost you $1 billion, right? So what we do and what we provide is an ability for you to ingest the data from any type of a data source and build a permanent memory which is effectively an ontology, a system of rules and structures that enables your agents to navigate to the right part of the information it ever needs. This ontology in this case of Mary and her contracts is going to tell us who Mary is, what she does, what she deals with, and what is the contract about, the pricing, and all of the general information that the agent would need to

**[3:21](https://www.youtube.com/watch?v=43nnDQ8kMis&t=201s)** know every time it starts to access this data. As the agents read this data, agents produce their own data. They produce these reasoning tokens and you probably see in your Cloud Code Codex, Open Claw, Hermes agents produce a set of reasoning tokens that explain what actions they did, how they thought about certain things. This is very valuable information too. So we take that data and we process that data, distill it, understand it, and then effectively feed that back into the memory system. This data in the memory system allows us to effectively connect the dots. So if we mention Mary, if the Mary is the person that's managing that contract and if the agent found out that the contract was reassigned to John, for example, all of that's going to be in memory and next time, another agent is accessing that data to solve a different need, he's going to know what actually happened, where what agent learned and what was

**[4:10](https://www.youtube.com/watch?v=43nnDQ8kMis&t=250s)** the information in the company system. Cogni is built in such a way to allow you to build this type of a memory system, but to do that only with local models. So you don't need to process your data with Anthropic and OpenAI. You can run local models only on CPU, on your infrastructure, on your VPC, and that's something that allows us to with a very small model have the reasoning of a very high power model and expensive model like Fable and others, but without having to leak your data or to expose your data elsewhere. You do it on your infrastructure, you do it with our engine and our engine is also open source and you know, we have all of the GDPR, SOC 2 and other elements built in, but in effect what you can do is you can control and isolate your systems, your data, have it on you at any given point and then

**[5:00](https://www.youtube.com/watch?v=43nnDQ8kMis&t=300s)** enable again all of these agents to run in multiplayer, to enable your organization to scale, use a bunch of them at the same time and effectively have this network effects which allow to increase the speed and profit of any organization. These can also be used by an individual. A lot of developers, around 5,000 a month currently use Cogni just to improve their workflows and connect their harnesses and they do that by just installing a plugin in Cloud Code, Codex or Open Claw and effectively they improve their own personal workflows and often enough then adopt it in companies. So Cogni is pretty much free. It just costs you the hardware you need to run it, so you can just run it on CPU on AWS, Azure or your custom cloud. We are number one on leading benchmarks.

**[5:47](https://www.youtube.com/watch?v=43nnDQ8kMis&t=347s)** We've ran Locomo and Beam which are some of the conversational memory benchmarks and all the results are in in our GitHub repo and fully replicable. We are around seven times faster than the agents without Cogni. You know, what we save you is all that reasoning that Cloud Code, Codex and Open Claw need to do to come to the answer and they don't have to read all of those files again on your file system. All of that data, all of that memory is stored in a database and is accessible, is updatable and can be effectively accessed at any given point. Cogni is also cheap. We have a cloud offering which is only 10 cents per million tokens. So that's something that you can access and run yourself. We do this by using the small language models with a few hundred million parameters that can run only on CPU and take up to 2 GB of RAM and that allows

**[6:35](https://www.youtube.com/watch?v=43nnDQ8kMis&t=395s)** us to really scale out and use as much of the of the processing power of the CPU as as needed and avoid expensive GPUs which are in high demand. We have over 500 companies using Cogni in production. These are some of the cases we've seen in previously where we've helped companies like Bayer predict novel scientific hypotheses based on the existing scientific research. You help in education fields, finance and we are signing new clients pretty much every week now. Where we effectively excel is whenever an agent goes off the beaten path and needs to understand based on your policies, procedures and internal rules on how to act, that's where we can provide the valuable context and if the agent gets lost, we help it find its way back. As I mentioned, we have 500 companies in

**[7:24](https://www.youtube.com/watch?v=43nnDQ8kMis&t=444s)** production. We are backed by Pebble Bed. Pebble Bed is started by founders of OpenAI and Facebook AI Research. My own background's in for 10 years in big data and then in cognitive sciences where I actually helped and scaled a lot a couple of let's say startups in Germany that became unicorns and our team is now 25 people. We have an academic research team from University of Brown to other universities in Germany and then we have also people who have scaled systems in companies like Elastic where we know how to process systems that scale and build systems that can really serve any big enterprise but also mid-sized companies. We've built Cogni and we are quite active on socials. We see a lot of interest and people trying to use it at any given point, and we have over 200

**[8:13](https://www.youtube.com/watch?v=43nnDQ8kMis&t=493s)** contributors to our GitHub open source repo that built Cogni with us and spend time helping it and improving it. So Cogni knows, you can try it, you can set it up yourself locally, you can use it. This system that we built effectively allows you to set up local version of memory on your own devices, laptops. We also have a product that came on mobile phones recently that allows you to completely build memory on the phone and then sync it to the cloud, which is the first one on the market of that type. [snorts] And then effectively what you can do is you can launch Cogni as a server, give it to your co-workers, try it yourself, exchange, share memories, and be able to actually let your employees use and continue where you left it off and effectively

**[9:01](https://www.youtube.com/watch?v=43nnDQ8kMis&t=541s)** streamline the work by evolving this traditional data structures and data systems towards what is a graph vector memory and that that allows you to effectively have more multi multi-dimensional field to it. So it was a pleasure meeting you all. If you want to check out Cogni, you can go to this QR code. It's going to take you to our product where you can set it up yourself, download it and install it. The system in itself doesn't need much. You can run it for free on your laptop and doesn't really require even any LLM API keys. You can add those if you want and you can use any type of a local LLM, any database as a backend, and think of us as a indexing layer, a memory layer that can build and continuously improve your memory based on cognitive sciences

**[9:49](https://www.youtube.com/watch?v=43nnDQ8kMis&t=589s)** approaches that continuously refreshes, adds, and improves the system as it goes along. So yeah, it was a pleasure meeting you all here today. Thank you for Slash team for having me here and I hope I get to see you guys after the talk. Take care. >> [applause]
