---
id: w2NrzcVzpC4
title: "A pixel dog that writes songs: lessons from my first MCP server with GitHub Copilot"
slug: a-pixel-dog-that-writes-songs-lessons-from-my-first-mcp
conference: github-universe
conference_name: "GitHub Universe"
category: "General software conferences"
edition: "Universe 2026"
year: 2026
speakers: ["Yunika Liu"]
channel: "GitHub"
duration_min: 13
published_at: 2026-11-10T15:00:05Z
video_id: w2NrzcVzpC4
url: https://www.youtube.com/watch?v=w2NrzcVzpC4
youtube_url: https://www.youtube.com/watch?v=w2NrzcVzpC4
tags: ["github", "git", "git and github", "github tutorial", "how to use github", "github for beginners", "code", "coding", "programming", "developer", "software", "software development", "GitHub Universe", "GitHub Universe 2026", "GitHub Copilot", "MCP", "model context protocol", "MCP server", "MCP server tutorial", "GitHub Copilot MCP support", "Yunika Liu", "build custom mcp server", "AI desktop companion", "LED display", "Pixel dog", "GitHub Copilot custom tools", "developer productivity", "AI agents"]
topics: ["Agents & orchestration", "Coding assistants & agents"]
transcript: true
---

# A pixel dog that writes songs: lessons from my first MCP server with GitHub Copilot

**Yunika Liu**

`GitHub Universe` · `Universe 2026` · `2026` · `13 min`

`#github` `#git` `#git and github` `#github tutorial` `#how to use github` `#github for beginners` `#code` `#coding` `#programming` `#developer` `#software` `#software development` `#GitHub Universe` `#GitHub Universe 2026` `#GitHub Copilot` `#MCP` `#model context protocol` `#MCP server` `#MCP server tutorial` `#GitHub Copilot MCP support` `#Yunika Liu` `#build custom mcp server` `#AI desktop companion` `#LED display` `#Pixel dog` `#GitHub Copilot custom tools` `#developer productivity` `#AI agents`

[Watch the recording](https://www.youtube.com/watch?v=w2NrzcVzpC4) · [Conference site](https://githubuniverse.com/)

## Description

It’s 2 a.m. You’re deep in a solo coding session, and your IDE doesn’t notice you haven’t moved in an hour, but the golden retriever on your desk does. In this GitHub Universe 2026 session, Yunika Liu introduces Coco, a pixel-art golden retriever that lives on a desktop window and an LED display to encourage you while you build. Discover how she used GitHub Copilot and Model Context Protocol (MCP) support to build a custom server featuring WebSocket sync, animation triggers, and music composition in just one week. Learn how anyone can connect AI coding agents to custom hardware and build their own MCP server.

Speakers:
Yunika Liu, Product Builder, Independent

Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU

— CHAPTERS —

00:00 Meet Coco: the inspiration
01:14 Building a pixel-art golden retriever
02:20 GitHub Copilot & coco's music
05:23 Behind the scenes: MCP server
07:32 DJ Coco & hardware upgrades
09:55 Lessons from my first MCP server
12:14 Work-life balance & small joys

Stay up-to-date on all things GitHub by connecting with us:

YouTube: https://gh.io/subgithub
Blog: https://github.blog
X: https://twitter.com/github
Insider newsletter: https://resources.github.com/newsletter/

About GitHub
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

*1,733 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=0s)** Hello. Hello, everyone. So let's start with the very quick question. So show of hands. Who's ever talk your work problem to your pets. Yes. Great. Well I do. So my dog never asked any request for my project updates, but she heard a lot, a lot from me. So I want to introduce you. My dog. So this is Coco. A a three year old golden retriever. And she's a 6 pound baby. Super energetic and super friendly to human. And back then, this is a photo when she was a puppy. So small enough to sit on my lap.

**[0:49](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=49s)** She loved staying with me and walking with me, sometimes wagging her tail and sometimes give me a kisses. So. But sometimes I really wonder if she can understand the work that I am doing. So it all started with this project like, oh, can I have my dog talk back to me? Or even she can sing to me. So hi everyone. I'm Unica, a product builder. Today I'm going to show you the pixel dog that I built. And the lesson learned from building my first MCP Server. Well, actually I made a digital version of Coco. So she lives in a floating window on my desktop. And in addition, she also lives in this pixel display. It's called pixel.

**[1:45](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=105s)** So normally these two connect to Wi-Fi in my house. So these two like animation and movement sync each other. But today due to the Wi-Fi issue. So it's playing the offline animation here for this display. So cocoa for the digital version, she can React talk to me, send me messages, and also make music. So here's the floating window and also the pixel display here. All right, so let me show you cocoa in action. I did a short recording of me working with the GitHub Copilot. Hey, good to see you. What are we working on today?

**[2:35](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=155s)** So she talked to me occasionally, and I do have a menu so I can select different electric or Pomodoro timer and different options from there. So she doesn't need to like always floating on the top. So I'm showing here just for the web version. So now I'm doing like requesting her to write us a song. I'm typing like, oh, we are at GitHub Universe. Can you write us a short tomb for us? So I'm sending the request. So that's a very short melody composed by Koko.

**[3:25](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=205s)** And another example I want to show you is that a work situation. So sometimes I'm doing my work with her. For example, I want to remove the Pomodoro timer on that page to simplify the page. So I'm sending it to tell her to remove and hide the Pomodoro timer on that page. So she's doing the job right now with the GitHub Copilot. Very nice. So we get the cleaner web page here. And then I just I just tell him tell her like, oh, I'm happy with the result. So it triggers the tool of music composition. So she's writing another song for me.

**[4:26](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=266s)** Yeah, that's a very short and sweet melody. That's my first version of a digital Claude Code. So you've seen that there are two ways that Coco can make music. So the first, I can ask her to do the job to write a short term. And also I can just let the Copilot to decide when to celebrate based on our conversation and the context. I can also adjust the frequency of the engagement with Coco so she doesn't need to like throw out the party like every time when I finish a tiny task. So I think those like surprise moments are my favorite. So if I finish something, Coco can play the little melody for me and it gives me a moment to really pause there and enjoying the work in progress that I made.

**[5:22](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=322s)** So behind that, how Coco works. First, you can see that I'm using GitHub Copilot, so it gives the context for our conversation. And MCP stands for the model Context protocol. It allows it allows Copilot to use the tools that I built for Coco. I choose the MCP for this project because I use different AI coding agent. So I always like to switch between those AI agents. So other agents or tools that support the MCP so they can connect to the same MCP server. So here are a few example tools that I built for cocoa. It can react, it can talk to me and log some notes and also compose the music for me.

**[6:17](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=377s)** Well, and then so the next is the shared state. So that includes Coco's mood and save the notes as a temporary temporary memories. And also I set the timer for her. So it all lives in this MCP Server. So when I switch between my AI coding agent. So it can use the same state when they connected when they connect to my MCP Server. But just let you know that when I switch between different AI agents. So all the chat history and the conversation don't sync automatically between agent, but Coco can save all those memories just upon request for those AI agents. But for the long term, I really want to build the long term memory

**[7:14](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=434s)** in the future for Coco. So the server. So finally, the server sends all the updates to my desktop and the pixel and then the music play from my laptop. That's how Coco works today. Well, I'm very happy with my first version of Coco server MCP Server. And now here's what I am working on for my next phase. I really want to add a variety of music to Coco. The short and sweet version is great, but I'm not very satisfied for the for my daily for my daily work. I really want to build a DJ Coco. So for example, if I need to focus, I will have Coco to play the lo fi beats and if I finish something bigger and I want to throw out me a little dance party.

**[8:09](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=489s)** And if, let's say I want to win it down. And she could play something slower, soft jazz. Or maybe something like that. So that's the idea behind this DJ Coco. And I also like to upgrade her body. You know, here it's actually it's an extended monitor. If we can give her a robot body, that would be nice. There are lots of options out there. So has anyone seen the micro dog? The dog like robot. Right. So I think that's really cute. But I'm not sure if Coco would appreciate leaving a dark body. So I think this small robot called Stack chan. That would be a very great start.

**[8:59](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=539s)** So for now, I'm exploring this Stack chan. This little box feel like a good place because it can turn her head around. And also it can speak directly to me from that device. Yeah. In addition, it has a camera in in front of the face. I've already tried it. And here is a photo. It took the real Coco. That's the first photo. So we called Coco. Loves everyone. So we call this photo like have a coco nose right up so close. Yeah, I know, I know, she just need to work on the personal space. Yep. So I just had a lot of fun,

**[9:47](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=587s)** like building this MCP and it just give me a lot of ideas. And again, I think here are a few things that I learned during this project. So first, give weird idea a chance. I actually didn't know how to build. Build this at first, but I had an idea like, I really want to have my dog to write songs to me. So that's the moment and the desired outcome that I want to build. So I describe this idea to different AI coding agent and I select one of them, and when I build it, I also just switch between them and trying to see which one is the best practice. And when I'm exploring these options, I learned a lot.

**[10:39](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=639s)** That is, you don't have to figure it out everything like every step at the beginning, but you just need to test it out for the small step. And the second thing is that sometimes it can be just a very tiny bug. I had trouble to connect Coco to a coding agent, so at first I thought, it's a complicated problem and I spent ages trying to fix that out, but eventually it turns out a small slash in a URL. So that was it. So that reminded me to check all the small details before looking for a big and complicated solution. And finally, I think consistency is hard. I tell Coco what I am working on

**[11:31](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=691s)** and later sometimes she doesn't really remember all the thread, so I really want to have her remember the important parts with me, like how we interact each other and. So that's why I think the long term memory. That would be really great to build into the MCP for the next phase. So it's not only about the saved information, but also you need to understand like which portion you need to fetch at each time. So ultimately, I really want to have her still feel like Coco no matter which AI coding agent switch to. And yeah. So lastly, in our busy days, I know we all talk about efficiency and want to get the work faster

**[12:22](https://www.youtube.com/watch?v=w2NrzcVzpC4&t=742s)** and get more done, but I think how we feel while we work, that matters too. So this little moment, like wagging tail or just give you a short melodies, I think that matters too. So those are small things, but they give me a reason to pause, to smile and enjoy the progress that I made. Yeah, I really hope no matter how busy you are, those coding tools or the small project like this can make you smile or just pause there to enjoy the progress that you made. Yeah, that's why I built Coco. Thanks so much for joining me for this small project, and I hope you enjoy the rest of the event. Thank you.
