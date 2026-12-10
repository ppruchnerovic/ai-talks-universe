---
id: C7HQkQ1dt_E
title: "Sako Arts - Computer Use Beyond the Demo_ Bringing Legacy Systems into the Agentic Era"
slug: sako-arts-computer-use-beyond-the-demo-bringing-legacy
conference: pydata
conference_name: "PyData"
category: "Practitioner AI conferences"
edition: "PyData"
year: 2026
speakers: ["Sako Arts"]
channel: "PyData"
duration_min: 35
published_at: 2026-11-20T16:47:14Z
video_id: C7HQkQ1dt_E
url: https://www.youtube.com/watch?v=C7HQkQ1dt_E
youtube_url: https://www.youtube.com/watch?v=C7HQkQ1dt_E
tags: ["Python", "Tutorial", "Education", "NumFOCUS", "PyData", "Opensource", "learn", "software", "python 3", "Julia", "coding", "learn to code", "how to program", "scientific programming"]
topics: ["AI in the SDLC & engineering orgs", "Agents & orchestration", "Evals, observability & reliability"]
transcript: true
---

# Sako Arts - Computer Use Beyond the Demo_ Bringing Legacy Systems into the Agentic Era

**Sako Arts**

`PyData` · `PyData` · `2026` · `35 min`

`#Python` `#Tutorial` `#Education` `#NumFOCUS` `#PyData` `#Opensource` `#learn` `#software` `#python 3` `#Julia` `#coding` `#learn to code` `#how to program` `#scientific programming`

[Watch the recording](https://www.youtube.com/watch?v=C7HQkQ1dt_E) · [Conference site](https://pydata.org/)

## Description

### Scope and Structure (estimated 30 minutes total):

Wonderful as an Open Agentic Platform (3 minutes)

- Headless and multicloud architecture.

- Support for multiple model providers and modalities.

- Connecting agents to enterprise tools, data, and operating environments. The Legacy-System Problem (3 minutes)

- High-value workflows that exist only behind a user interface.

- Why traditional integrations are often unavailable or too expensive.

-Computer Use as the last-mile integration layer.

The Production Architecture (6 minutes)

- Connecting agents to real desktop environments.

- Supporting Windows, remote desktops, VPNs, and customer-managed infrastructure. ● Separating agent execution from the desktop being controlled.

- Designing for restricted enterprise networks.

Capturing the Human Process (4 minutes)

- Recording experienced human workers.

- Using Gemini to divide recordings into phases and draft an initial SOP. ● Human annotation of actions, preconditions, reasons, and expected outcomes. ● Iteratively expanding the SOP when new branches or failures are discovered.

The Siebel Case Study (5 minutes)

- A complex, approximately one-hour back-office workflow.

- Operating a legacy Windows system without a modern API.

- Initial problems with latency, brittleness, and undocumented exceptions. ● Moving from a proof of access toward a reliable production workflow.

Reliability, Auditability, and Human Control (3 minutes)

- Live viewing and session recording.

- Approvals before irreversible actions.

- Human escalation and operational handoff.

- Recovery from unexpected screens and backend failures.

- Using execution data to improve the process over time.

Conclusion (1 minute)

- Legacy systems do not need to be rebuilt before they can participate in agentic workflows.

- Computer Use can make them accessible, but production success depends on architecture, process knowledge, observability, and control.

- The real opportunity is turning undocumented human operations into reliable and auditable software.

Topic and Relevance

Relevant for teams automating high-frequency processes in legacy systems where APIs are unavailable and operational control, auditability, and recovery are critical.

Audience Takeaways

How to make legacy systems available to AI agents—and how process documentation, hybrid interaction patterns, observability, and human escalation separate a Computer Use demonstration from production automation.

Talk Type and Approach

A technical architecture and production-engineering talk grounded in a real deployment, including its limitations, failures, and lessons learned.

www.pydata.org

PyData is an educational program of NumFOCUS, a 501(c)3 non-profit organization in the United States. PyData provides a forum for the international community of users and developers of data analysis tools to share ideas and learn from each other. The global PyData network promotes discussion of best practices, new approaches, and emerging technologies for data management, processing, analytics, and visualization. PyData communities approach data science using many languages, including (but not limited to) Python, Julia, and R.

PyData conferences aim to be accessible and community-driven, with novice to advanced level presentations. PyData tutorials and talks bring attendees the latest project features along with cutting-edge use cases.

00:00 Welcome!
00:10 Help us add time stamps or captions to this video! See the description for details.

Want to help add timestamps to our YouTube videos to help with discoverability? Find out more here: https://github.com/numfocus/YouTubeVideoTimestamps

## Transcript

*5,302 words · source: supa (en, exact timings)*

**[2:17](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=137s)** Als je je bedrijf gaat opschalen is [music] het tijd voor Shopify. Ontvang alles om te groeien zoals jij dat wilt. [music] Zoveel moge >> Can you hear me now? Perfect. So and the next speaker is Sako who is CTO of Wonderkind NL and a very big friend of our community. Please welcome Sako. >> Thanks so much for your warm welcome. And today I will be telling you something about how we at Wonderful

**[3:05](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=185s)** bring legacy systems into the gigantic era. So I will be explaining you on the technology how we did this but maybe most importantly I'll also be showing you one of the real use cases where we are doing this in production with a very large telco in Italy. But first of all I would very briefly like to introduce myself. As mentioned my name is Sako Arts, CTO at Wonderful NL. I have a background from the University of Eindhoven where I studied computer science and I was heavily involved in education early on since that always has been a passion of mine. And at this point I also helped set up the first data science education in the Netherlands. So the first masters and bachelors in Eindhoven and then also helped set it up in Tilburg University and the JADS Institute in Den Bosch.

**[3:53](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=233s)** From there I moved to Philips to do a little bit of research, mostly medical applications of deep learning. Found out that research goes very slow so quickly I also moved on to industry where I helped to set up a data science department at a software agency. I founded my own company, FruitPunch AI. Maybe some of you know it, but this is also why I'm a friend of the Pi Data community. Wonderful of FruitPunch is also a AI for Good community where we did challenge-based learning projects to have people learn how to do AI in practice by also taking them along with Sustainable Development Goal related projects. After four years I stepped out as CTO and founder and moved to Brightcape as a CTO of this consulting firm. And since February I started with Wonderful as a CTO for the Dutch market.

**[4:41](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=281s)** February sounds like relatively recently. It's a little over six months ago. In Wonderful time this is ages, but I can explain on a later stage. Besides that I also have my typical nerd hobbies. I'm a computer scientist, so I have a lot of domotica in my house that I never use for anything useful. I mostly spend my time debugging all of this. I help my friends and family pick out pick out new hardware and I play around with LEDs, so I guess the typical community member here has the exactly the same hobbies as I do. But that's enough about me. Very briefly about Wonderful. So Wonderful is a relatively new organization, just 18 months old, but we have raised 850 million in that time. You can see some of our investors, but if you're not in the scene, I'm not that

**[5:30](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=330s)** much, then you might not know them, but you will definitely know the companies that are our sister companies in these investments. So organizations like Slack, Shopify, Revolut, and Remote would be in same cohorts. We have 35 offices worldwide. The Dutch office is the European HQ. And from all the 700 plus people that we have worldwide now, over half of them are engineers. And this is very typical for Wonderful. We believe that we need to have a serious footprint in every country. Therefore we have so many offices in such a short time. And none of those offices are like satellite or sales offices. These are real engineering offices. At least half of the staff there is engineers, and I'll explain to you why. It's because Wonderful is basically a twofold company. This is basically what makes us unique in the

**[6:17](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=377s)** market. We have an agentic AI platform. I'll tell you about that in a second real quick, but we also have our deployment motion. We have forward deployed engineers, a very popular term in the market right now, which you all have heard on LinkedIn likely. But what that means at least for us at Wonderful is that in every country that we are active, we have an small army of forward deployed engineers, and they come and deploy our platform at the organizations. That means like most other type of agentic AI platforms will likely say, hey, here you have our platform. Here's the sale. Now bother some consultant to come and implement it with you. This is not how we work at Wonderful. We come in ourselves and we come and implement it with our forward deployed engineers. This makes that we both have a platform and basically the consultants to deliver it. And therefore

**[7:05](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=425s)** the combination, the unique USP of Wonderful is actually time to production. We take agentic processes into production in a matter of weeks instead of months. So the fastest deployment that we ever did in production was 5 days. Well, that was in a Colombian telco, and there the rules are a bit iffier than here in the Netherlands. In the Netherlands it will take at least 3 to 4 weeks, but that is still the speed that we can move by bringing agentic AI into production. So no MVPs and pocks. We do this using the agentic OS, and this is also where we what we will use to connect to these legacy systems, which I will do a deep dive in in a sec. Very briefly about the OS or our platform. It basically has four main pillars. Our

**[7:53](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=473s)** wonderful agents. These are conversational agents, so agents you can reach over phone. The application of the platform has been optimized to do very low latency real-time AI, meaning that if you call with an agent of Wonderful, you'll get a chain of algorithms from speech to text, LLM, text to speech. And in the meantime, you have denoising algorithms, end-of-turn algorithms, interruption algorithms running. And all of this is a round trip time below 500 milliseconds. This means that you have a can have a very natural conversation with these agents, and this is what the core of the platform has been optimized for. This is what we do with conversational agents, but we also do back office agents, so agents that work system to system and internal agents that support employees of enterprises. Secondly, we have a wonderful system. At a certain point, if you have a lot of agents in production, you would also

**[8:40](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=520s)** like to monitor them. Obviously, we have dashboards and all that fancy crap. But more importantly, sometimes you also want the humans to interact with them. We often do that in the source system, so the system that the humans are already working in. But if those are not capable enough to have decent human in the loop, we built a wonderful app on top of that. And at some point, we actually came into the next problem. We had an organization that really wanted to do agentic AI with us, but the issue is that the news the SaaS vendors of this world, so think about Salesforce and SAP, they are very very aware of the SaaS apocalypse that's coming. And because they are aware, they start to tune up their API pricing. And this is in the end where wonderful systems is an answer. We tried it out on ourselves first. We thought like, hey, can't we just replace

**[9:27](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=567s)** these systems? They are basically databases with a UI on it. How difficult can it be? Well, we tried it out. Not too difficult. We took four weeks to replace Salesforce inside of our own organization. So four weeks from start of the project in until 100% adoption with over 150 sales guys worldwide. And we're now doing that for enterprises as well. So we're doing complete rebuilds of these systems in a fully agentic way. We are replacing ERPs and CRMs with enterprise organizations. Lastly, we have the wonderful code and wonderful AI gateway, which are answers for organizations that have no control over their AI spending. They love cloud code, but they have no idea how much people using it. And this is basically a gateway including FinOps and governance. I guess the boring stuff for you guys,

**[10:17](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=617s)** but for for enterprises this is really important. Um and in this case it mostly enables all the people that work into the organization to use any type of model that they want. So we host open source models for these organizations to use them, but also connect through to Gemini and Tropic and OpenAI, whatever they wish. All of that builds on the wonderful Agentic OS, which is multi-cloud, meaning that it can run on every hyper scaler that you would wish, but also it can run on local on prem and even air gapped on prem environments while it is protected by all the certifications that you can wish for. We have a got to catch them all strategy when it comes to certifications, so we're even certified to do financial transactions. That's enough about wonderful. Let's dive in on what we are going to do today. We are going to connect to legacy systems. And the

**[11:05](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=665s)** thing is not all systems live behind an API. This is the beautiful world that we would like to live in as engineers, but sadly this is not the case. And with wonderful we always have the goal we need to connect with everything. And this happens a lot that I speak to enterprise architects and I come in and I tell them yes, we we connect with everything. And then they laugh at me and they point and say haha, no, but we have this legacy system from the 1980s. No way you can connect to that. And then I say hold my beer. And this is where computer use comes in. So I'm going to show you a very sleek marketing video for 20 seconds. Um can you hear the audio? Yes no? I get a combinations of yes and no. It's also just a very fancy optimized

**[11:56](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=716s)** for LinkedIn visual representation of what we are doing with computer use. But I guess this is also the least interesting part. The most interesting part is how it actually works. So obviously you can already ask Cloud Code and various of these Agentic systems, hey please use my computer and click on these buttons. And that works. That works kind of well. However, it's very far from a production system. So what we're talking about today is connecting real product production systems, legacy CRM for example, and connecting those to agents in the cloud. Right? To be able to do that, that connection needs to be persistent, that connection needs to be stable, it needs to have authorization, it needs to have logging it and it needs to be trustworthy. So there is a whole ordeal that you have to deal

**[12:43](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=763s)** with besides just having a computer or an agent click on your desktop. And this is basically why we've developed this. We have developed a desktop environment where we can basically spin up a VM with any type of operating system running on it, a stable computer use tool, a tool that we developed that abstracts away for the AI what OS is running underneath there, what connection it uses to actually do the control. And this is then one stable computer use tool that the agent is able to use. And this we only use for last mile delivery, meaning that obviously for us and for the enterprise it's still best to connect directly via APIs if those are available. This system has been specifically developed for those systems that do not have an API. So how does that work? When we are in an

**[13:31](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=811s)** agentic loop, the we basically get in a screenshot from the desktop. The model starts reasoning about it as you would be familiar with. Then it comes up with a small batch of actions. These can be mouse movement, clicks, typing. It executes that micro batch of transactions, makes another screenshot to confirm whether this went okay, and then redoes this all over until it has finished this task. Then you think right, yes, this is a very trivial loop and this burns an amount of tokens like you don't even know. It is it is not a very cost-efficient process to do it like this. So in a second I'm going to show you how we've also optimized this. But this is basically how it works. We have a

**[14:17](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=857s)** wonderful back office agent that uses the computer used tool that I just explained to connect to the wonderful runtime controller. This then connects to the computer used provider, which can also be a VM VMware, for example, running inside of the enterprise network. And from there, it can use the various ways of remote connections from VNC to RDP to connect to the enterprise UI that's running on this well, let's say Windows XP system. So to give you a little bit more insight on how the reality of this looks, I'm going to tell you about Siebel. Can I see some hands who know Siebel? Yeah, good there are only few cuz it's horrible. This is Siebel. So Siebel is a CRM that has been built in the 1980s, has been bought by Oracle, and there are very serious enterprises.

**[15:06](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=906s)** We're talking telcos on the size of KPN in various countries worldwide that use this system as their primary CRM. That means that all the client data, contract data, all that information is inside of this application. But as you can see, it doesn't look very user-friendly. And if you have a little bit of an old version of this program, which many organizations still have running, it doesn't have any API. What that means is that if you want to change your contract with, for example, this telco, you go to the website, fill in a nice form, someone gets an email with a generated PDF that explains what you want, and then they go log into a VM, go to their system, and they start typing and changing and clicking buttons. It's a very complex system, so you need serious training even to be able to do

**[15:54](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=954s)** that. And then obviously, this takes a person like 20 or 30 minutes. It's unscalable, it's not fault tolerant cuz people are literally typing over information from a printed doc. So this is not scalable at all, but this is how many enterprise people are organizations are still working. For the telco that this use case is about, there were 60 people doing this all day every day. Well, time for some agentic automation, I would say. So, how did that work? We started with uh basically a description that they developed to onboard new people into that team because people were obviously leaving this team all the time because all you have to do is type over information all day. So, they had a description of what they did, uh virtual machine and the AI agentic loop that I just explained to you, right? So, when we first did this, we deployed this

**[16:43](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1003s)** computer use tool that we had developed. We gave it uh the description of work and then we fed it into the AI and said, good luck. It took the AI 25 minutes, which was slower than the humans and it burned about €80 of tokens. Uh it might be slightly just it would be more expensive than the humans uh in the end. So, from there we still have no way of actually calling this a production-ready system, but then we started developing the whole loop further. So, we went first, of course, uh where was the initial problem? Why did it take so long? The AI uh ran up in unexpected situations all the time. What actually happened is that, of course, the description of what a person needs to do, it was all wrong, right? The default is always in the same place. It

**[17:31](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1051s)** is between the keyboard and the chair, uh right? That is where most mistakes are made and that's also the case here. So, the whole description of what people should be doing in the system with the screenshots, etc., all of it was outdated. It excluded many steps. So, of course, we first went to uh let's just start recording people that do this work, right? So, we uh put uh recorders on the desktops that they were working on, recording as they go along and uh make changes to the contract. Based on these recordings, we snipped those up, like we chunked those recordings, threw them all into Gemini and asked that, hey, can you give us a proper description of what this tool is actually uh what these people are actually doing? So, Gemini generated a very elaborate uh um uh set of tasks that that that agent would need to be reproducing. From there

**[18:21](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1101s)** we started annotating that. So this is just human work, right? We annotated like okay, these should be clicks, these should be typing, this is a common pattern, this is an uncommon pattern. So a lot of human work actually in optimizing this. And this became a feedback loop that we updated by sending this to the people that actually did the work. So a lot of human work in this part. There is sadly still no escape for that. That ended in what we actually were able to do is a mostly RPA system. So as I explained to you before, this whole loop would cost you €80 of tokens, right? It was ridiculously expensive. So in the end, obviously it's a lot more efficient to just use scripts. Scripts that interact with the Windows UI, scripts that do Playwright type of interactions with the

**[19:11](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1151s)** browser. All these types of things are way more efficient than have a LLM just completely do computer image of a computer vision on your image and trying to reason over what it should do next. However, that does not mean that that part is useless. Because the problem with classical RPA is that once your script ends in a result that it didn't expect, then your entire RPA chain breaks, right? It completely breaks down. And this is where the agentic loops comes back in again. So mostly we try to script for all common situations, but when something happens that the script does not expect, then the agent comes back saying it start reasoning over and starts to escape the situations that it'd been in. Right now this this loop is active for 60 VMs running in parallel all day processing this information. Obviously it would be way

**[19:59](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1199s)** more efficient to just throw out Sybil, but that's sadly not the world that we live in with these types of enterprises. So this is then the best solutions. Right now this takes about €1.50 of tokens average over all various use cases, and we can process all these cases including clicking, typing, etc. in about six minutes per case where humans would take almost Uh so we're really sped up the process. Besides that, you know exactly what has been done. These AI's are recorded throughout every interactions. All of these interactions are labeled and annotated. All choices and reasoning that the AI is doing ends up in your audit log. So the audit logging is also way better than it used to be with humans. All decisions that have been made are written and are part of the

**[20:48](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1248s)** audit log. You can lively interrupt the agent as well during execution. So we have these dashboard overviews that look like a security room where you have like all these desktops of agents clicking on buttons and you can like, hey, this is a weird one. I'm logging in and then you can also interrupt the agent during execution. And in the end, this makes the entire process not only quicker, cheaper, and more scalable, but also more audible, safer, and better for the end user because a lot less mistakes are made. End result would basically look like this. Let's see if my internet works like having movies in your slides. Oh yeah, there we do go. So what you see here is the wonderful Agentic OS. I see that the colors are not that great, but here you see the Sybil desktop. And at the top

**[21:36](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1296s)** you saw the reasoning of the model. And this is where you see the model clicking around, validating user input. And this is basically also the speed that it can run at. It will create new items inside of the CRM. And again, this is running 60 of these desktops in parallel as we speak. So it's also very scalable. And this is basically what we at Wonderful are also in for. We are always trying to be ahead of the curve. When OpenAI develops something new, we figure out how we can actually bring that in in enterprises and make sure that it is production ready, to make sure that you can actually use it at scale and make sure that you can trust it safely. And this is basically the basis that we're in.

**[22:23](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1343s)** And we are ahead of the curve in that. Skills and tools are very common concept that we already had standardized six months before and Tropic standardized it for the rest of the world. We have an agent builder that automatically builds these agents. These can be self-healing. We have the apps that I told you, the virtual machines. And as we speak, we are also working on what we call enterprise super intelligence. But that's still secretive work that I can't tell you about yet. So maybe in the next event we can talk about this Last, I would like to thank you all for your time. I hope you learned something about the agent computer use and bringing legacy systems into the agentic era. Let's connect and if you have any questions, feel free to approach me also now or after the talk. Thank you all for your attention. >> [applause]

**[23:14](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1394s)** >> Okay, so are there any questions from the audience? >> You mentioned that most of your free time is spent fixing your home automations. But Mark van Male has a question. Do you Do you also fix printers and do you know how to replace a toner? >> I do know how to replace a toner because I worked in IT and then I mean like the replacing toner and then I did together with my van Male. So he knows all my toner changing skills to the brim. >> He says hi. Another question. >> I was just curious. You were talking about the

**[24:01](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1441s)** employees helping you automate their job. Were they very cooperative in that process? >> This depends, right? So in this process they were quite cooperative because honestly this is the type of work that nobody wants to do. Like they had a lot of churn in this team already and they really wanted to only monitor these agents. This is what we see quite often if we do these types of processes. Similar for example when we look at um call centers etc. Um there are honestly a lot of people that don't really want to be there but there are also a lot of people that want to make sure that these processes are very smooth. So what we often see with those types that we automate let's say somewhere around 70% of the work meaning that also 70% of the works forces still relevant on that process for monitoring

**[24:48](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1488s)** it and then we also think about rescaling. So the thing with Wonderful is that we do not just build stuff drop it in and then move out. We actually have what we call deployment strategies. These are basically change managers that do not only think about hey how can we identify this but also what is the future of this team where these people going and what can we reskill them in. So in this case most people were actually glad that they didn't have to touch Sybil anymore which I can understand. >> Interesting thanks. >> Hi thanks for the good presentation. I wonder at the beginning of your presentation you mentioned that SaaS companies are losing ground and you use Salesforce specifically in your example. I wonder what makes Wonderful immune to that fate

**[25:37](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1537s)** because it could basically happen to your company as well right? >> Um yes definitely. So the the graph that I just showed you one slide ago it has timelines of six months ahead and that is basically the time that we are in front of our competitors and in front of technology when it comes to completely automating it. So yes we try to be six months ahead. That's all that we can do. So that's the also the type of contracts that we have with enterprises. We don't have like consulting fees and all that type of stuff. We have all the everything in the platform is exportable so it's way too easy to just take it all out move it into I don't know Azure and then leave Wonderful entirely. So we need to make sure constantly that we are in front of that wave. So that's all that we are six

**[26:26](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1586s)** months in front of the wave. >> Hi thank you for talk. Uh I was wondering, you mentioned that it would be very that's very expensive to use computer use for everything, so you switched to RPA scripts basically. >> Yeah. >> Do you also automate writing the RPA scripts? >> Of course, yes. So I think it is lower than 1% of the lines of code that we actually touch ourselves. I have one of my guys who does a lot of agentic engineering and I asked him recently like, hey, what IDE do you actually use? And he said Vim. I said you're like 24 years old, right? How do you even know what Vim is? And he was like, yeah, I don't need an IDE. I just have Cloud Code and then I use the terminal and I learn myself Vim to be able to change those three lines that I

**[27:15](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1635s)** change every day. So yeah, most of it is agentic engineering. >> Great, thanks. >> Hey, thanks for the talk. Um I was wondering if you could just talk about I mean if the way this system works is by taking screenshots, how much data do you produce? And what about sensible a data? How do you make sure that they I don't know don't get into whatever model you're using? >> Uh so you mean sensitive data that's sent via screenshots to the AI providers? >> Yeah, and how much storage do you actually need to store? Because you said, okay, we can actually verify what

**[28:03](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1683s)** an agent did, but only if you keep the image, so >> Yeah, so I understand what you're saying. It feels very inefficient to keep all of these recordings and we but we do. It's with a timestamp. I think it's just with 1 Hz, so one image per second, which means that the recordings are relatively small compared to a normal video. But yeah, for enterprises, it is not that weird to store terabytes and terabytes of data only for auditability So in this case we are indeed storing that. If you look at the privacy concerns, this stuff runs on Azure AI Foundry, meaning that we use OpenAI models in this bound, but the ones that run inside of

**[28:51](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1731s)** their Azure environment in European data centers. I know Cloud Act etc. We also have open source models. We offered that to them. They wanted to use Azure in that case. We can't do much else about that. We do have data non-retention with all of these providers. So all the data that we sent off to OpenAI and Tropic whatever, they do not save any of that data and that holds for all these processors that we have at Wonderful. >> Thank you. So I'm curious about some sharing information between customers with respect to these scripts, right? So you learn tasks like Siebel for example. I assume that sort of theoretically a finite amount of things you can do in that program, right? So ish yeah.

**[29:40](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1780s)** Okay. And so once you've learned that for one customer, do you then bake in the scripts into your program and pass them on to others so they can benefit or >> Yes and no. So it's sadly a bit of a utopian view of the world that you can reuse this type of work in between enterprises. Would of course be great if you can, but in most cases it's like a SAP or Salesforce instance, right? People customize that all throughout. They customize the UIs, they customize the data models. Figuring out what the differences are and changing your original to the new one is more work than just rebuilding it from scratch in this gigantic era, right, that we're living in. So in most cases obviously we use learnings, right?

**[30:27](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1827s)** We share the learnings amongst the teams and we share our mistakes that we've made. But often it makes more sense to automate these processes from the start. Again, we did obviously build script for example for specific UI interactions inside of Sybil. For if we would do a next Sybil system, then we have various functions available to the AI and which it can do very basic interactions that are specific for the Sybil system. >> Thanks. >> Edward Wells. >> Sorry, I just thought about something else. So of course Sybil is the problem, right? >> It is, yeah. >> And your company is a patch to that problem.

**[31:14](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1874s)** So now me, I have a contract with Sybil and a contract with you. What's next? When do I stop making a contract with company that are just patching the next problem? >> Yeah, so the reason that we do automatons like this cuz that's also what what in one of my first slides, this is really only for those systems that are part of the last mile delivery and only those that don't have an API. Why do we still do it then? Cuz wouldn't it be more efficient to replace Sybil? Yes. And also can we do it? Yes, we also have the tools to do so. Um our main goal always with a company is to get to production as fast as possible. So we figure out the shortest path to get in production with safety and trust. In this case, this whole computer use or deal was that path to production. That

**[32:03](https://www.youtube.com/watch?v=C7HQkQ1dt_E&t=1923s)** does not mean that we are not on talks with this same telco to completely replace our entire Sybil system. I hope in half a year all those 60 VMs that I just talked about they're all down and they're never used again. Um but in this case time to production is our primary KPI. >> Thank you. Any more questions? Then please one more round of applause for our speaker. Thank you very much. >> [applause] >> Next question.
