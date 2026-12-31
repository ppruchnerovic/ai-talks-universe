---
id: oOv7nb8jbto
title: "Setting Up a Software Factory, Part 1: Your First Issue"
slug: setting-up-a-software-factory-part-1-your-first-issue
conference: ai-devcon-tessl
conference_name: "AI DevCon (Tessl)"
category: "Practitioner AI conferences"
edition: "Tessl"
year: 2026
speakers: []
channel: "AI Native Dev"
duration_min: 7
published_at: 2026-12-08T07:40:57Z
video_id: oOv7nb8jbto
url: https://www.youtube.com/watch?v=oOv7nb8jbto
youtube_url: https://www.youtube.com/watch?v=oOv7nb8jbto
tags: []
topics: ["AI in the SDLC & engineering orgs", "Coding assistants & agents"]
transcript: true
---

# Setting Up a Software Factory, Part 1: Your First Issue

**Speaker not identified**

`AI DevCon (Tessl)` · `Tessl` · `2026` · `7 min`

[Watch the recording](https://www.youtube.com/watch?v=oOv7nb8jbto) · [Conference site](https://tessl.io/devcon/)

## Description

Setting up a software factory takes a few clicks: connect GitHub, file an issue, and a coding agent in the cloud turns it into a PR you review and merge. James and Hamza from Tessl walk through it step by step, from a fresh fork of the Tessl Carnival repo to a new ring toss game deployed live.

Watch the rest of the series:
Part 2 – Automated code review with loops: https://youtu.be/gDrIYh2MFUA
Part 3 – Making your factory self-improving: https://youtu.be/57Spm3w0Xhc

What we cover:
– How to set up a software factory in the browser, step by step
– Connecting the Tessl GitHub app and forking the Tessl Carnival starter repo
– The GitHub settings your factory needs, including automated deploys to GitHub Pages
– Choosing your issue source: GitHub, Linear, or Jira (coming soon)
– Filing your first issue and watching Claude Code implement it in the cloud
– Reviewing and merging an agent-written PR, just like any other pull request

Chapters:
00:00:00 - Introduction
00:00:36 - Connecting GitHub and forking Tessl Carnival
00:01:35 - Configuring GitHub issues, PRs and Pages
00:02:08 - Choosing where issues come from
00:02:36 - Turning on your software factory
00:02:56 - Filing your first issue
00:03:34 - Claude Code implements the issue in the cloud
00:04:46 - Reviewing and merging the agent's PR
00:05:50 - Playing the new ring toss game
00:06:11 - Up next: Tessl code review

Build your software factory, one workflow at a time, with Tessl:

🔔 Subscribe for weekly videos on AI-native development

Which issue would you hand to your software factory first? Tell us in the comments.

## Transcript

*1,451 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=oOv7nb8jbto&t=0s)** Hey everyone, I'm James. And I'm Hamza. And in this series, we're going to help you set up your Tessl factory for the very first time. We're gonna look at turning a factory on. Let's turn it on. Let's do it. Filing your first issue. So the factory's kicked off. It's created the issue for you. Following that through the factory and getting it merged. We'll then turn on Tessl reviewer, our code review app, that makes sure that you're adding in good quality code every step of the way. It's found a major issue with our game. And then finally, we'll look at some options for a self-improving factory. So how can we automate the improvement of our factory over time? Let's get into it. So in this video, what we're going to do is actually set up our factory. And we're going to do this through the browser, step by step here, and show you how simple it is to get your Carnival up and running with Tessl. So let's get started.

**[0:48](https://www.youtube.com/watch?v=oOv7nb8jbto&t=48s)** So the first thing we're going to do is set up a factory. Your own factory. We're going to connect GitHub, get our GitHub app installed, and then we're going to set up a first issue and dispatch it to the factory. So the first thing we need to do is connect a GitHub account. So if you go and install our app onto GitHub, we'll take you through to the GitHub sign-in page, where you can select the organization you want. You can give us access to all your repositories or just a small selection. So from here, you can pick a repository that you might already have, an existing one, to use the factory with. But for our example, we're going to use our Tessl Carnival game. So if you want to hit fork on GitHub. And this is basically an app that we've already created for you to be able to kind of get going with this very quickly. So I'm just going to assign an owner and create the fork. So while we're here, we want to make sure some of our settings on GitHub are

**[1:39](https://www.youtube.com/watch?v=oOv7nb8jbto&t=99s)** already turned on. So we're going to head to settings, make sure issues are turned on. and in this case, collaborators only is fine. We're going to make sure all of our pull requests are turned on as well. And one final thing that you might want to also turn on is going to GitHub Pages and making sure your GitHub Actions are also working. This means that then the Carnival app will automatically deploy to GitHub Pages, so that you can see your changes once the factory starts pushing new features. So we've connected GitHub now and we've set up our fork. So we're back on Tessl. The next thing we need to do is decide where our issues are going to come from and where they're going to read from. For this example, we're just going to use GitHub because it's simple and we already have it set up. So you can see here, we've already got GitHub selected. And now we're going to turn our factory on and create our first issue. You can use Linear. And of course, we've got Jira coming soon.

**[2:29](https://www.youtube.com/watch?v=oOv7nb8jbto&t=149s)** But the factory will work exactly the same regardless of whatever it is that you choose. So use the system that you're most happy and comfortable with. Let's turn it on. Let's do it. Cool. So you can see our factory has sprung to life. We've got our issue intake, where it's being fed from GitHub issues. We have our implementation stage, where we have agents actually writing code. We have a code review stage, which we'll talk about later. We have our review and then finally merge. So the first thing we're going to do is give it a first issue. So if you want to pick one of these, Hamza. So let's add a game here. Ring toss sounds great to me. So this is already an issue that we've already got in the Carnival repo. So this is to kind of get you started. So let's, let's go for it. Cool. So the factory's kicked off. It's created the issue for you.

**[3:17](https://www.youtube.com/watch?v=oOv7nb8jbto&t=197s)** You can take a look at that. It gets created in GitHub just like any other issue that you might create in GitHub. And from here we can monitor the progress of that. So right now, that issue is being taken from GitHub and being given to the factory, to the implementation stage where the agent is starting up and running in the cloud. So I can see that the agent logs have started here. But what's actually going on? So we've spun up an instance of Claude Code in the cloud. And it's taken the issue that we created in GitHub, and it's now implementing that issue. So soon, we should see a PR arriving that we can review, just like we would with any other normal PR. And we don't have to wait here, so we can head to the factory floor, and we can see the progress of the issue as it is right now. And you can see it's still at the writing code stage. If we wanted to, we could add more issues here and actually get the factory to work on multiple things at the same time.

**[4:05](https://www.youtube.com/watch?v=oOv7nb8jbto&t=245s)** I think for the moment, let's keep it simple and let's wait and see what happens. once the agent is finished and completed this task. And you can always go back, so you can see exactly what's happening at any given time without it being a black box. Should we jump over to GitHub as well and just have a look at the, the ticket over there? Okay. So you can see here, we've created that issue within GitHub. If we jump over, you can see that the agent has created a bunch of instructions on how to complete the task as well as acceptance criteria. And you can see here, Tessl is posting within the issue, updating us on progress and how it's getting on. And actually we can see the PR has already been opened. So let's take a look. So I guess I could just review this like any normal PR that I would have had in the past, right. So I can see what it's done, where it's done it, and if I'm happy, I can even merge

**[4:56](https://www.youtube.com/watch?v=oOv7nb8jbto&t=296s)** the pull request. Exactly that. So we're using the exact same processes that a human would have done if they had written the code on their machine with an agent and posted it to GitHub. Apart from, it's all happening automatically in the cloud, without you having to worry about creating the PR and shepherding it through. The only thing you need to do as a human is just check the code and make sure you're happy with it. So let's take a look at what Tessl has created for us. So let's jump over to the files. You can see here, we have a test, which is great. You can see the code as well. The agent's created a bunch of parameters for us, so we can control how the game plays. And you can see it's even added a little README as well. So this all looks great. I think we should merge it. So we hit review, we hit approve, and we submit that review. Cool. So let's merge this in. Looks like we have a PR comment that we can add in, and done.

**[5:44](https://www.youtube.com/watch?v=oOv7nb8jbto&t=344s)** Looks great. Let's merge it. Well, you can see we've added the ring toss game. We've merged that code and it's been deployed live. So if you want to walk over to it and start playing with it to see if it's fun. Alrighty. So I'm giving this a go. And obviously I'm not very good at the ring toss game. Oh, finally one. It does look pretty difficult. But we can always change that with the factory. Totally change that. So it's amazing that we've been able to add our first game here, but what are we going to do next? So we're going to set up Tessl code review next. It's great that we can start generating loads of new features really quickly with the factory, but it quickly becomes quite unmanageable, the amount of code that you have to review as a human. So review is going to help us with that. And in our next episode, we're now going to show you how to get it set up.
