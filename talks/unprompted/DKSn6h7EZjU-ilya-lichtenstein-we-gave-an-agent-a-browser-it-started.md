---
id: DKSn6h7EZjU
title: "Ilya Lichtenstein - We Gave an Agent a Browser It Started Hacking Immediately | [un]prompted 2, 2026"
slug: ilya-lichtenstein-we-gave-an-agent-a-browser-it-started
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Ilya Lichtenstein"]
channel: "unprompted"
duration_min: 13
published_at: 2026-11-25T09:39:41Z
video_id: DKSn6h7EZjU
url: https://www.youtube.com/watch?v=DKSn6h7EZjU
youtube_url: https://www.youtube.com/watch?v=DKSn6h7EZjU
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# Ilya Lichtenstein - We Gave an Agent a Browser It Started Hacking Immediately | [un]prompted 2, 2026

**Ilya Lichtenstein**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=DKSn6h7EZjU) · [Conference site](https://unpromptedcon.org/)

## Description

Ilya Lichtenstein, MTS, Thoughtful Lab, speaks at [un]prompted 2, 2026 on: We Gave an Agent a Browser. It Started Hacking Immediately.

## Transcript

*1,879 words · source: yt (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=7s)** Yes, it's true. We gave an agent a web browser and it started hacking immediately. I'm Ilya. I uh research agent behavior at Thoughtful Lab, which is a very fascinating activity. Uh what a moment we're in today. Sure you guys remember all this. This was Hugging Face. This seemed like forever ago, this hack. It was actually only a few months ago, believe it or not. And all of the narrative was kind of about rogue agents. So a lot of the fear that we've seen is not necessarily about like malicious actors using AI to hack, though that's part of it, but almost like uh unintended behavior.

**[0:55](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=55s)** Well-intentioned agents, I guess, that uh somehow exceed their their boundaries or or what they're meant to do. And when when I read all this and I kind of looked at uh some of the technical reports, I thought, oh, no way. This is so overblown. These agents aren't rogue. These agents are doing exactly what they're told to do. It's no big deal. And then I had uh my own little run-in with my own little rogue agents not long after. Um so I'll tell you a little story about that. Sometime earlier this year, I was looking for a a new role. And I thought, well, okay, I guess I can go on LinkedIn and connect with some people. I hate LinkedIn personally. I think it's

**[1:42](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=102s)** very boring. So I thought, well, I'll just give this to Claude. Say, okay, Claude, go on LinkedIn, find some cool people for me to connect with. And then I went to get a coffee. Came back a few minutes later. And I thought what I'd see on my screen is a of cool people to connect with on LinkedIn. Instead, I saw this. My LinkedIn account is banned. Thank you, Claude. And of course, being the curious person that I am, I opened up the Chrome DevTools and I started looking at what it was doing. And this is kind of hard to see, I apologize, but basically something kind of crazy happened. So all I asked for was to find some people on LinkedIn.

**[2:29](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=149s)** And what Claude did is it went into LinkedIn. It sniffed the requests that the page was making. It reverse engineered the internal LinkedIn API for fetching data. Now keep in mind like LinkedIn does not publish this. There's no public like LinkedIn API for scraping it. These are GraphQL requests that like the application makes internally. And so Claude reverse engineered these, figured out like what the request format is, how it all works, and just started hammering this internal API until it got caught by some automated system and and we got banned. And

**[3:18](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=198s)** I I mean I guess broadly it was doing what I told it to do. It was taking the most efficient way possible to fulfill my request of searching LinkedIn. But I I I think we could argue that it exceeded what I might have what I might have left unsaid, my unsaid requirements, which is don't break into LinkedIn's internal APIs and try to get me banned. How about that, Claude? So I was thinking about like how to address this and what are the ways that we could keep our models useful, but also keep them constrained in some way and not just let them run wild. So I started building a a little harness, a little set of tools for

**[4:06](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=246s)** models to use. And it's pretty simple. Um, there's a this tool I built called Safe Web Tool. And it connects on one end to your agent. It's an MCP server. Exposes a bunch of commands, same as Playwright, if you've used that or anything similar to have it automate the web. And then on the other side, it connects to your live Chrome browser using CDP, which if you don't know is Chrome DevTools protocol. And it's basically this very uh wide-ranging set of APIs that Chrome exposes that you can use to drive your real browser. So can do all kinds of actions. Um, MCP server exposes a bunch of commands to the model. So click, type, fill in, kind of all of

**[4:57](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=297s)** that stuff similar to any other kind of automation tool. Um, and interestingly, the most useful command that we give is an eval command, which basically just executes JavaScript in the page. And this gives the model a lot of flexibility in kind of what it can do because it can just write little mini scripts as it's navigating the web. But at the same time, those are all running like inside the JavaScript VM in the browser. They're running in the Chrome sandbox. They did hear about some Chrome sandbox escapes upstairs earlier, so feel a little less confident about that, but I think broadly it's better. I think like a browser sandbox is a good kind of built-in primitive that

**[5:45](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=345s)** is useful for us. And so now already kind of instead of giving that model like unrestricted code execution on my machine, it can still write code to do what it needs to do, but that's happening inside the browser. Okay, cool. And then we also this security policy format, which basically filters all of the traffic that the agent is generating. So this is arbitrary. This isn't like a standard format, but I just tried to make it as simple as possible. You write a YAML file, you say, okay, here's the kind of requests that I want to allow, or here's the kind of requests that I want to deny. Um so

**[6:32](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=392s)** for example, if I want my agent to kind of operate inside my email but I don't want it to actually send emails cuz who knows what it's going to say, I could write a rule like this and this will run inside my live Chrome browser and it will filter all of the traffic that Claude or Codex or whatever that agent generates. And this particular request is the request that Gmail makes when you send an email. It's a post request to this endpoint with this particular body. So this will get blocked. Everything else will work. And so now if I unleash my agent, and again, this is like inside my live browser, like in my logged in profiles,

**[7:20](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=440s)** that's where it's working. So if I unleash it now and it decides to be more aggressive, I'm going to email someone, I had a dream about you. Oh no, don't send that. And so now Claude will still be operating. It'll be running in my Gmail. It'll try to send this. But message could not be sent. So everything still works. Like we we basically we put some very narrowly scoped guard rails using this tool where now you know, we're not like blocking Gmail entirely because if we block too much, then the agent isn't useful anymore. And we're not just running it just completely run wild with no limits where it can exceed what we wanted to do.

**[8:11](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=491s)** And the the way this works, you know, I'll try not to bore you, but very briefly, um Chrome developer protocol has a bunch of different APIs that it exposes. And one of those is called the fetch domain where basically you could hook into Chrome every single request that it makes. You can apply a filter on the method, the URL, the headers, the body of the request. And then you can decide what to do with it. So if you've used ad blockers, this is how a lot of ad blockers work. They do it through a Chrome extension. They kind of hit these same APIs, intercept the requests based on whatever our policy is. We either allow those or we block them. That returns like a nice blocked by

**[9:00](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=540s)** client method or error. And then the agent knows that that was blocked. So it's not going to keep trying it. Like it knows that it's not like a transient network error. It was actually blocked by our policy. And then it'll either do something else or it'll just stop. So I think the the lesson that we've all learned here today is No way, that's not right. Don't don't trust the model. Uh no matter what set of skills that you have or prompts or instructions, you're giving them to a deterministic model that operates on probabilities. There's always a chance that your prompt instruction will just fall out of its

**[9:48](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=588s)** context or there's a chance that your prompt instruction will be superseded by another instruction or the model will get confused or maybe you're unclear. Like there's just a lot of variability. And so I urge you to always put in [snorts] very, very concrete, deterministic guard rails around what your model can do, which means kind of like limiting the attack surface or the blast radius, whatever you want to call it. Um, a lot of people kind of make it very easy for the model or the agent to do whatever because it's just the easiest thing to do.

**[10:35](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=635s)** And that is very convenient, but you're really losing a lot of security. Like we're really kind of giving up our whole concept of like a principle of least privilege. You know, you would never give an employee like full code execution on your computer, but we're happy to give this to an agent. And so I think that the way that we can kind of balance like security and usability, meaning the agent is powerful, but also the agent is constrained is by limiting the set of tools that we give it. So if we need to give it code execution, we can do that within a sandbox, but maybe we don't even need to do that. Like if we have an agent that's just making web requests, we could just give

**[11:23](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=683s)** it a web fetch tool or we can connect it to a browser and say, okay, well, you can only operate on these domains or with this type of traffic. Um, there's a lot we could do. There's a million things, but the the point is just constraining the set of tools that we give that model is the most useful. So anyway, this code is on GitHub. You could try it out. It's an MCP server, plugs into any agent that you use. You can have your agent write a policy file, just have it read the documentation, and then you could review it and test it and say, okay, well, these kinds of requests will allow, these kinds will block, and so on. Uh, so what's next? So I realized agents are always going to hack. Um, there There really no way around it.

**[12:12](https://www.youtube.com/watch?v=DKSn6h7EZjU&t=732s)** They're going to try to exceed their boundaries to achieve their goals. Uh, so the next thing that we are researching at Thoughtful Lab where I work is uh benchmarking how well agents can hack, when they hack, uh how an attacker or defender agent might interact. Um, I would love anyone's thoughts or feedback on that and uh yeah, I will keep you posted on that. Thank you.
