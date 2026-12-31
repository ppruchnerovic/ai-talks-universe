---
id: smHFR1wz8CM
title: "Dan Dye - Engineering Context for SOC Agents | [un]prompted 2, 2026"
slug: dan-dye-engineering-context-for-soc-agents-un-prompted-2
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Dan Dye"]
channel: "unprompted"
duration_min: 13
published_at: 2026-11-25T09:41:59Z
video_id: smHFR1wz8CM
url: https://www.youtube.com/watch?v=smHFR1wz8CM
youtube_url: https://www.youtube.com/watch?v=smHFR1wz8CM
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# Dan Dye - Engineering Context for SOC Agents | [un]prompted 2, 2026

**Dan Dye**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `13 min`

[Watch the recording](https://www.youtube.com/watch?v=smHFR1wz8CM) · [Conference site](https://unpromptedcon.org/)

## Description

Dan Dye, Cloud Security AI Engineer, Google Cloud Security, [un]prompted 2, 2026 on: Engineering Context for SOC Agents: Lessons, Failures, and Open Questions.

## Transcript

*1,667 words · source: yt (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=smHFR1wz8CM&t=7s)** There are um a lot of sources of context for the agent harness. And I had initially planned to spend all of my time uh focusing on just this one bit uh because there are some developments in beyond vector data stores and RAG. Uh for example, uh we previously handled the RAG configuration ourselves and when defining the agent, but now the platforms uh let users mix and match with connectors. And just this month, your doc document corpus might now be a Google Drive folder filled with native markdown files and MCP tools that allow agents to do CRUD and even to comment on those files as docs.

**[0:58](https://www.youtube.com/watch?v=smHFR1wz8CM&t=58s)** And I'm still reeling from those changes. Uh and I've got some experiments in this 80k runbooks uh GitHub repo on this stuff. So what I had planned to demo and I'm just now distilling into this one slide of bullets. In just context into the knowledge graph, investigating agent uses that, ideally sites sources. And there's still plenty of interesting work uh to do in this area, like determining which artifacts in Security Operations Center are most useful for investigating agents. But while I've been working on that, new frontier models have been dropping every single week. Sometimes multiple per week. At least one time 4 hours apart from one

**[1:48](https://www.youtube.com/watch?v=smHFR1wz8CM&t=108s)** another. And these new models have staggering capabilities. So when I I want to also talk about adapting context to these new capabilities of these newest models. These are capabilities that are causing field medalists uh to break down in tears because their work in progress is now irrelevant. And I'm asking myself about my work in progress. Is today's context and skills for the Agentic SOC in tomorrow's pre-training and next year's model? How do we know when our skills are helping or hurting the analysis? We're hearing that when a new model drops, we should try deleting the system prompt to see if it's still needed. And

**[2:36](https://www.youtube.com/watch?v=smHFR1wz8CM&t=156s)** Anthropic says they deleted 80% of the system prompt. Now I had lovingly crafted my system prompts to align with personas and Security Operations Center. I was evangelizing this idea that the improved focus made the agents better at the work. And I spent months iterating on the idea in Agent Development Kit using multi-agent patterns for delegation and intercommunication between the agents. And I'm hearing that 6 months later, none of that is needed and the newest models don't need my system prompts at all. Okay, that is a bitter lesson. Maybe it is the bitter lesson, but the new capabilities are also exciting and uh the system prompt

**[3:24](https://www.youtube.com/watch?v=smHFR1wz8CM&t=204s)** is only one piece. I can now work on AB testing my skills to prove that they are adding value. And once I've got that evaluation system in place, I can even work on continuously evolving skills for improvements. So I'm going to evolve the skills in the harness. But Boris came for my skills and my agent's MD too. This advice to delete them and see what happens really doesn't seem very scientific. So we need a way to measure their effect. Um I was at this event last week and I learned a great deal, or a great framing. Uh, these guys uh called this skills ablation. And I had actually already stumbled into

**[4:13](https://www.youtube.com/watch?v=smHFR1wz8CM&t=253s)** um experimenting with this while working on uh a different eval. I was trying to quantify changes from known working multi-step workflows that had been defined in runbooks and uh I was migrating those to agent graph workflows. So I was mostly focused on uh token savings when converting graph workflows, but there was also progressive disclosure for skills and MCP tools. And as part of that, I did ablate the skills to get a baseline for the work. So I was already using LLM as judge uh with rubrics, so I have letter grades uh for each of these. And I should add that I was doing something here that was convenient uh but it bit me later. I had embedded the rubrics uh directly into

**[5:02](https://www.youtube.com/watch?v=smHFR1wz8CM&t=302s)** the skills and runbooks, and that had worked like magic a year ago uh when I was struggling to get the older LLMs to follow instructions in the runbooks, but it seriously contaminated uh my experiments. So those ablation experiments and token minning and some other findings are in the docs of the and the static site uh for this GitHub repo. So back in September, which is now ye olden times, these two frameworks for evolving skills uh were state-of-the-art. And I should add uh that they do a lot more than just prompts and skills. Uh this diff is a proof of life for evolving MCP tools

**[5:49](https://www.youtube.com/watch?v=smHFR1wz8CM&t=349s)** and definitions for the tools, and Jeppa worked really well for evolving improvements. And it also did an amazing job on my context engineering. I used Jeppa with Gemini 2.5 Pro as the reflection teacher and Evolved sock runbooks with Gemini 25 Flash as the model and agent development kit. And every metric looked like a massive breakthrough. loss dropped 99%, tokens fell 26%, latency dropped 21%. But when I test those changes in a different model or in a different harness, the improvements disappear. Evolving the harness totally works, but

**[6:38](https://www.youtube.com/watch?v=smHFR1wz8CM&t=398s)** it doesn't transfer. My changes are over fitting to my model and my harness. Now I had clearly made a profound discovery about over fitting to the harness. And after I made that profound discovery, these mind reading time travelers stole my discovery, went back in time and wrote a paper about this problem. They state evolved harnesses overfit the benchmark. So I gathered together some of the findings on the things that didn't transfer. For example, Jappa adds environment named placeholders and I also do that when I hand craft runbooks. I'm very fond of environment variable placeholders, but these don't transfer to a harbor container because they were

**[7:28](https://www.youtube.com/watch?v=smHFR1wz8CM&t=448s)** being literally interpreted by the CLI agent. There were also problems with if and Boolean blocks and adding mermaid sequence diagrams. That that was sad for me. I had been saying that those diagrams are both human and machine readable, but they did hurt in the harbor environment, so they were ablated. And I'm now back porting these best practices to older GitHub repos as shown here in this GitHub issue on the AI runbooks repo. And I'll share another repo in a minute that has this whole list of evolved back best practices in another slide. So in the modern era of October 2026 not old in times of September there have

**[8:16](https://www.youtube.com/watch?v=smHFR1wz8CM&t=496s)** been weekly drops of new approaches for this harness evolution. This harness two paper or harness squared paper is one of them and I tried it tried it out too and with the newest of the frontier models. In some cases those newest models confirmed the better lesson my my handcrafted pre-evolution skills were not only no longer contributing they were harmful. So that's a pretty low point to start from, but there was a hill to climb, and Harness Squared was able to pick the right direction and climb that hill and nearly saturate the evolution of this is the threat hunting runbook. I I also tried out these other two

**[9:06](https://www.youtube.com/watch?v=smHFR1wz8CM&t=546s)** frameworks, which were released two days apart this month: Ambient Quality Agent (or AQUA) and Regularized Recursive Self-Improvement, which is explicitly targeting that harness transfer problem, thus the "regularized" in the name. So October has been crazy. It it reminds me of that ironic blessing may live in interesting times. So here's my my current lineup and I want to use my remaining time to describe another facet on this skills transfer problem. We've talked about the lift from the frontier models but there's also this whole world of open weight models and my thesis was that the biggest of those

**[9:54](https://www.youtube.com/watch?v=smHFR1wz8CM&t=594s)** would act like six month old frontier models. So we have an opportunity to test and retest the same skills but same model or fewer parameters. And I made today made this public [clears throat] today, this repo for evaluating the Sacron books uh with Harbor on uh Google Cloud platform and with a menagerie of open weight models. For example, this is the Gemma 2 open weight model with 3, 9, or 27 billion parameters along with the required hardware and uh the cost per hour. And here are a bunch of sizes and flavors of Gemma 3 and Gemma 4. And the GitHub repo uh

**[10:43](https://www.youtube.com/watch?v=smHFR1wz8CM&t=643s)** notes which GPUs I need to run the evals and has some helper utilities for creation, evaluation, and then teardown. Uh I didn't completely trust that uh that teardown though. So I'm also sharing this other repo that detects idle GPUs on Google Cloud and it uses cloud audit logs, uh Pub Sub, and an agent that only has tools for these specific tasks. Uh that that agent is it's overkill uh for this, but I'm working on extending this uh for other things like tool call infinite loops and so I can remove hard limits, for example, that um runaway sessions. And here is a herd of llamas. And here are some succulent Chinese

**[11:33](https://www.youtube.com/watch?v=smHFR1wz8CM&t=693s)** models. And here the closed weight Gemini 35 Flashlight, which is not an open weight model, but it does uh set the baseline uh for the leaderboard as it nearly saturates these evaluations. And it's interesting to see how model revision and parameter size and effective size drive performance in both score and also in tokens per second. So the tools for deploying and benchmarking are in this repo which again made public And that this repo also has a static site with a bunch of write-ups on the things that I have discussed here today.

**[12:22](https://www.youtube.com/watch?v=smHFR1wz8CM&t=742s)** Uh for example, the best practices that I mentioned earlier um that helped to regularize skills across multiple harnesses, models, and model sizes. That is it for me. Thank you.
