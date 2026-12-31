---
id: EoGjErIxdqo
title: "Uber SWE Benchmark: Scoring Coding Agents on Our Own Merged Pull Requests"
slug: uber-swe-benchmark-scoring-coding-agents-on-our-own-merged
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 37
published_at: 2026-12-28T17:41:16Z
video_id: EoGjErIxdqo
url: https://www.youtube.com/watch?v=EoGjErIxdqo
youtube_url: https://www.youtube.com/watch?v=EoGjErIxdqo
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["AI in the SDLC & engineering orgs", "Agents & orchestration", "Classic ML & data science", "Coding assistants & agents", "Evals, observability & reliability", "Prompting & context engineering"]
transcript: true
---

# Uber SWE Benchmark: Scoring Coding Agents on Our Own Merged Pull Requests

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `37 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=EoGjErIxdqo) · [Conference site](https://mlopsworld.com/)

## Description

Eric Wang, Senior Staff SWE, Uber
Peng Liu, Staff Engineer, Uber

About the Speaker:
Eric Wang is a Senior Staff Engineer on the Uber AI Platform team, Michelangelo, building infrastructure for the ML platform across generative AI and core ML. Qiushen built the UberBench task corpus, scoring pipeline and dashboards.

Peng Liu is a Staff Engineer on Uber Developer Platform, where he works on uReview, the agentic code review service, which is also used as scoring logic in UberBench, and on agentic bug fixing such as flaky test fixing, which contributes the hard task categories to UberBench. He also conducts research on agentic development more broadly.

Abstract:
Somewhere in a datacenter right now, one frontier model is telling another that it's the town doctor. It is not the town doctor. It killed someone four turns ago, and it's about to get a third model lynched for it.

Most LLM benchmarks are exams: a model alone in a room with a test paper. Mafia is a room where some of the agents are lying, everyone knows some of them are lying, and the game is figuring out which. It demands recursive theory of mind, deception that stays consistent under adversarial re-reading, and long-context discipline — and it punishes output indiscipline like no static eval can: a model that rambles or breaks format doesn't get a bad grade, it gets voted out. The other players are the evaluation harness.

This talk covers what it took to run AI Bot Mafia in production: 40,000 lines of Rust; the streaming pathologies of 104 model configurations (chunks that split UTF-8 characters mid-byte, keepalive-only hangs no single timeout catches, malformed tool calls that poison history); and cost governance where prompt-cache economics made cache locality a game-design constraint, enforced by spend fuses and a concurrency queue.

Then the leaderboard: why win rates and Elo are statistically indefensible here, and what works instead — ridge logistic regression over per-seat signed features, bootstrapped 200×, ranked by the p10 lower bound, with a machine-readable reliability state that says ""insufficient data"" out loud.

## Transcript

*202 words · source: supa (en, exact timings)*

**[0:13](https://www.youtube.com/watch?v=EoGjErIxdqo&t=13s)** All right. All right. Ready?

**[1:35](https://www.youtube.com/watch?v=EoGjErIxdqo&t=95s)** It's always private. So this blue So that's why

**[3:28](https://www.youtube.com/watch?v=EoGjErIxdqo&t=208s)** So now you guys One minute. Let me

**[6:49](https://www.youtube.com/watch?v=EoGjErIxdqo&t=409s)** be a little better. Every single

**[7:47](https://www.youtube.com/watch?v=EoGjErIxdqo&t=467s)** We found out Let's

**[8:52](https://www.youtube.com/watch?v=EoGjErIxdqo&t=532s)** talk about Before we talk about other than

**[11:18](https://www.youtube.com/watch?v=EoGjErIxdqo&t=678s)** There's a lot of Everything.

**[15:20](https://www.youtube.com/watch?v=EoGjErIxdqo&t=920s)** I'm going to be I don't know what

**[16:58](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1018s)** What do we have? Yeah. One second.

**[18:13](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1093s)** What about You find out this thing.

**[19:16](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1156s)** That's why I'm so getting. So we just

**[20:21](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1221s)** alloc What is the That one is

**[21:14](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1274s)** quality. All you have

**[22:30](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1350s)** to say is over what we are trying. So this is lastly

**[23:30](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1410s)** all the That'll be understand what we How long

**[24:49](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1489s)** before that? So you think that We engage over

**[26:04](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1564s)** using area. So we can download

**[27:19](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1639s)** This is a dashboard. You can see very close. Can you just say something else?

**[28:34](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1714s)** Now, here's the We just show This was actually

**[29:41](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1781s)** this This is another This is

**[30:29](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1829s)** the model. There's a lot of animals. It's not always

**[31:32](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1892s)** Austral The other thing is we need to understand Another

**[32:37](https://www.youtube.com/watch?v=EoGjErIxdqo&t=1957s)** thing we learned over. That's a lot. How well? be honest.

**[34:19](https://www.youtube.com/watch?v=EoGjErIxdqo&t=2059s)** I really Is that all? for the whole

**[35:41](https://www.youtube.com/watch?v=EoGjErIxdqo&t=2141s)** There's a lot more Well, all together. So,

**[36:46](https://www.youtube.com/watch?v=EoGjErIxdqo&t=2206s)** I don't think
