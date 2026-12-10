---
id: ZHYA-v4Vk2g
title: "Jeroen Janssens - The Modern Tool Builder_ CLIs, Agents, and PEP 723"
slug: jeroen-janssens-the-modern-tool-builder-clis-agents-and-pep
conference: pydata
conference_name: "PyData"
category: "Practitioner AI conferences"
edition: "PyData"
year: 2026
speakers: ["Jeroen Janssens"]
channel: "PyData"
duration_min: 35
published_at: 2026-11-20T16:46:54Z
video_id: ZHYA-v4Vk2g
url: https://www.youtube.com/watch?v=ZHYA-v4Vk2g
youtube_url: https://www.youtube.com/watch?v=ZHYA-v4Vk2g
tags: ["Python", "Tutorial", "Education", "NumFOCUS", "PyData", "Opensource", "learn", "software", "python 3", "Julia", "coding", "learn to code", "how to program", "scientific programming"]
topics: ["Agents & orchestration", "Coding assistants & agents"]
transcript: true
---

# Jeroen Janssens - The Modern Tool Builder_ CLIs, Agents, and PEP 723

**Jeroen Janssens**

`PyData` · `PyData` · `2026` · `35 min`

`#Python` `#Tutorial` `#Education` `#NumFOCUS` `#PyData` `#Opensource` `#learn` `#software` `#python 3` `#Julia` `#coding` `#learn to code` `#how to program` `#scientific programming`

[Watch the recording](https://www.youtube.com/watch?v=ZHYA-v4Vk2g) · [Conference site](https://pydata.org/)

## Description

**script** (_noun_, _Computing_) A sequence of instructions, often single-purpose and context-dependent, that is interpreted by another program.

**tool** (_noun_, _Computing_) A reusable and flexible piece of software designed to solve problems across different contexts or aid in accomplishing diverse tasks.

Being able to write Python scripts is an incredibly useful skill, allowing you to automate nearly any task imaginable. However, with a bit of extra effort, those brittle scripts can be transformed into robust, reusable tools. In particular, tools that you can run from the command line or that can be run by coding agents. Future-you will thank you for making the extra effort.

In this talk, we will explore why you should graduate from writing scripts to building tools, particularly command-line interfaces (CLIs).

CLIs have been around for over 50 years. Thanks to the rise of coding agents, being able to understand and use the command line is now more important than ever. I'd say there are three reasons for this. First, coding agents rely on CLI tools such as find, grep, and git (and maybe yours!). Second, some coding agents, such as Claude Code, are themselves CLI tools that you can incorporate into your scripts. Third, agents are actually really good at helping you to build your own tools, so if you use them there's really no excuse anymore.

The talk first explains why you should consider turning your scripts into flexible, reusable tools. Then, it covers the steps needed in order to do so. Outline:

- Introduction: The CLI Renaissance (5 mins)

- The Unix Philosophy is the AI Tool Philosophy (5 mins)

- Designing for Humans and Agents (10 mins)

- Zero-Setup Execution with PEP 723 (5 mins)

- Polishing the Interface (5 mins)

www.pydata.org

PyData is an educational program of NumFOCUS, a 501(c)3 non-profit organization in the United States. PyData provides a forum for the international community of users and developers of data analysis tools to share ideas and learn from each other. The global PyData network promotes discussion of best practices, new approaches, and emerging technologies for data management, processing, analytics, and visualization. PyData communities approach data science using many languages, including (but not limited to) Python, Julia, and R.

PyData conferences aim to be accessible and community-driven, with novice to advanced level presentations. PyData tutorials and talks bring attendees the latest project features along with cutting-edge use cases.

00:00 Welcome!
00:10 Help us add time stamps or captions to this video! See the description for details.

Want to help add timestamps to our YouTube videos to help with discoverability? Find out more here: https://github.com/numfocus/YouTubeVideoTimestamps

## Transcript

*4,087 words · source: supa (en, exact timings)*

**[0:47](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=47s)** Ik zal jou introduceren. >> Oké. Dankjewel. Ik heb nog twee minuten nodig. >> Ja, geen probleem. >> Ja, die ga ik er ook in doen. Ja. >> [snorts]

**[3:05](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=185s)** [snorts] >> Yeah. Nice. Thank you.

**[3:55](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=235s)** >> [snorts] >> Hi everyone. Welcome. Next up we have Jeroen Jansen, PhD. He is head developer of relations of at Posit, and author of the Python Polars, the definite guide and Data Science at the Command Line. His talks about turning brittle scripts into robust tools, CLIs, that your future self, coding agents, will thank you for. Please welcome Jeroen. >> Hands up if you've ever written Python code that that for example loads in some CSV,

**[4:43](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=283s)** prints out its shape, first 10 rows, right? How many missing values there are, right? Let me see those hands. You know something like this, right? Now keep your hands up if you still know where that code actually is. All got your hands down. So and that is exactly what this talk is is about, right? That's what we're going to tackle today. We all write this code, right? We write it constantly, whether that's in a script or in a notebook, and then we throw it away and then a couple of weeks later rewrite, you know, similar code, slightly different, slightly worse, different script, different notebook. And so

**[5:31](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=331s)** I want to start [clears throat] by giving you two definitions, two words because that's the whole spine of this talk. Right? On the one hand we have scripts and Python is great at that, right? You can use practically anything. You can you can let Python do practically anything. So you know, but the thing is it's often single purpose, very context dependent, and yeah. Contrast contrast this with a reusable tool, right? Which is often much more flexible. And so, my general advice today is that you should, you know, put in a little bit of extra effort to turn a throwaway script into a reusable tool.

**[6:23](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=383s)** My name is Jeroen and yes, I I love the command line because when I was talking about those tools, I was specifically talking about command line tools, tools that you can run from the Unix command line. And many years ago, I I wrote a book about this, which means that I've spent a lot of time thinking about this problem. Now, these days I do developer relations at Posit which is the company behind tools such as Quarto, Shiny, Great Tables, Plotly Positron. All right, I I also wrote this this other book together with Thijs Nieuwdorp and tomorrow during the lunch break, we're giving away a couple of signed hard copies. So, if you're interested,

**[7:13](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=433s)** come visit us. It's the Posit and Posit booths, they're they're next to each other. So, now back to scripts and tools. Going from a throwaway script to a reusable tool has has never been really difficult, but it's been quite annoying, right? And you weren't really sure whether it was worth it. So but now thanks to the rise of coding agents, this has completely changed. And at the same time, the value of creating a reusable tool has roughly doubled because now you have a second type of user. Spoiler, it's that same agent. What?

**[8:02](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=482s)** So the command line is is old. It's really old. It's even than I am. Now, Unix came out in 1971. That's that's 55 years ago. Think about it. About 10 years ago, the command line became a a little bit more popular again, right? We on Hacker News, there was this period where every single day there was a new command line tool coming out that made the command line more ergonomic faster. And then more more recently, about a year and a half ago, over the span of 4 months, three different vendors came out with different coding agents. And they they all chose the command line as their interface, right? So all of a

**[8:52](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=532s)** sudden, the command line became the the most important interface again. Now I'm expecting my book Data Science at command line to become a bestseller any day now. And there are actually three reasons why the command line and agents are such a match made in heaven. The first reason is is that agents run CLI tools. Right? If you look at what an agent actually does when it's working, it's calling all these command line tools. Grep find LS cat. Right? These tools are the hands of the agent. All right? Your tool, your next tool could be on that list, right? Every tool that you build can become a new capability for for the

**[9:41](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=581s)** agent. Not through integration, not through some plugin system. You put an executable somewhere that the agent can reach, and all of a sudden, its toolbox just got bigger. Now, here's the second reason. Agents are actually well-behaved Unix tools themselves. Right? Who's ever used Claude like this? Right? When you [snorts] specify the dash P flag, it becomes tool that you can pipe into. So, yes, one person over here. It's two, three. All right. A few people here have tried it, not everybody. It's great because now you can pipe into it. It produces text on standard out. Uh it can even uh produce JSON data that

**[10:30](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=630s)** you can further process. And that means because it's a well-behaved Unix tool that you can uh also loop over 1,000 files, for example, that you wanted to process, or you can put it into your own script or notebook or tool. And so the agent stops becoming a chat window and all of a sudden becomes a component that you can compose with. And so the the people building these agents, they didn't choose an interface from the '70s because it's charming. No, it's it's because it works. And now the third reason, and this is the the reason that will really uh remove your last excuse to go from that throwaway script to a reusable tool.

**[11:19](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=679s)** And that's because agents are really good at building CLIs, right? There's a lot of boilerplate. There's it's well-documented, um heavily patterned code, and this is exactly the the thing that an agent is good at. And so the tax that you use to pay to productionize a script, right? That boilerplate that made you think ah it's not worth it. That has essentially gone to zero. So, here's the plan for today. We'll use a a tool called Peak, right? Based on those five lines I showed at the very beginning, and we'll we'll turn it into something that you actually want to keep, that you can reuse for other projects. Now,

**[12:07](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=727s)** again, agents and the command line are a match made in heaven. So, let's dive a little bit deeper into why that is. The Unix philosophy can be summarized into three lines, right? Do one thing well, make it work together with other tools, and text uh is the universal interface. And I've been quoting this as advice for years. And it's, you know, um it's not just advice anymore. It It now actually has become a spec, right? Because each of those lines is now a requirement of whether an agent can use the tool that you're building. So, let's let's uh have a look at each line here. First line. For a human, do one thing well is about

**[12:56](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=776s)** comprehensibility. But for an agent, it's a matching problem. So, here's my goal. What tools do I have available and which one fits? A tool that does one thing clear is easy to match. Yeah, but if you have say data_utils.py with 14 different subcommands and overlapping flags, now that's a tool that either the agent will use wrongly or avoid entirely. Now, composition, the second line. Your tool doesn't have to do everything, right? We have curl for downloading files, we have jq for processing JSON, we have xargs to parallelize jobs, and the agent already knows how to chain those together, right? As long as your

**[13:44](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=824s)** tool will emit structured output, right? You inherit the entire ecosystem for free. And the third The third line has aged into something almost eerie. Text is the universal interface, and LLMs, large language models are by definitions by definition things that consume and produce text, right? Unix and LLMs happen to speak the same medium, and there's no adapter layer, no SDK, no schema negotiation, no protocol version, a pipe just works. Back to our five lines.

**[14:32](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=872s)** This works perfectly for exactly one file on exactly one machine and it's about useful for about, you know, a couple of minutes. So let's fix the most obvious problem first. It only knows about one file. Now we can do that by adding arguments to our tools, right? There are Here are three ways to do that depending on whether you want to stay in the within the standard library or whether you're okay to use additional dependencies. My personal preference is typer, right? A really thin skin over a a callable. And uh it's very different from our pars, which is imperative and it's it's kind of like this parser bolted on the top of your script. And that separation is worth a lot. So Oh, and the output of typer also

**[15:21](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=921s)** looks prettier. So here's the more interesting design question and the one that I didn't really know how to ask a year ago, who is this tool actually for? Right? Because now there are two types of users and they want opposite things. Your human user, which could be yourself, wants a pretty table, right? With aligned columns, uh the worst column at the front so that you can spot problems. You want color, thousand separators. But your agent wants none of that, right? Color codes are noise and all that Unicode box drawing that's, you know, has to be parsed with a regex that will often fail. It's it just wants, you know, the thing that actually matters.

**[16:10](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=970s)** The um right? The tokens that actually matter, right? Now the wrong answer to this is to build two different tools. The right answer is to have one tool with one flag that can produce these two renderings. So your human output is the default. And by adding dash dash JSON, you get the machine version. Now this you know differs per tool still. It's an emerging convention to use dash dash JSON. Claude itself uses dash dash output dash format equals JSON right? But I guess it also depends on how many output formats you actually want to support. But I have seen dash dash dash dash JSON Wow. dash dash JSON quite often.

**[17:00](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1020s)** And it's it's just well a couple of lines changed if you want to implement this. Now here's something to think about. And it really changed the way I am writing CLIs, right? The first thing that an agent does in order to understand what a tool does is run dash dash help. And so the output of that command goes straight into the prompt of an agent. So dash dash help is not documentation. It's a prompt. You're actually prompt engineering without you even realizing it. And so your your README meanwhile will be exactly read never by no one. So let's just put some examples in it,

**[17:50](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1070s)** right? Syntax tells you what's possible. Examples explain what the tool is for. And this is useful for both types of user, but an agent specifically will find out other ways to figure this out and that can get costly as well. [snorts] Error messages and exit codes are the same idea, right? If you provide a good error message, that is something that will allow the agent to recover from. Same with exit codes. Right? Doesn't to figure out from standard out whether it it succeeded or not. This is a Unix convention Yeah? But when it comes to an agent,

**[18:41](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1121s)** there an agent is unable to confirm, right? So you have to flip it around, right? Best case it hangs forever, worst case it figures out that it can pipe yes into your tool and this turn it into something that can yeah ruin your entire machine. So you may dry run the default behavior and if something you know is potentially destructive you require an explicit dash dash yes. [snorts] Now we come to one of my favorite things that have happened to Python in recent times. We've all been here, right? You have a well-designed tool and now you've hit a wall uh that has killed more Python tools than bad design ever did. Yeah? Before you know it you're uh explaining virtual environments, writing

**[19:28](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1168s)** a README, distributing uh or maintaining a requirements.txt file, right? So the whole distribution is is growing out of proportion. It's even worse with an agent. Um right? Very often it it'll install things in your global uh on your global system not inside a virtual environment. So these uh you know you want something that just runs. And PEP 723 fixes all of this with an idea so simple it's kind of annoying it took so long. So we can now let the script declare its own dependencies inside itself, right? It's a comment so Python uh ignores it entirely,

**[20:15](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1215s)** but a compatible runner like UV reads it, resolves those dependencies into an isolated environment and then runs your code in it. That's it. [snorts] So and there it it goes even further, [cough] excuse me, [snorts] if you add this hash bang at the top, you can just run your tool like it is any other executable, especially if you then also put it on your global path. Oh, and make it executable, right? So but these steps, right, really turn your Python script into a into something that feels like a proper tool, right? This is the go binary or rust binary experience, right? Uh but then now possible in Python using a comment.

**[21:06](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1266s)** Now, of course, you need to let the agent know that your tool exists. And this is all that's necessary for for our tool. Uh [snorts] these couple of lines, you either put it in agents.md or claw.md um and that's remarkably little effort to extend what the agent can do. This is the whole this is the whole integration, right? There's no install step for the agent to get wrong. There's no environment to guess. It works. So yes, I should have demoed this. I knew it. All right. So we're in claw code

**[21:56](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1316s)** and um uh my my screen size let me get it out of this. My screen size is slightly All right. I just got a new data set, animals.csv. And because of claw.md, it knows it can use peak, right? We're now a couple of iterations further with with those arguments and all. But uh it's a bit fast, but you can rerun this if you go to the GitHub repo that the uh where the QR code will will lead you. [snorts]

**[22:46](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1366s)** Okay okay. You know what? And there are all these best practices and things you can you can do to make it a really polished command line tool, right? Add dash dash version, um make it honor the no color uh uh setting, uh being able to handle broken pipes, all of this. And you know, I was going to show you a demo of how the agent can can add these things, but then I'm like, what if I just let the agent do everything? So in this demo, [snorts] I'm giving the agent a prompt, and that prompt is also in the repo. I'm giving the agent a prompt that will turn those very first few lines, those five lines

**[23:35](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1415s)** into a a polished command line tool. It's not even Yeah, let me just show you. Right? So this is that's the prompt. UV arguments dash dash JSON, right? No color sigma sigma pipe, useful examples. It's uh yeah, no no no boilerplate for us anymore. It's um I don't really know how to feel about this, but I do have something I want to I want to ask you, and that is, should we actually still use Python,

**[24:24](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1464s)** right? If the agent takes took of so much, we could have I if if I would have add added like oh and build it in Rust or build it in Go, it would have just done that, right? Use all the best practices in one go not even five minutes of work. So because the command line, right, doesn't care in which language the tool has been written in. Yeah? UV run still needs UV on the machine. It's something that that Go uh uh shipped in 2012. Yeah? One artifact, no install. But you know oh wait, yeah. And another thing then to to consider is that Rust and Go are compiled languages, right? So it's it's much much better checked before it is run.

**[25:13](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1513s)** Yeah? Go and Rust provide good error messages that allow the agent to correct itself. And when it comes to Python, yeah [snorts] there are a whole there's a whole class of errors that only appear when you're actually running the code. Now so to be honest here because it's the answer is not as simple. Um it's not really compiled versus interpreted, right? It's it's how much uh you know how much of your program an agent can check without running it. And if you use, right, type checkers and and and and unit tests, then most of that loop that's actually in the ecosystem that you need. And it's that ecosystem that makes Python so valuable as well,

**[26:02](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1562s)** right? Polars, PyTorch, Um that's those are things that we shouldn't forget. That's the moat here of of using Python. And of course you still have to read the code, right? Um I mean for now. So it's certainly something to think about. Right? And and you could say okay the agent does all the boilerplate, all the boring stuff, and I as a programmer take care of the interface design and how it looks like the things that require taste. But you know, that's also we'll see how things go in the couple of months. Hey so

**[26:51](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1611s)** we started with five lines you know this this throwaway script and now we ended up with one executable that's that's a proper command line tool that you yourself want to use and also agents. None of these steps were hard but it's just that those were steps that we usually want to skip because they take time and they're not that exciting. So where does this bring us? You yourself, future you, you're a user but now your your agent is also a user. Yeah, thank you very much for listening. >> [applause]

**[27:43](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1663s)** >> Thank you for the Thank you for the talk, really nice talk. Does anybody have any questions? Yes, watch out for your heads. I don't >> I was wondering what happens to the installed dependencies if I have 10 tools and I need to install Polars in every in every one of those 10. Do I get somewhere 10 installations of Polars or >> No, I believe UV has a global cache that and then individual isolated environments will will symlink to that. >> Okay. >> I see some nodding so yeah, thank you. Yes. >> Thank you for very inspiring talk. I was

**[28:30](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1710s)** just wondering how to then now share those tools within your teammates. You know, the tool, tools are created and then like making them available for broader audience inside of our team or even maybe broader. Do you have any ideas on this or this those tools are only like from your perspective only for you and and your agent created? >> Yeah, so your question is about how do I share my tool with others, right? And you also said my my teammates, right? So a very, you know, valid solution is to put it in a in a GitHub repo, >> Mhm. >> right? And if you think it is useful for even more people, you know, then you can put it on PyPI. Yeah.

**[29:17](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1757s)** >> Yeah, yeah. Thanks. >> Uh yeah, thank you for your presentation. Very interesting concept topic like extending our agents and then making them better. You didn't touch on skills and I was wondering like do you like see how this interact and how would you alter this like if you wanted to work with like skills like >> I think yeah, what I usually do is I I put this either in a in a global claw that MD file so that every new project knows about the tool. There's also the option to building custom slash commands. Yeah.

**[30:07](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1807s)** I usually just use claw that MD. But there are different approaches to this. >> Yeah. Sure. Thank you. >> it's a matter of preference, I would say. Yeah. >> Okay. >> Thank you very much for this talk. Within the presentation, I think twice you said that we are reading the code for now and like we are the user for now. So what is your from the near future? What do you expect to it to happen within the couple months that you hint but didn't elaborate? >> Yeah. Yeah, so what are my expectations for the coming months? I honestly have no idea. When I first proposed this talk, I I I had a very different ideas of what I wanted to talk

**[30:56](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1856s)** about. It it things are changing so fast. Now, I I still believe that having a reproducible artifact is what that really matters, right? So that you can hold be be held accountable, that you can inspect, okay, what has actually been going on. Um but on the other hand, I've been building a a a tool myself in uh in Go for the past few weeks. Um it's on PyPI, but people don't even need to know it's it's in Go. And I haven't read a single line myself. It's it's things are changing very fast and I I just don't dare to make any predictions of of what is going to happen. Yeah.

**[31:49](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1909s)** >> And thanks for the very nice talk. Um you just said like uh I don't look at the code anymore. And when building the tools, you say, yeah, you can make the tool for the agent and the tool for the human. Uh no colors, not too much uh verbosity and boilerplate for your agent. But uh what I often encounter is when I make these kinds of tools uh or the agent uh pipes it to a tool that just prints out the last 10 lines, which is not a problem and which is good to manage a bit the the the amount of tokens consumed. But when something goes wrong uh yeah, you just printed out the last 10 lines. And like uh lately, very often I'm stopping the agent, re-running the

**[32:39](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=1959s)** command uh to actually see the full output, to see what's happening. Or when you runs tests and it's a long test suite and you say print out the last 20 lines, I'm getting anxious because like it's two minutes that I don't see what's happening and I don't trust it. >> Yeah. >> Did you Do you have the same thing and do you have a possible solution to >> Yeah, so you're running into the issue that an agent likes to to do too much, right? I think this is a quite common problem and so you're say Excuse me. You explicitly add at the example of okay, I have this tool and then the agent pipes it into tail to just get the last 10 lines or something.

**[33:29](https://www.youtube.com/watch?v=ZHYA-v4Vk2g&t=2009s)** I Yeah. Hmm. I wonder if you could specify in in your cloud.md file that it shouldn't do that, but yeah, it's it's it's always this cat and mouse game of you know, trying to to tame the agent of not doing too much. I don't I don't really have a good solution to this. >> Yes, thank you all for coming. One more applause for our speaker Jeroen. [applause] And I enjoyed the extra sessions on the agenda.
