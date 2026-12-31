---
id: bVEJC5ltk30
title: "Shayaun Nejad - Lie-Detector for AI-Found Memory Bugs | [un]prompted 2, 2026"
slug: shayaun-nejad-lie-detector-for-ai-found-memory-bugs-un
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Shayaun Nejad"]
channel: "unprompted"
duration_min: 11
published_at: 2026-11-25T09:46:55Z
video_id: bVEJC5ltk30
url: https://www.youtube.com/watch?v=bVEJC5ltk30
youtube_url: https://www.youtube.com/watch?v=bVEJC5ltk30
tags: []
topics: []
transcript: true
---

# Shayaun Nejad - Lie-Detector for AI-Found Memory Bugs | [un]prompted 2, 2026

**Shayaun Nejad**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=bVEJC5ltk30) · [Conference site](https://unpromptedcon.org/)

## Description

Shayaun Nejad, Lead Product Security Engineer, Rubrik, [un]prompted 2, 2026 on: Lie-Detector for AI-Found Memory Bugs.

## Transcript

*1,580 words · source: yt (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=bVEJC5ltk30&t=7s)** This is a project that I did outside of of work, but it came as a result of some of the experiences I was having using AI in order to scan for vulnerabilities at our workplace. If you go through the open sourced Anthropic defense harness, which is very popular, you'll see that they break it down into some distinct phases. They have the threat modeling phase, the scanning phase, the triaging phase. Obviously, this isn't comprehensive of the entire pipeline, but it provided it provides a good heuristic for how to break down the process and to think about it. So when it come came to building my own harness, I was kind of envisioning

**[0:54](https://www.youtube.com/watch?v=bVEJC5ltk30&t=54s)** something like MSF console with AI because AI strategy is changing. Sometimes you want to do taint analysis. Now formal verification is becoming very popular. So my idea was to like create a system where you can modularize this. Different code bases are going to need different strategies as well. So this harness is meant for co-piloting rather than anything autonomous. So I built it in Rust. It was a it's a TUI. Runs on the terminal and these are the four steps that I mentioned earlier. And I wanted a way to visualize this. So I'll show you the the actual CLI

**[1:44](https://www.youtube.com/watch?v=bVEJC5ltk30&t=104s)** after I get through these slides, but essentially in vulnerable vulnerability hunting, what came up as a reoccurring problem in our process was the context that we were providing to the agentic systems. So whenever our context was off, the prioritization would be off as well. It would miss things, it would surface things that were actually designed design problems or design accepted risks that we took. It just didn't have all the context it needed to properly prioritize and give us a view. So, when it comes to looking at a system, when you have a good idea of, it all starts with a data flow diagram just like. Just like in threat modeling, it can give the analyst a very

**[2:34](https://www.youtube.com/watch?v=bVEJC5ltk30&t=154s)** high-level view of what's happening, what are the different flows, what are the different entry points, so that they can then approve then approve the right strategy afterwards. So, in the scanning phase two, because I modularized it, you can essentially run different strategies at the same time. You could run an a very basic AI agentic SaaS scan that's, you know, replicating what at last unprompted the Kialo Dini talk where he points Claude at a a code base and then tells it to go find a vulnerability. And then you can also run deterministic scans. So, you like you can modularize you know, Semgrep or you can modularize CodeQL so that you can combine these strategies. And there's

**[3:22](https://www.youtube.com/watch?v=bVEJC5ltk30&t=202s)** strategies coming out in in academia all the time. I gave a talk yesterday about variant analysis. Variant analysis actually drove a large part of that PHP vulnerability that was found a few weeks ago. And so, when these new strategies come out, I don't want to overhaul this the the harness. Rather, I'd rather have it like MSF console be its own its own modular component. And I'd also wanted to watch the agent work as it was happening. So, I liked the way that Claude code was built. I liked the way that Codex was built. And I just wanted a more like cyber security use case. I wanted a way to essentially go through the different findings, triage them, have AI triage them, decide them. If you go through the

**[4:10](https://www.youtube.com/watch?v=bVEJC5ltk30&t=250s)** defensive harness, the Anthropic's defense harness, you'll see and I borrowed a lot of the methodology from the open source version for the triaging phase which is essentially they just run three adversarial reviewers on the on your findings and see whether or not it they agree on the findings. And then I also wanted a way to export the findings and this kind of it serves as a unified vulnerability database in a sense too. So this is a live view. And this is from a codebase I've already scanned. You could see I'm so I I typed in

**[4:56](https://www.youtube.com/watch?v=bVEJC5ltk30&t=296s)** dash map to kind of take me to the map phase. I could take a look as an analyst what components there are to get a better sense of the system. I can change to system summary. I could take a look at the overall data flows in this code. I could see that there's a flow from the internet to the app server component to the app server to the host file system component. I can scroll down to see the component tree and different executive summaries of the the [clears throat] the directory tree that I'm running this in and and an overall executive summary of what this codebase is to begin with. So this gives me a good idea, okay, this is a node app. Maybe I want to run a JavaScript specific search.

**[5:46](https://www.youtube.com/watch?v=bVEJC5ltk30&t=346s)** Maybe I want to edit the context in my agent to to focus on specific vulnerability like a CVE that we that was released last week as well that was specific to that. So I could take a look at the DFD uh, which give me a really good view of um, what's going on in this system, uh, and uh, let's go back to map. And then the entry points as well. So as a security analysts, uh, entry points are really important. So this will give me more information on that. It'll give my agent more information on that. So it hands this off in the next phase, which would be the dash scan phase.

**[6:35](https://www.youtube.com/watch?v=bVEJC5ltk30&t=395s)** Um, and then the dash scan phase here, because I already ran it, you could re re-run it, but because I already ran it, uh, it it basically shows me what scans I ran on this code base. Um, I ran an agentic scan, I ran a IAC scan, a secret scan, a dependency scan. And the idea is that this harness wouldn't build these. The idea is that the harness would just orchestrate these, uh, and these would show up as modules that would, you know, either the open source community would contribute or, uh, you can build a custom one yourself. Um, and then these this is a a findings view where I can take a look at what is found, how it's prioritized it, all in one place. So I can go in, uh, and see

**[7:24](https://www.youtube.com/watch?v=bVEJC5ltk30&t=444s)** and, uh, determine and quickly determine whether or not this is a false positive or whether this is something that I need to, uh, uh, feed as a variant for a future hunt. Um, and it's it's more so to to work in tandem with yourself. Uh, and then if I go to the video really quick, I'll show the scanning phase. Uh, and it works it's built on LangGraph. So, uh, you can basically configure, uh, any any model with it with an OAuth token. So I'm not going to run the full video cuz it's pretty long, but I'll show you really quickly that yeah, when the mapping phase you can choose what you want to do. You can you reuse repo context, you can rebuild your threat model

**[8:11](https://www.youtube.com/watch?v=bVEJC5ltk30&t=491s)** and it creates a more persistent cuz when you use these harnesses that the frontier companies put out, they're all dealing with MD files, markdown files, and it gets very very very difficult to manage over time. And uh this creates a more persistent uh database that you can store all these in. Um this is basically going through the process of uh of uh creating the map and then from there that gets fed into the next stage after you review your data flow diagrams. If it doesn't look good, uh this is something that we ran into while doing things. Uh if if you don't like the way it looks, you could just regenerate it. You can provide additional context, you can ask the AI question directly so you can escape out into the CLI again

**[9:00](https://www.youtube.com/watch?v=bVEJC5ltk30&t=540s)** and uh basically type in a command like ask and ask it a question about your uh the threat models that it it generated directly. Um and then you can basically pass those into the next stage which is scanning. And uh in scanning you can basically choose your different uh strategies and you can choose how many workers are associated to this so you can have concurrent scans because scans are non-deterministic, you want permutations of your threat models, you want uh you want to run a multiple sweeps. So these are all configurable options so that it'll launch it. Uh you can edit the prompt that it generates. Um so these are all very useful features that

**[9:48](https://www.youtube.com/watch?v=bVEJC5ltk30&t=588s)** I needed to uh to be able to properly uh run the scans that I needed to run outside of work. So um this basically the the platform as a whole it's open sourced. I am looking for contributors, so if anyone's interested, please uh definitely reach out after this and uh we can find a way to connect cuz it's it is a massive undertaking that has a lot of different moving parts. And the human computer interaction component of it is very important and that's why I've been trying to root it in how MSF console works. Yeah, yeah, but yeah, thank you.
