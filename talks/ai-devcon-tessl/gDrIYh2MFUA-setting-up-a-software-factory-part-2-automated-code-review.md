---
id: gDrIYh2MFUA
title: "Setting Up a Software Factory, Part 2: Automated Code Review"
slug: setting-up-a-software-factory-part-2-automated-code-review
conference: ai-devcon-tessl
conference_name: "AI DevCon (Tessl)"
category: "Practitioner AI conferences"
edition: "Tessl"
year: 2026
speakers: []
channel: "AI Native Dev"
duration_min: 6
published_at: 2026-12-08T07:40:57Z
video_id: gDrIYh2MFUA
url: https://www.youtube.com/watch?v=gDrIYh2MFUA
youtube_url: https://www.youtube.com/watch?v=gDrIYh2MFUA
tags: []
topics: ["AI in the SDLC & engineering orgs"]
transcript: true
---

# Setting Up a Software Factory, Part 2: Automated Code Review

**Speaker not identified**

`AI DevCon (Tessl)` · `Tessl` · `2026` · `6 min`

[Watch the recording](https://www.youtube.com/watch?v=gDrIYh2MFUA) · [Conference site](https://tessl.io/devcon/)

## Description

Automating code review is what lets a software factory keep up with its own output. James and Hamza set up Tessl code review as a loop that checks every agent PR against the criteria you care about, flags what needs fixing, and approves the changes that pass.

Watch the rest of the series:
Part 1 – Setting up your factory and filing your first issue: https://youtu.be/oOv7nb8jbto
Part 3 – Making your factory self-improving: https://youtu.be/57Spm3w0Xhc

What we cover:
– What a loop is: a skill that runs on a schedule or on an event in your software development life cycle
– Installing Tessl code review for automated reviews on your repository
– Choosing when reviews run, and letting the reviewer approve changes
– Filing several issues at once and letting the factory work on them in parallel
– An agent feedback loop in action: the reviewer flags a bug, one comment sends it back to the factory, and the reviewer approves the fix
– Deciding when a minor review finding can ship as is

Chapters:
00:00:00 - Recap: reviewing every PR by hand
00:00:20 - What is a loop in a software factory?
00:00:55 - Adding the Tessl code review loop
00:01:34 - Choosing when reviews run and what they can approve
00:01:58 - Filing issues from templates with the Tessl label
00:02:52 - Running multiple issues through the factory at once
00:03:37 - Code review catches a major game-state bug
00:04:12 - The factory fixes review feedback automatically
00:04:40 - Two new games merged and live
00:05:10 - Up next: a self-improving factory

Build your software factory, one workflow at a time, with Tessl:

🔔 Subscribe for weekly videos on AI-native development

What would you want an automated code reviewer to check on every PR? Tell us in the comments.

## Transcript

*1,275 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=gDrIYh2MFUA&t=0s)** So in the last episode, we added our first game onto this. You can see we've added the ring toss game, we've merged that code, and it's been deployed live. So if you want to walk over to it and start playing, see if it's fun. Well, we had to manually approve the PR and actually do the code review ourselves. Yeah. So how can Tessl actually help us do this through the factory, so that we don't have to review every single PR? So we can go in and set up Tessl code review. This is going to automatically review each PR against a set of criteria that we think is important, and take out a bulk of the review work that we need to do. So we're going to set that up using a loop. So what exactly is a loop. So a loop is a skill that runs on an automation. That automation might be a schedule, perhaps running a skill every night at, say, 2 a.m. Or it might be on an event that happens in your software development life cycle. That might be on a PR being opened or a PR being merged, or a new ticket being created. Everything you see in the factory is created through a loop already, and

**[0:52](https://www.youtube.com/watch?v=gDrIYh2MFUA&t=52s)** code review is also a loop. So let's go set it up. So let's jump over onto the Loops tab within our factory. So from here, we're going to click Add a Loop. And it seems like Tessl already has a few loops that I can start with. Yeah. So you can see we've already set up the ticket-to-PR loop. You can see the factory is running, and that's what's built our ring toss game today. But for this, we're going to jump into the code review loop. So we've already had code review installed in the past. For the sake of this demo, we've uninstalled it, but let's reinstall it again and go through that flow. So again, we jump over to GitHub. We select the org. We make sure we've got the same repository selected as previously, and we install that. So here, you can see code review is now set up and connected to GitHub. But we actually need to turn it on for the repositories that we care about. So if you hit Turn On. So from here, we've got a couple of different settings that we can configure for our repository.

**[1:40](https://www.youtube.com/watch?v=gDrIYh2MFUA&t=100s)** We can choose when the reviews happen. I think for our case, let's select After Every Update. So the agent is going to do a code review on every change on that branch. So we're going to change the review behavior as well. We're going to allow Tessl code review to actually approve changes. So if you select that one and then hit Save Settings. So now that we've turned on code review, I should be able to see all my PRs being reviewed by Tessl and telling me I'm good to merge. So I'm going to give that a go and head back to my factory here, Tessl Carnival. And I'm going to create my next issue. And in this case, I'm just going to use one of the templates that we have available for us. So whack-a-mole or hook-a-duck. Let's go for whack-a-mole writing. So I'm just going to review everything here. This issue seems pretty good.

**[2:27](https://www.youtube.com/watch?v=gDrIYh2MFUA&t=147s)** Yeah. Seems pretty good. Sounds good to me. That's great. That. So what you'll notice here at this point is that the factory hasn't picked this up yet. So we could go back and change this if we wanted to, or share it with a colleague and get some kind of confirmation and make sure that the whole team is happy with this issue. But for now, if we assign the Tessl label, that will assign it to the factory and kick off the implementation flow. So you can see the eyes have now been added here, which tells us that Tessl has picked up this issue and should be good to go, but we don't have to do these one at a time, right? The whole point of a factory is to add a lot of these things together. So I'm going to add a brand new issue here. And let's just do the hook as well. Why not? Sounds good to me. And again, so we can see we're happy with the contents of the issue here. I'm going to add the label for Tessl directly here and create the issue. Awesome. And so you've just created the issue,

**[3:20](https://www.youtube.com/watch?v=gDrIYh2MFUA&t=200s)** and we can see immediately that the eyes have been added to this, and Tessl has picked this up and is starting to turn that into a PR. So actually this is the real power of a factory. We can create as many issues as we want at any given time, giving you more time to figure out what it is, the thing that you want to build next. So here we are with the hook-a-duck issue, so we can see that Tessl has already picked it up and even opened a PR for us. So let's open up the PR and see what that looks like. So you can see here the factory has filled in what it's done. And if we scroll down, you can see the reviewer has also done a review and left a comment. And actually, it's found a major issue with our game related to the game state and how the frames are rendered. This makes sense. I think we want to fix this. So if you want to go ahead and ask the factory to fix that, it should pick it up automatically, and it'll go and address those feedback comments.

**[4:12](https://www.youtube.com/watch?v=gDrIYh2MFUA&t=252s)** So you can see the factory has picked up the comment that I've posted here. and it'll start working on this right away. In the meantime, while we wait for that, let's jump over to the whack-a-mole game and see where we're at with that one. So it looks like that one's already been created as well. Yeah. And you can see here that the Tessl reviewer has found a minor issue. I think it's fine. We can skip over that. I don't, I don't think we need to fix that. And you can just hit merge and get this into the codebase. Boom. It's merged. We have our second game in the Carnival app. Cool. So from here, we can jump over to our game and see what whack-a-mole looks like. And you can see here it's popped up in the corner. You can go and play that if you wanted to, but let's jump back over to our hook-a- duck game and see how that's doing. You can see here that the factory has fixed that issue, and if you scroll down, you can see that the reviewer has reviewed it and approved it.

**[5:02](https://www.youtube.com/watch?v=gDrIYh2MFUA&t=302s)** So now we're ready to merge this PR. All right. So let's merge this one as well. Right now, we've got the hook-a-duck game in our carnival. So, you know, the amazing thing is we've managed to merge in lots of games in a very short space of time. But the thing I'm concerned by is how do I make sure that I'm not producing slop each time I add a new game into the factory? So Tessl's factory actually has a bunch of self-improving, self-learning features, and in our next episode, we're going to set all those up and show you how to make your factory self-improving.
