---
id: O67zF2RvSPA
title: "Philip Garabandic - 100+ Open-Source Zero-Days Found With AI Agents | [un]prompted 2, 2026"
slug: philip-garabandic-100-open-source-zero-days-found-with-ai
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Philip Garabandic"]
channel: "unprompted"
duration_min: 12
published_at: 2026-12-17T07:43:03Z
video_id: O67zF2RvSPA
url: https://www.youtube.com/watch?v=O67zF2RvSPA
youtube_url: https://www.youtube.com/watch?v=O67zF2RvSPA
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# Philip Garabandic - 100+ Open-Source Zero-Days Found With AI Agents | [un]prompted 2, 2026

**Philip Garabandic**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `12 min`

[Watch the recording](https://www.youtube.com/watch?v=O67zF2RvSPA) · [Conference site](https://unpromptedcon.org/)

## Description

Philip Garabandic, Security Engineer, TikTok & Gracia Gu, Software Engineer, speak at [un]prompted 2, 2026 on: Finding 100+ Zero-Days in Open Source With AI Agents.

## Transcript

*2,022 words · source: yt (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=O67zF2RvSPA&t=7s)** So, um today I'm going to talk to you about how me and my uh partner found over uh 100 zero days in open source. Um actually more now. We stopped counting at about 100 with our harness uh agent GG. Um I'll talk to you about why we built it, um a little bit about the harness, uh how to create agents in it, scan quality, and uh the results from uh our work. Um okay, so why we built it? Uh we needed a way to scan for like repeatable and explicit bugs with CI integration. When you just run an agent and tell it to audit every endpoint or check for every XSS sink, you you don't have a guarantee that every single instance that you want looked at was actually

**[0:54](https://www.youtube.com/watch?v=O67zF2RvSPA&t=54s)** looked at. You're trusting that the agent did a best effort on analyzing everything, but there's no guarantee. So we needed a way to put that in. Um we also needed a way to pass in our custom business context for our own internal security tools for the things that we were building. Um and lastly, we needed a way for every finding to get validated in the app dynamically and statically. So we're not just getting a report, we know it's actually a true issue. Um so what we built, uh so there's multiple steps to the pipeline uh as we do uh a scan. Uh so first we'll go through a preamble step which will set up the initial configurations for the scan. It'll also remove certain file directories that'll just produce noise. So test files, static translation files, things like that. Um then we will go

**[1:43](https://www.youtube.com/watch?v=O67zF2RvSPA&t=103s)** through a reconnaissance step which will extract key information about the project product, uh map out trust boundaries. Um then um this is when we start queuing our agents. Um we each agent has a precondition which will queue it or not, like turn it on off. I'll go into more about that in detail. Then the agents that are queued are then uh executed with their seeds. After all the findings are found, we will deduplicate the ones with the same uh root causes. We will validate the findings both statically and dynamically. We will score them and then we will create a suggested fix. So, running a scan is really basic. You uh it's an NPM package. It's open source. You run NPMG install. Uh you do agent GG knit to uh to initiate the setup wizard. Here you can configure

**[2:31](https://www.youtube.com/watch?v=O67zF2RvSPA&t=151s)** which uh model provider you want to use, whether it be AWS, GCP, uh open router, Anthropic, GPT. There's a bunch of them we have supported and you can configure which uh LLM you want to use. To run a scan, it's just uh one command, um agent GG scan, and you can pass in a diff flag to scan specific commit messages, which is needed for uh CI and GitHub action integration. Um when a scan is done, you can view the output uh locally through a web UI. It looks like this with agent GG view. Um so how we configure our like agentic SAS rules? Um there's a lot of things you can configure in here, but the three most important ones are the precondition, the where condition, which is the seed, and then the prompt itself.

**[3:18](https://www.youtube.com/watch?v=O67zF2RvSPA&t=198s)** So the precondition, um in this case, it's uh in this example, it's just a regex condition. So if that regex condition is true at any point, the agent will get queued in the agent pool. Uh it doesn't have to be a regex expression, it can also be a prompt. It could uh so you can scan for version sets here or uh specific areas of interest that turn the agent on. Then we have our where conditions. Uh these again, they can be SAS rules, they can be regex expressions, they can also be self-seeded with prompts themselves. And these are just starting points where we have the AI analyze and uh try to find exploit. Under that, you have the prompt itself, which explains what you want the LLM look for and what would constitute a valid security bug.

**[4:07](https://www.youtube.com/watch?v=O67zF2RvSPA&t=247s)** So, um I already talked about it here. You can see you can see the LLM with SAS rules, uh grep expressions, or self-seed it with uh prompts itself. Um so validation, we were doing validation both uh statically and dynamically. Um so static, you would uh validate for scope. Was it actually a valid security finding? Is it a an XSS that an admin user can execute who can already modify the page? Maybe it's a valid finding, but it's not a valid security issue. And then we would also run in the app to test the proof of concepts that were generated. Um so this is a video. I can't actually run it because I'm in PDF format, but here actually the agent will open up a headless browser. It'll fuzz with different payloads until it actually got

**[4:55](https://www.youtube.com/watch?v=O67zF2RvSPA&t=295s)** an XSS defier. Oftentimes the first payload written isn't right. It has to re-reference the code and actually get something working. Um and this was a real uh finding that we had that has now been fixed. So uh when the payload was found, uh you can see here in the little red line at the at the top, um an alert was uh fired. Um oh yeah, so then uh some learnings that we had building this on reducing false positives. Uh the recon is really important. Uh you want to provide the correct trust boundaries and security context for uh the agent when it's validating issues. Uh validation itself, and then uh also effective seeding and uh uh prompting. Um okay. So yeah, a couple more

**[5:44](https://www.youtube.com/watch?v=O67zF2RvSPA&t=344s)** learnings here. So uh when doing these type of scans and reducing costs, uh four things that you should keep in mind. One is always have limits. Um a lot of the agents that we created, we they were actually self-generated. And it's very easy to misconfigure some seed and next thing you know, you're evaluating way too many files and you've just spent a lot of money on tokens now for something that maybe isn't that uh impactful. So always have a limit to how many uh seeds are reviewed. Um another one is prompt caching. Um I don't see this being talked about that much, but this actually gave us like an 80% cost reduction and you can turn it on with just a toggle on most model providers. Basically, if you think of it as you have a really long legal document, that'll get cached and then only the questions about the legal document is what will get recomputed uh

**[6:32](https://www.youtube.com/watch?v=O67zF2RvSPA&t=392s)** when a new prompt is given. So you can structure your prompts in a way that uh what's being reused the most comes first uh and then enable that. Um also agent selection, when we're running hundreds of different cases, we want to have a way to turn them on and off that's really quick and cheap and not have the agent itself decide if it's relevant or not. Um and then of course, uh there's batching. Um in those um agent configurations, you can actually batch how many seeds are looked at at the same time. Uh if you have bugs that require you to go really deep down a call chain, like an iDoor uh or something like that, you want to have really small batches uh reviewing each endpoint. But if you have something like sensitive data logging or seek plaintext secrets, you can batch far more seeds into one uh scan.

**[7:23](https://www.youtube.com/watch?v=O67zF2RvSPA&t=443s)** Um so the output uh of what we were doing. Um we have over like 100 public agents that were built for common found uh security vulnerabilities. We've already had over like 100 zero days accepted on like a lot of different uh open source projects. Uh we we stopped counting after 100. It was just too many. So far 20 have been over 20 have been publicly disclosed. And yesterday we did a workshop and every single student in the workshop using this tool found at least one zero day in their like open source project of choice. Um Yeah, so like uh some examples of why this is important, why we need uh a tool running at CI before every commit is pushed to prod evaluated agents. Um this is an example of one of

**[8:11](https://www.youtube.com/watch?v=O67zF2RvSPA&t=491s)** the uh CVEs that we got. Uh it's in a project called GeoServer. For those of you who are not familiar, GeoServer is like an open source Google Maps. It's used by a lot of various different government agencies and NGOs. Um here's some that I was able to find uh that have publicly disclosed using it. USGS, NASA, um Hurricane Prevention Program, FEMA, the US Army Corps of Engineers, and some others. Um on on July 3rd, we found a SQL injection RCE uh in their project and we reported it. Um and they accepted the advisory. But unfortunately, on August 12th, another security researcher also found this and decided to disclose it on X. Um and uh the Hacker News reported that

**[9:00](https://www.youtube.com/watch?v=O67zF2RvSPA&t=540s)** within hours of the public disclosure, which ended up getting uh hundreds of thousands of reshares, uh within hours of disclosure, there were already like exploit attempts. Uh and on August 12th, they pushed an emergency fix. But unfortunately, by then, the damage was already done. And this is like an example of something that can be very easily avoided with uh CI testing. Um here's another example of where uh our tool uh was useful um because not only do we have our public agents, it allows you to build out your own um and test for your own uh custom security controls. Um so we found some we have CVEs accepted with an open claw as well. Um Again, if you don't know what OpenClaw

**[9:47](https://www.youtube.com/watch?v=O67zF2RvSPA&t=587s)** is, it's like a chatbot that you can run on your machine. Um and then uh you can communicate it with other communication channels like Slack, WhatsApp, and you can give it access to various different things on your machine, files. [snorts] Um when using uh so within that system, you can also set controls like who can actually communicate with that OpenClaw instance through Slack or something like that. And one of the ways you can specify who communicates it is with the username on those platforms. Uh but the problem there is the usernames are mutable and they're actually attacker controlled. So if I specify Bob can talk to the OpenClaw machine through Slack and the attacker changes his name to Bob, he can then

**[10:34](https://www.youtube.com/watch?v=O67zF2RvSPA&t=634s)** communicate with this. So OpenClaw has a custom security control for that. It's a flag which you set when you enable that control. Uh is dangerously name matching enabled. So at least if you're using that control, you're aware that you're opting into something dangerous. Um now the problem with this type of an implementation is the developer always needs to have the correct if statement in the right spot. And this is even or an agent or developer, whoever's writing this code, they're always going to miss this at some point. You have to be right every single time. So we were actually not the first people to find this type of a bug type. It was reported in a Telegram app. Um but what we did is we created custom agents from the past findings. And one of those agents we created was to look for this coding anti-pattern.

**[11:23](https://www.youtube.com/watch?v=O67zF2RvSPA&t=683s)** And from that, we actually ended up finding five other ways where this can be bypassed similarly due to this flag being incorrectly implemented. Um so yeah. And uh that's pretty much it. So if you're interested in trying the open source tool, please give us a GitHub star and a like. You can scan here. Um and yeah, that's it. [applause]
