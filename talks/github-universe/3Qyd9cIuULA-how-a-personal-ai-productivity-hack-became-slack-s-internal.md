---
id: 3Qyd9cIuULA
title: "How a personal AI productivity hack became Slack's internal tool"
slug: how-a-personal-ai-productivity-hack-became-slack-s-internal
conference: github-universe
conference_name: "GitHub Universe"
category: "General software conferences"
edition: "Universe 2026"
year: 2026
speakers: ["Frances Coronel"]
channel: "GitHub"
duration_min: 20
published_at: 2026-11-13T18:00:13Z
video_id: 3Qyd9cIuULA
url: https://www.youtube.com/watch?v=3Qyd9cIuULA
youtube_url: https://www.youtube.com/watch?v=3Qyd9cIuULA
tags: ["github", "git", "git and github", "github tutorial", "how to use github", "github for beginners", "code", "coding", "programming", "developer", "software", "software development", "GitHub Universe", "GitHub Universe 2026", "GitHub Copilot", "Slack", "Slack internal AI platform", "internal AI tools", "Frances Coronel", "Internal AI tool catalog", "MCP", "model context protocol", "developer experience", "AI tooling", "AI adoption", "measure AI adoption", "GitHub Projects", "GitHub Issues", "MCP server", "GitHub Copilot custom skills"]
topics: ["Agents & orchestration", "Classic ML & data science", "Enterprise adoption & strategy"]
transcript: true
---

# How a personal AI productivity hack became Slack's internal tool

**Frances Coronel**

`GitHub Universe` · `Universe 2026` · `2026` · `20 min`

`#github` `#git` `#git and github` `#github tutorial` `#how to use github` `#github for beginners` `#code` `#coding` `#programming` `#developer` `#software` `#software development` `#GitHub Universe` `#GitHub Universe 2026` `#GitHub Copilot` `#Slack` `#Slack internal AI platform` `#internal AI tools` `#Frances Coronel` `#Internal AI tool catalog` `#MCP` `#model context protocol` `#developer experience` `#AI tooling` `#AI adoption` `#measure AI adoption` `#GitHub Projects` `#GitHub Issues` `#MCP server` `#GitHub Copilot custom skills`

[Watch the recording](https://www.youtube.com/watch?v=3Qyd9cIuULA) · [Conference site](https://githubuniverse.com/)

## Description

Frances Coronel, a product engineer at Slack, built a personal AI setup to work faster and shared it in a public channel. Engineers across the company started forking it without being asked. That organic pull grew into Slack's internal AI tool catalog: a single source of truth for Model Context Protocol (MCP) servers, skills, and GitHub Copilot agents, backed by an adoption dashboard tracking real usage data across teams. In this GitHub Universe 2026 session, Frances demos the catalog, shares six months of real adoption metrics, and shows how a personal productivity hack became org-wide infrastructure. You'll learn how to build an internal AI tool catalog on GitHub with Projects and Issues, measure adoption with real telemetry instead of surveys, and create the cultural conditions that make AI tooling spread on its own.

Speakers:
Frances Coronel, Senior Software Engineer, Slack

Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU

— CHAPTERS —

00:00 Introduction & the AI setup mess
01:08 From personal hack to internal tool
02:24 Introducing the DevX PI catalog
03:55 Meet Frances Coronel
05:14 Addressing AI knowledge silos
06:57 Catalog: a single source of truth
10:33 Catalog architecture & growth
11:55 Experimentation & automation with AI
14:39 Accessing the catalog via Slack
16:16 Cultivating an AI-first culture
17:52 Recommendations for internal AI tools

Stay up-to-date on all things GitHub by connecting with us:

YouTube: https://gh.io/subgithub
Blog: https://github.blog
X: https://twitter.com/github
Insider newsletter: https://resources.github.com/newsletter/

About GitHub
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

*3,200 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=0s)** Hello everyone. We can get started now. Hi, I'm Frances, I work at Slack. Could I actually get a show of hands? Who uses Slack today? Okay, that's a lot of people. Who has checked Slack at least once already today? Yeah. Okay. That's. That's how it is, right? Okay, cool. So non-related to slack. Does this look familiar to you all? Any agent right that you use is going to start creating this like, huge folder of all these custom things that is starting to learn from you and your bespoke way of how you work your skills. MCP servers, rules, agents, hooks, plug ins, all the things. It's all living just locally on your laptop. It gets messy very fast, especially if you're just using the CLI experience.

**[0:53](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=53s)** And you can imagine that at scale, like with 1000 engineers, as we have at Slack, this Bespoke setup for each engineer is very, very messy indeed. So this kind of ties into my own story back in January. Well, actually last November, opus 4.5 came out and then opus 4.6 came out and I really started to learn how to cook with claude code. In fact, everyone at Slack was really starting to learn how to cook with claude code, and my claude code configuration turned into a mess. It was just large. There was a lot going on, and people were starting to ask me questions like, Hey Frances, how were you able to do this or that? And I realized, wow, everything. Just kind of living locally on my laptop. Like if my laptop just was lost, I would lose literally everything. It felt very early 2000. So I went ahead

**[1:45](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=105s)** and moved my entire cloud code configuration into a git repo. Right? And I made this very simple, like bespoke website. It's like, hey, here's how I code at Slack. All of the stuff that I use, check it out. And this was bespoke to me as a product engineer on the messaging team at the time. And I just said, here, here's what I use. Here's a link. Have at it. And immediately, ten other engineers were forking that setup and trying to create their own version of this to showcase it. So after I shared that configuration back in January, nine months later in October, this one configuration has evolved into what I have dubbed the Dxp catalog, which has served as the front door to AI tooling and usage and enablement at Slack.

**[2:37](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=157s)** And I built this catalog how I would any other kind of product that I've worked on at Slack. I created an MVP, did it in a few days, shared an initial prototype, see how people responded, iterated, and responded to feedback right away. So this was this is how it looks like now. And today it has over 300 agentic tools surfaced. It has 113 unique people contributing to the plugins marketplace, and over 4 million MCP tools are called and surfaced through our dashboard, where we capture usage in a very specific granularity for us. So it has become a full end to end platform for all the things related to AI tooling

**[3:28](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=208s)** at Slack. And of course, we have our own custom mascot to make it fun called Inc, which is an octopus. For those who don't know, Slack stands for Searchable Log of all conversations and knowledge. And our original mascot was meant to be an octopus because we had our tentacles everywhere. You know, consolidation is very powerful. We want everything in one place. So we kind of got off that and went into the pixel version. So yeah, that goes into my intro. Like I said, I'm Francis, I work at Slack. I actually started in Slack in 2018 and then I boomeranged back to Slack in 2023. I was originally, as of January on the messaging team. I was working on surface areas at Slack, like the sidebar, that thing that you stare at all day. And then the notification system,

**[4:16](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=256s)** which was a very hot topic that we had to kind of refactor a lot. And it was in March that I realized that the workflows were calling to me. I really wanted to work in this space. I could see the impact it was going to have. And it felt bigger. And the problems were just so interesting to me, so I. So I switched and quickly after created this little mascot. It's Halloween week, so I gave it a little witch hat. You'll see a lot of that as well throughout the slides. Our team also owns buddy, which is our internal code review agent. We use a lot of fun dog quips for that. So yeah, that's, that's a lot of fun. And yeah, I'm based in the East Bay where I live with my partner Andrew, who's actually right over there with our three dogs.

**[5:08](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=308s)** So yeah, love dogs, love octopuses. That's a lot of fun. Cool. So that's a little bit about me. I'd love to actually get another show of hands. As I sort of share these out. So have you seen someone else's AI setup and thought that's really cool. I want to try that out. Could you could you show? Yeah. Cool. Were you able to know where to get that setup? Could you share? Nobody. No one. No one could find it. Kind of just one person. Okay. Could you install it? Right. Could you even install it? Could you be like, wow, Andrew. That's like a really cool setup. Can I get that? And it's like a, I'd have to do a lot of finagling to get this to you. You know, it's very bespoke to me.

**[5:56](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=356s)** That's, that's a a gap. That's, that's a knowledge silo because every single setup that we have is bespoke to how we work. Just like every company has their own unique way of working. So does every individual. Nobody is me and nobody is you. Right. We all have our own ways of working and each team does as well. An engineer on a data infrastructure team has a very different way of working than a product engineer on the messaging team. But as coding agents have made surface areas much easier to branch off into, the barrier to entry has also lowered. So something that felt completely unfathomable to me to explore before has now become a lot easier for me to branch into. I can explore other areas of the code base, so the ownership has sort of dropped,

**[6:46](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=406s)** which means we want to remove these silos of knowledge and make it so that everything is consolidated and accessible in one place. So the answer to this was the catalog, because we know that every setup is bespoke to one person, and we needed to have a place where we could consolidate all those setups in one place. One place where you could see all your skills, plugins, MCP servers, all the usage available to you just in one place. So we created that through the catalog. And now it can do a lot of things. The first thing basic enablement. When someone joins Slack, they should be able to ramp up really quickly with our tooling and setup. So we have a setup guide. We also have a directory.

**[7:35](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=455s)** This can also be actually invoked within Slack through Slack bot and our coding agent. And that's how all of the catalog works because sure visual surface area is well and good, but nothing beats being able to just prompt and being able to query for any of the data that you want at your fingertips. Where can I learn about a specific MCP server. Slack MCP maybe you've used it. Super useful. I use it all the time. We have very granular data on Slack MCP that anyone can see. We also make it very easy to know where to go. If you want to give feedback to that MCP server team internally, which is the platform Technical Architecture team. You can see what access is needed for the MCP, the endpoint, the installation, the tools that are available.

**[8:24](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=504s)** You can also see the top users of MCP. So this is the catalog. I am the top user of the of the catalog that I have. Catalog MCP that I have created. And we have had MCP server owners. Like for example, we have the analytics team that creates dashboards for, for data. And they were able to actually ask their top users, hey, can you give us feedback because you're actually our top users. Like what are the gaps that you have? And they were able to identify that because of the granularity of usage we offer in our catalog. We can see which ones are the most popular amongst all engineers, because we again, have that consolidation of everything in one place. So we can see the top tools for MCP servers.

**[9:13](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=553s)** We can see the top plugins people use, the top skills people use, and anyone can download these right from any open source projects. So superpowers for example, we saw that one was a really popular plugin that a lot of folks use and that kind of spread voraciously. Obviously, usage metrics, that's a big part of it. Token cost optimizations. That was a big part of the conversation, of course, as well. We can see all of that usage across the company in one place and dig into the level of granularity by team, by role, by levels. We can see costs at different in different ways. We can see which models people are still using. And we have a model gateway as well. So we can start, you know, limiting models that people use if we're like, everyone should be using opus 5.5,

**[10:03](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=603s)** let's make sure all the other models are deprecated and so on and so forth. Every individual also is able to see their own usage at a very granular level, so that they can help understand what is better for their own setup and how it has evolved over time. So each piece by itself is relatively straightforward, but together it definitely forms a pretty nice platform. So the first piece of this is just making sure everything is synced. Of course, in real time, not super complicated. We just made sure that we had all the sources of data being synced through GitHub actions, actually on a daily basis from our ownership directory and the different the monorepo and the different sub repos, where we host all the different types of data sources,

**[11:02](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=662s)** and then that feeds into the catalog. And then the catalog has the MCP server, which then every agent we support allows it to be called. So how big has it gotten since then? We actually have 60 MCP servers now built by 33 unique teams. All of them in one place. And then you can see the growth of the all the different tools from 85 back in March to now 310. And again, these are all just in one place. And that's like a 233% growth over that time period. So as people have learned all the different ways we can take advantage of our bespoke internal tooling, we can create easier ways to access those and then surface them in one place as well.

**[11:55](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=715s)** Something that was also very cool about the catalog is that we were able to move fast because it was a net new repo. It wasn't a mono repo where we had a lot of legacy infrastructure and rules that we would have to sort of rectify and resolve. So it became a testing ground for experimentation. And this goes into the story of two agents and one bot walking into a PR. So we had spec our coding agent, which we can invoke from Slack. We can have that start creating PRS in a factory type model, and also sharing developer previews of changes to the catalog. We can then have our internal review agent buddy comment on that PR, make sure that it has the feedback resolved, and that actually can go in a loop until we know that all checks have passed. Buddy has said no findings.

**[12:48](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=768s)** You're good to go. And then the service account can go ahead and actually approve the PR if there are other risk factors that have been identified and resolved, and also the team ownership has matched. So there is like some mechanical bars that need to be cleared, but we have sort of basically automated that process. And then that process actually was able to allow other teams to be able to use that type of loop because we mocked it out first in the catalog. So now over 3500 PRS were approved across 15 different repos using the same type of model. And currently it's about 1500 a week right now. So all of that started in the catalog because we allowed it to be a place where we could experiment freely without constraint.

**[13:37](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=817s)** And these other practices that are now spreading across Slack were also started in the catalog, which is enforcing LLM review as a gate before human review. So before you can even bother a human. Just making sure all checks pass and an LLM has said this is good to go. Resolving sentry backlog issues in a factory type model that was also part of the catalog first, and then team ownership being a gate. Because each team has its own internal knowledge about the service areas that they own. And so we found that team ownership is like one sort of risk variant we can look at to say, this is going to be a lower risk PR to ship, because this it is created by the team owner. Right. And they're on call, by the way.

**[14:26](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=866s)** Right. If they they show something and it breaks. We know that the team owners want to create a high standard here. So that has evolved now where we have a lot of folks using that. And then again, the catalog itself, it is just a website right at the end of the day. But because we have the MCP server and we have all this data that's running through it, you can invoke that that server through cloud Code Codex cursor, you can use it with Slackbot, which is our internal built in assistant. And we can also use it with RSpec, which is our internal coding agent that actually creates code channels. So the way that looks like is you can just ask without leaving Slack, no context switching. That's really important. So you can just ask Slack bot, which MCP should I use for this specific issue?

**[15:17](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=917s)** Can I check the usage? What skills would you recommend for this specific team at Slack? You can just say that right in a DM with Slack bot or in a channel with RSpec right away. And at Slack, a big thing, of course, not just lack of context switching, but also multiplayer. This is our internal coding agent spec. We call the same catalog MCP, along with all the 60 MCP we have internally through spec, so that all of that can be just manipulated right within Slack. And so the whole channel can now see the context. And again, you can actually sort of pretty much onboard through, through spec as well. Because the catalog MCP is surfacing everything through there. So this is an example of where we're asking what should I use to query our logs. Gives a recommendation.

**[16:06](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=966s)** Had to blur some stuff out there. And then also has other ones in case those are helpful too. And that's just from one simple prompt. So from there, I think what this allowed us to do over the last several months is really change the culture of how we view AI tooling at Slack. Admittedly, a lot of folks were very what's the right word? Hesitant to try out AI in the different ways, right? Like having AI be the sole reviewer of a PR is a very like big ask. It's a tall order, right? For a lot of folks. But kind of getting that that support in the culture, I think, also grew from this framework. So something we did is we grew this weekly huddle where we talked about the different things we were working on from 6 to 60 people.

**[17:00](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=1020s)** We also now have over 1000 people in our cloud code channel, where we freely share what we're working on. We had 352 people at our in-person tide Pool day, where we showcase a lot of our work as well. We did this in collaboration with anthropic, and then 90% of folks shared in our last survey that they actively share AI prompts and tips, which was up 29 points since the last survey. So I think with the work that we did, because we did it in public, that really helped enable like a culture that that felt more open and more open to experimentation. I think especially now in this era, you have to be very open to experimentation and being able to change quickly. If you want to do this at your own company.

**[17:53](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=1073s)** Here are five recommendations I would share from my own experience. So publish what you have today. Don't clean it up. Just sort of go with it. Just MVP, you can iterate. I think perfection is the enemy of good post in a public channel. I think you do a disservice if you always just DM only your teammate or have an NP DM or have a private channel, because then other people's agents and other humans in general cannot see what you have shared, and they cannot benefit from those learnings. Building one front door for every tool. So consolidation is incredibly powerful. If you already have a way to see all of this in one place, that's awesome. But if not, how can you get to that is going

**[18:41](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=1121s)** to actually open a lot more possibilities. A measure like a product. So data driven decision making. Having a tight feedback loop. Having a shared ownership model. Making it easy to contribute to this kind of platform. And then finally add in some moments of delight. I think there's a lot of reasonable anxiety. And change right now in our industry. Slack's mission has always been to make working more delightful, more simple, more fun and pleasant. And given that we're all on this roller coaster that, you know, we we have to be on, you know, tooling, the tooling changes all the time. So might as well have fun with it. Yeah. So that's a little bit about the catalog.

**[19:33](https://www.youtube.com/watch?v=3Qyd9cIuULA&t=1173s)** I really appreciate it. Thank you so much. Feel free to connect with me on LinkedIn or GitHub. And if you're building something like this, I'd love to hear about it. Thanks.
