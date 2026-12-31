---
id: M_tzUBAfRP0
title: "Building domain-specific AI agents for hardware reliability at NVIDIA"
slug: building-domain-specific-ai-agents-for-hardware-reliability
conference: github-universe
conference_name: "GitHub Universe"
category: "General software conferences"
edition: "Universe 2026"
year: 2026
speakers: ["Maria Victoria Gromysch"]
channel: "GitHub"
duration_min: 15
published_at: 2026-11-20T15:00:01Z
video_id: M_tzUBAfRP0
url: https://www.youtube.com/watch?v=M_tzUBAfRP0
youtube_url: https://www.youtube.com/watch?v=M_tzUBAfRP0
tags: ["github", "git", "git and github", "github tutorial", "how to use github", "github for beginners", "code", "coding", "programming", "developer", "software", "software development", "GitHub Universe", "GitHub Universe 2026", "GitHub Copilot", "Nvidia", "AI", "AI agents", "AI for hardware", "Maria Victoria Gromysch", "domain specific AI agents", "hardware reliability", "AI testing", "GitHub actions", "hardware testing", "firmware testing", "automated system validation", "AI agents in CI CD", "hardware system", "software system"]
topics: ["AI in the SDLC & engineering orgs", "Agents & orchestration", "Evals, observability & reliability", "Inference, serving & GPU infra"]
transcript: true
---

# Building domain-specific AI agents for hardware reliability at NVIDIA

**Maria Victoria Gromysch**

`GitHub Universe` · `Universe 2026` · `2026` · `15 min`

`#github` `#git` `#git and github` `#github tutorial` `#how to use github` `#github for beginners` `#code` `#coding` `#programming` `#developer` `#software` `#software development` `#GitHub Universe` `#GitHub Universe 2026` `#GitHub Copilot` `#Nvidia` `#AI` `#AI agents` `#AI for hardware` `#Maria Victoria Gromysch` `#domain specific AI agents` `#hardware reliability` `#AI testing` `#GitHub actions` `#hardware testing` `#firmware testing` `#automated system validation` `#AI agents in CI CD` `#hardware system` `#software system`

[Watch the recording](https://www.youtube.com/watch?v=M_tzUBAfRP0) · [Conference site](https://githubuniverse.com/)

## Description

GitHub Copilot catches surface-level issues, but what about hardware-specific constraints, firmware interactions, and system-level failures? In this GitHub Universe 2026 session, Maria Victoria Gromysch, Test Engineer at NVIDIA, shares a practical framework for integrating AI across the full engineering lifecycle. Discover how NVIDIA uses GitHub Copilot, GitHub Actions, and custom AI agents for test generation at pre-commit, code reviews at commit, and automated validation in CI/CD. Learn how to train domain-specific agents on internal diagnostics, overcome the limits of general-purpose models, and improve hardware reliability.

Speakers:
Maria Victoria Gromysch, Test Engineer, NVIDIA

Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU

— CHAPTERS —

00:00 Introduction to NVIDIA's AI agent
00:18 Understanding hardware yield & motivation
01:13 Agent design: candidate selection & operations
02:34 How the NVIDIA AI agent works
04:41 Impact & benefits of the AI agent
06:26 Q&A: data ingestion & processing
08:32 Q&A: project challenges & RL systems
11:46 Q&A: uniqueness & domain knowledge
13:28 Q&A: ML approaches & data storage

Stay up-to-date on all things GitHub by connecting with us:

YouTube: https://gh.io/subgithub
Blog: https://github.blog
X: https://twitter.com/github
Insider newsletter: https://resources.github.com/newsletter/

About GitHub
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

*2,278 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=0s)** Hi guys. My name is Maria and I currently work at Nvidia on hardware products on all our GPU lines. Today I'm going to be presenting a hardware AI agent. So it's a very domain specific agent that we used where we trained it with our hardware information, and we used it to specifically evaluate the yield and improve yield for better performance. So you guys may ask what is yield? Yield is the percentage of devices that pass manufacturing validation tests that are ready to ship to the customer. What motivated us to create this agent? So initially, whenever we had a low yield, we would have to review lots of different data set files. So we would have CSV files, a factory test data that could have thousands of different entries from all the different product portfolios, including the Vera Rubin,

**[0:51](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=51s)** the Grace Hopper, Blackwell, even our new line of language processing units. So we would manually check this. And this is very error prone and we have to go through multiple data sets. So there's a lot of data. It's really difficult. And we needed a more efficient, faster way that's accurate to know like what could be causing the root cause of the issue of low yield. So when we first design this, we're going to go through two different phases. One is candidate selection. So first we're going to see which data sets are we going to even incorporate. Because as I mentioned previously there's a lot of different data sets. So first we need to comb through also previous customer issues that could be affecting this hardware yield.

**[1:41](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=101s)** Looking at vendor observations, previous discussions, any bugs that we would have caught as well as our CSV file. So the factory release data is released twice a day. So we have to also comb through this and see what could be causing. This second phase would be the downstream operations of what the outputs are going to look like. So for this team to respond to, we need a list of action items that the agent would output of how to correct this low yield, as well as what the issue is and who's the responsible team member. So we're going to have to use owner validation, give specific evidence and also rank which issues are more critical that would cause also this low yield. So first let's go over like the diagram to understand how this agent is working.

**[2:40](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=160s)** So this agent is invoked twice a day as a temporal workflow to evaluate the inputs essentially the assets that we're feeding into it. So we're feeding it data from, you know, Splunk that we get. We also have diagnostic release like Diags that we're going to have. It's also going to go through previous communication channels to see. Is there any correlation between the low yields from like any like bugs like file from the customers, from the vendor. So it will pull those bugs that have been filed. It's going to pull issues from common database, and then it's going to also pull the manufacturing data from Splunk. So all of this data has to first then go through pre-processing. Because of the large data volume.

**[3:30](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=210s)** We also need to filter out any outliers and generate summarizations of all of these different data sets. So the LLM will process this and generate a report within this data. There's a lot of variance. So we need to target any filtration. And so essentially the LLM that we use from will write a script that is going to summarize all of this data and evaluate it and then feed it into this agent. This handover agent, it's going to be triggered twice a day in the morning at 9 a.m. and at 5 p.m. that way, the manufacturing test engineers can review this, and issues are going to be automatically filed for any,

**[4:21](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=261s)** any bugs that we're going to find in the system, the correct engineer that's corresponding to this issue, whether this is going to be a former issue could be a thermal issue. They would be listed and the correct action will be taken. So what is the impact of this. The first impact that it's very practical. So we will reduce review time by 60%. So we automate this data gathering through the initial analysis. So before as I mentioned, we would spend like hours of time having to manually review all of these different data sets, but now it's automatically giving us a summary and an output. So we have faster resolution with a clear ownership and supporting evidence of

**[5:12](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=312s)** which engineers need to be getting involved much faster to get through the investigation sooner. So we're able to catch any yield issues super fast and improve the yield over time. And this will get engineers more time to work on any corrective action and to get the corresponding party involved. So previously, like whenever we could go through, like, for example, if we have some I to see issue, if we have a PCI issue like a peripheral interconnect, it would take us weeks at a time, like several weeks up to like six weeks to figure out what could be the root cause. We have to work with the board design engineers. We would also have to work with the mechanical team. We would have to work with the board layout, which is a separate group.

**[6:03](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=363s)** So we have a bunch of groups. And with this handover AI agent, we're able to determine like what would be the root cause and who's most involved. Yeah. Yeah. Thank you. If anyone has any questions. Yes. So in the slide that showed like the ingestion of data. Yes. Yeah yeah yeah. Yeah. Product group chats. I'm just thinking like our group chats aren't necessarily always productive or accurate. How do you ensure that the data you're ingesting isn't like tainted by something silly? Yeah. So we also do a lot of different tests where we will like determine like, for example, we will use pedantic harness or pedantic eval when like we're changing the Prompts

**[6:53](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=413s)** to evaluate like how effective like these group chats are and to filter it out. So there's a lot of like testing that we used. Yeah. Can you describe the data goes through a different lens before. Yeah. Yeah. Could you describe that a little more? Was that just like a Copilot? So for that we use Claudius like ops 5.2 version where it's ingesting it and then reviewing all the different like data sets that are involved. Okay. How long did that take you to go through giving it the correct Prompts and filtering that? Correct. It was just a lot of trial and error. Yeah. It took several weeks of like having to refine like this AI agent and then feed it also existing like company domain knowledge as well. Thank you Maria.

**[7:46](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=466s)** Earlier in the talk, you mentioned that the agent would write a script to operate on the the data. And that made me think of this, this problem that we have, which is how do you how do you introspect that over across many runs and, you know, observe when things go wrong and course correct over time. Are you feeding the telemetry data out somewhere or. Yeah, yeah. So we are reviewing all of the telemetry data that we received and cross-referencing it. And like, so this, we are using a temporal workflow where it's evoked twice a day. And we're going to evaluate like all the outputs and compare it through like manual work. Like, what's the most difficult part in this?

**[8:35](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=515s)** I would say the most difficult part of this project is that we have like so much data. Like, I think like you guys mentioned, because we also review like group chats and team chats. And then also we get a lot of like different log files that are being generated because the factories essentially open 24 over seven. So we're getting like thousands of reports. And then we have like a large product portfolio, so you also have to correlate all the different data sets that could be going. And then there's like multiple test stations involved. Have you have you guys thought about segmenting kind of end to end a reward pipeline and doing any sort of like RL on this process end to end or like, how are you segmenting the final outputs of this

**[9:24](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=564s)** into something that could be classified as a positive reward, negative reward signal? Has that been. Yeah, I'm just looking at like generate report file Issues. I'm trying to in my head, I'm trying to spin through like, okay, like what's an example of a good output? Yeah, yeah, I was going to, yeah, I was going to attach an output, but due to company privacy, we cannot really show you the demo of exactly how the demo of how the output will look like, but how we segmented is per product line and per like issue. So specifically this report is going to show us like, for example, if we have BG GB 200 product, Just like the actual board itself. And then also on the chip level, because we sell rack solutions, we see tray solutions, we see chip solutions and like board solutions. So depending on that, we're going to generate a specific output from the factory.

**[10:17](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=617s)** And it's going to tell you the exact yield percentage as well as potential root causes of why the yield dropped and who would be the corresponding party to evaluate that. Okay. Yeah. Has there been any thought of like hooking this up to a kind of end to end RL improvement? That is something I think we're going to be working on this. So we just released this like one month ago, like two months ago. So it's the first stage of evaluation. Gotcha. Cool. Thank you. Yeah. Is there any step in the sort of preparation analysis stage where you're going through the that masses of data and generating some of the more traditional process control metrics as inputs to the LM.

**[11:07](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=667s)** Are you just turning the agents loose on the raw data? So we put in some guardrails. So as mentioned. So the LM is generating scripts to evaluate the data sets which provide the summaries. And what will happen is that we use statistical process control to evaluate the data that we get from the manufacturing lines. Yeah. Because otherwise it could just filter out all the outliers and we will have a perfect field. What is this agent. What makes this agent special selection at the beginning. So I guess the difference is this agent is the first time it's used

**[11:58](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=718s)** for like hardware applications, which Traditionally it is still like a lot of manual work. So the other thing is that, for example, we can connect it to our hardware tools. Like for example, we have oscilloscope that is connected that run the automatic test commands like any commands to generate the reports. So it will feed the test data directly into evaluate. So and it's also feeding in a lot of the design files that we have. So it's evaluating like board design. And if there's any correlation with there for the low yield. So we can make any like process improvements. So it's I think what really is so interesting about this AI agent is that we have a lot of domain knowledge that we fed in, like from the board design team as well.

**[12:52](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=772s)** Yeah. Are you going to be releasing this as a white paper on what you guys effectively did, or in the spark area or the spark space just to try to leave on our own. We may do that in the future. Right now we're just testing it more internally, and that's something the product applications team could release for any customer use. However, like all of our manufacturing is usually done like in-house, we will sell only the end product to the customer. So there'll be limited use case. Yeah. Did you consider traditional machine learning approaches with this, such as classification or anomaly detection, before you handed it off to an agent to generate reports? Oh we have. But we really need this AI agent to provide us the summaries and action items because we're just like overwhelmed with various issues.

**[13:47](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=827s)** So we have like a low bandwidth and limited team. And so that is what the AI agent is doing. So it's not just like classifying this issue, it's also finding like the root cause and generating summaries reports, emailing it twice a day to the correct Engineer. So basically that issue is looped in as fast as possible within a matter of minutes. So you said you're feeding in a lot of domain knowledge to this and stored in something like foundry IQ or, you know, vectorizing at first. Yes. So we do some vectorization and we have internal like data storage within the company to like store all this data that is being. Regarding the domain knowledge, is there a specific area you found it did really good or maybe struggled with? So for example, if there's any issues on signal integrity that is going

**[14:41](https://www.youtube.com/watch?v=M_tzUBAfRP0&t=881s)** to be difficult to really diagnose. What would be the root cause of that? Yeah. Well, thank you so much. And I hope you enjoyed the presentation and give a good review. Thank you.
