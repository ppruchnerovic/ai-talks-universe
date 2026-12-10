---
id: rS36lYuvXQ8
title: "Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI"
slug: your-agent-hates-your-cli-ayush-bhardwaj-allos-ai
conference: ai-engineer
conference_name: "AI Engineer"
category: "Practitioner AI conferences"
edition: "AI Engineer"
year: 2026
speakers: ["Ayush Bhardwaj"]
channel: "AI Engineer"
duration_min: 12
published_at: 2026-11-10T17:57:20Z
video_id: rS36lYuvXQ8
url: https://www.youtube.com/watch?v=rS36lYuvXQ8
youtube_url: https://www.youtube.com/watch?v=rS36lYuvXQ8
tags: ["AI Engineer", "AI Engineer Code Summit 2026", "CODE26", "Online Talks"]
topics: ["Agents & orchestration", "Evals, observability & reliability"]
transcript: true
---

# Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI

**Ayush Bhardwaj**

`AI Engineer` · `AI Engineer` · `2026` · `12 min`

`#AI Engineer` `#AI Engineer Code Summit 2026` `#CODE26` `#Online Talks`

[Watch the recording](https://www.youtube.com/watch?v=rS36lYuvXQ8) · [Conference site](https://www.ai.engineer/)

## Description

An agent can hide a failed test behind a successful shell pipeline. It can also trim away the error message and confidently report that everything worked. Ayush Bhardwaj examined roughly 20,000 tool calls from his own coding sessions and found a product roadmap in the commands agents wrote immediately afterward. Repeated uses of head, tail, grep and Python showed where tools returned too much information, exposed the wrong fields, or made the agent reconstruct the same query again. The examples come from his own traces and his chat history CLI, which lets agents retrieve context from earlier coding sessions.

The fixes are small and concrete: return the messages around a search match, offer compact search results, inspect several sessions in one call, and put a useful failure summary at the end of the output. But implementing a flag does little if the skill file still teaches the old interface. In Ayush's case study, agents kept passing a flag that did nothing until the instructions changed. He also explains how to turn recorded calls into replay tests, reserve examples for evaluation, and check whether better output actually improves answers and reduces turns. Smaller responses alone do not establish a faster or cheaper workflow. The useful feedback is already in the transcript: what the agent tried, what it discarded, and what it had to ask again.

Speaker info:
Ayush Bhardwaj, Allos AI
- https://ayushb.me/
- https://github.com/ay-bh/chat-history

Timestamps:
0:00 - The workarounds hiding in agent calls
1:37 - Auditing 20,000 calls and misleading exit codes
2:59 - The chat-history CLI case study
4:32 - Smaller slices, compact results and batch requests
6:33 - Skills and help text are the interface
7:36 - Turn transcripts into replay tests
9:19 - Agent mode and measuring useful outcomes
10:14 - Design the interface, then test against real traces

## Transcript

*2,034 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=0s)** Hi, I am Aush. I built a CLI that lets your agent reuse context from your past session across tools. While improving it, I realized why my agent secretly hated my CLI and what you can do about yours. Cloud Code wanted one setting from a docs page. So, it downloaded the whole page, grabbed it, and kept the result at 40 lines. Codex wanted to know how many dependencies were vulnerable. It asked the whole JSON report and kept the last 40 lines where this report puts the totals. Cursor ran a test suit, found one failure and kept the last 80 lines. All three cuts kept the information shown here. Each one coded in an assumption about where the answer sits in the output that can hide friction from the

**[0:47](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=47s)** people who build these tools. One pipe tells you very little. The same pipe written again and again can point to something your tool is missing. These are real calls from my own transcripts and the cloud code one was the agent reviewing this talk and it still couldn't help itself. Agents can work around friction without filing a bug report. They write a little program around your program. In June, Sanity, the content platform, wrote up their MCP server. More than 20,000 agents, about 3 million tool calls since launch and not a single bug report. So they shipped a give feedback tool. Once agent had somewhere to complain, they started expressing what's wrong. But you don't need a feedback tool to start. Feedback is already sitting somewhere in your transcripts.

**[1:37](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=97s)** I I extracted about 20,000 agent calls from my same transcripts. 14 CLI appear in that sample. Git, GitHub CLI, cargo, curl, npm, docker, and others. A quarter fed output into filters such as head, grab, tail, python, sort or wc. For read heavy commands, it's more than half. Git show and cargo test 62% each. Some harnesses pipe far less. Codeex for example lets the agent set an output limit on each call. And pipes don't only cut noise in batch without pipe fail. A pipe then returns the exit code of its last command. So let's say you pipe cargo test into head. It can report success even when the test failed. Here's one example on the screen. A compile error and a green dot.

**[2:27](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=147s)** The status was wrong but the agent could still read the error. A pipe can also cut the error itself which is worse. In a cloud code issue on GitHub, a user reported it a script through a reference error and exited with an error code. tail showed three harmless lines and Claude reported success. The error never reached the model. So my advice would be to fail loudly when a tool fails. Make the very last lines a short summary and a part to the full log. I learned all this while tinkering with a CLI I built. It's a small tool that lets coding agents search their own past sessions across cloud code, codeex, cursor. It ships with a skill so the agent can decide when and how to call it. Agents are the users that I'm

**[3:16](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=196s)** studying. My October audit recorded about thousand calls and that's my small case study. The method works on anything your agents calls. Just look at what they do right after the call. 80%. Four out of five times an agent opened an old session with my tool. The output went straight into crab sad head tail or Python. I call that the pipe text. A pipe keeps junk out of context and that's fine. The text is that the agent writing that same cut down command by hand every single time. It's small each time and it mostly works but each one is another guess about where the answer is. The fair objection comes from a hacker news thread about designing CLS for agent that I was reading. The command

**[4:04](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=244s)** says to leave it to the agents to choose how much output to reads. agent can pipe through grap or head perfectly well. Well, they can and for oneoff they should. I'm not against that. But across those everyday CLIs, I found 83% of pipes fell into the patterns seen at least 10 times. The same CLI subcomand and pipe tools. The arguments passed could differ, but the agent keep asking for the same things. I [snorts] understand the output they're cutting is probably big. I opened one long session with my tool two ways the whole thing 1.2 2 million characters and that's why the agent pipe just the part around the search match was about 3,000 characters. Harnesses do cap output but a size cap does not identify the

**[4:51](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=291s)** relevant messages. Selection flags on the other hand let the agent tell your tool which part it wants. So based on my experience and improvements I made to my own tool, I'll give you three examples. Read the left column as the bug reports. So starting with the first one filtering with RG and Z means let me pick the part I want. So read my command. So my read command view can now return just the part around a match only the matching messages or the last few with a size gap. Second example would be Python over JSON. So Python over JSON means give me fewer fields. So search got a compact mode one line per hit about six times smaller than JSON with the same results. Inspect command in chat history

**[5:39](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=339s)** summarizes a session. About the third of inspect calls came from agent looping over several sessions by hand. As you can see with the for loop that means let me ask several about several at once and now it's one call. As you can see my road map was in the commands around my command and I had to learn from that. Infraost the cloud cost tool wrote up the same discovery in May. Their agents were writing jQ and Python pipelines over JSON dumps. So they moved the filtering into the CLI and added a compact format and a skill to teach it. Plain claw with none of that got zero of six hard questions right in their testing and with it six of six and cost across the benchmark also fell 41%. On hacker news, the person who wrote that

**[6:26](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=386s)** post said that reading those agent logs felt like watching usability tests and I couldn't agree more. This part might sound trivial and obvious. Once it's in the CLI, teach your agent it's there with the skill file or the health flag, but the agents take the teaching literally. I made some changes that turned my deep flag into a no op. I left the skill telling the agents to use it to see what they do. Would they find out or not? 95 searches of out of 95 still passed it. After that, two sessions loaded a rewritten skill and that no longer told them to use it. None of the searches passed D flag and both tried new flags on their first read. So your skill.md, your help text, your error messages are the interface. That also means stale

**[7:14](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=434s)** dogs are bugs because your agent will keep following them. Once the new flags reached agents, nearly every search used compact output and nearly every reduced the new flags. Pipe breed fell from 82% to about a quarter. You can get real levels and test cases for your tool easily. If you use it every day, they are already in your transcripts. The commands agent really ran are the test cases and what agent did immediately next is a rough answer key. replay those commands through your old build and your new one. If you change a ranking, check that result uh the agent went on to use still comes out on the top or not. If you change an output format, check that nothing went

**[8:02](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=482s)** missing. If you change a default, see which commands now behave differently. And when an agent reader a call with different arguments, you have probably found a failing case. The answer key is only a rough guess at what the agent wanted. keep a few cases back and use those to score your fix. So after analyzing 20,000 invocation, if I were to start all over again, this is what I would build first. 55% of the measured pipelines used only head, tail, or set downstream that points to demand for smaller slices. So ship ranges and limits before anything fancy. A flag only helps if agents reach for it. GitHub CLI's list command have a limit flag. An agent used it 81% of the time. The counter example would be cargo for

**[8:51](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=531s)** cargo test quite mode prints a character per test instead of a line and still reports failures. Agent passed it on about one cargo run in 10 and pipped instead. So teach the flag. So teach the flag in your help test and your skill and make big outputs print less by default and say how to get more. for example, and with something like showing 20 of 300, add offset flag 20 for the next wage. One way to ship several of these at once is an agent mode. Your CLI notices an agent is calling it and prints differently. Agents like cloud code set an environment variable in their cell so your tool can spot them. Doug DB shipped one at a terminal. You get a nicely drawn table, but an agent gets a plain one that says how many rows were left

**[9:39](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=579s)** out and how to get them. A huge query stops early and says so. And errors come back as JSON because agents read them better. Is the same list as we have been just through and it cut the output model red by 59%. However, the tokens saved were nearly about.5% of all the tokens the model read. So cost and runtime didn't improve. If you remember, infra cost agent started getting answers right. Doug Dvs were already there. So measure turns and write answers, not just tokens. You might be thinking, I'll ask my agent to do all of this. They are not that good at this yet. At least not oneshotting it. The design is where it goes wrong. Ask an agent to build a tool for agent. It probably pictures a person

**[10:28](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=628s)** and then bolts the agent on. It copies most common patterns it has seen and most of those are poor. A study of official MCP servers found most just rep an existing API. Another check tool descriptions from real MCP servers and flagged issues in 97% of them. Docs have the same gap. Researchers at each Zurich tested context file written by agents. They didn't help tasks succeed cost more to run and did worse than files written by people. Agents are already good at other half of this talk. Give one transcript and a test it can run and it can find what's wrong and improve the tool. Sometimes past what people wrote by hand and tropic reported that on its own internal tools as well. So you decide what the tool should be and let

**[11:16](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=676s)** the agent check it against what really happened. You have seen the evidence for each of these. So, I won't read them. Take a moment to absorb these or screenshot. To find your own list, back up your transcripts first because clot code can delete inactive ones after 30 days. Then, search for them for a tool's name followed by a pipe and other similar patterns. If you sip ship an MCP server, look for agent calling your tool again straight away with different arguments. If you remember one thing from this talk, if you are building a tool for your agent, your agent transcript are the product analytics you probably aren't reading.

**[12:06](https://www.youtube.com/watch?v=rS36lYuvXQ8&t=726s)** The workaround is the bug report. So go read your transcripts and if you need any help doing that, check out chat history on cargo or GitHub. It can do this for you as well. Thank you.
