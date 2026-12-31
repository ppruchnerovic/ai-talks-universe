---
id: 4P4T9fvAsmA
title: "What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa"
slug: what-your-ai-doesn-t-know-the-latest-trends-in-agent
conference: ai-engineer
conference_name: "AI Engineer"
category: "Practitioner AI conferences"
edition: "AI Engineer"
year: 2026
speakers: ["Jeffrey Pinner"]
channel: "AI Engineer"
duration_min: 12
published_at: 2026-12-10T20:00:36Z
video_id: 4P4T9fvAsmA
url: https://www.youtube.com/watch?v=4P4T9fvAsmA
youtube_url: https://www.youtube.com/watch?v=4P4T9fvAsmA
tags: ["ai", "ai engineer", "ai engineering", "software development", "tech", "startups", "software architecture", "machine learning"]
topics: ["Agents & orchestration"]
transcript: true
---

# What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa

**Jeffrey Pinner**

`AI Engineer` · `AI Engineer` · `2026` · `12 min`

`#ai` `#ai engineer` `#ai engineering` `#software development` `#tech` `#startups` `#software architecture` `#machine learning`

[Watch the recording](https://www.youtube.com/watch?v=4P4T9fvAsmA) · [Conference site](https://www.ai.engineer/)

## Description

An agent can reason well and still lack the facts a task requires. Jeffrey Pinner explains why model memory needs a search layer, then uses Exa’s ATLAS benchmark to examine complete, current answers. He contrasts human keyword searches with constrained agent queries and shows how semantic retrieval, partnered data and concise cited excerpts can improve the information available to an agent.

Speaker info:
- https://www.linkedin.com/in/jeff-pinner/
- https://exa.ai/blog/atlas-benchmark

Timestamps:
0:00 - Search has a new customer
1:28 - Why model knowledge is not enough
3:31 - ATLAS and complete answers
5:26 - Why agents need more than keyword search
8:00 - Semantic retrieval and extended knowledge
9:38 - Extract answers instead of entire pages
10:31 - Measuring agent performance with ATLAS

## Transcript

*1,758 words · source: supa (en, exact timings)*

**[0:12](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=12s)** All right. Hello, everyone. My name is Jeff Pinner. I'm the CTO of Exa. Thank you guys for having us here. And we're going to talk a little bit today about things your agent doesn't know. So web search has been around now for about 30 years, long enough where at this point we're kind of used to it and we don't really question the status quo or how it could be different with agents. Over the last 18 months or so, search has picked up agents as sort of a new customer. They're searching on our behalf. And so at Exa, we specifically build web search as a knowledge layer for agents. We've gone from about 12 and 1/2 million requests a month two years ago to a little over 1.3 billion this past

**[0:59](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=59s)** October. So about 100x over two years. And it's not unique to Exa. If you talk, OpenAI just announced that ChatGPT handles about a fifth of Google search volumes, and agents in general make up just around half the volume of web traffic now. And so I think the natural question is why do agents need search at all? So let's start with trying to answer this before we talk about how we do search for agents. So frontier models can do a lot of tasks from parametric knowledge. But unfortunately for real world real world tasks, that simply isn't enough. Generally frontier models, no matter how capable they are, are always out of date. Model launches take

**[1:47](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=107s)** two to five months from training cutoff to launch. Then there's generally a few months after that before the next frontier model is released. And so taking that together, you're about four to eight months out of date with whatever the knowledge base is. And in the meantime, the world doesn't stop changing just because a model has moved from training to inference. Libraries launch, APIs change, prices change, new regulations appear, court rulings happen. Um, the world continues to go. And even if that weren't true, training data itself is actually just a small amount of knowledge that the model is trained on. The biggest models out there are trained on around 50 trillion tokens. The web itself is around 3,100 trillion.

**[2:37](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=157s)** And that includes the deep web behind things like login and apps. If you focus it down to just the web that is indexed, the thing that search engines can see, that's still about 510 trillion tokens, which means even if the world didn't continue to evolve after the model cutoff happened, you would still only be indexing a very small amount of the knowledge that's out there that that models have to go and find. And for the type of tasks we want models to do, we want agents to do, there is valuable work that happens that is based on outside knowledge, whether it's across coding, legal work, due diligence work. Generally, all these tasks require correct, complete knowledge across multiple sources.

**[3:26](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=206s)** And so this is what we're trying to the gap we're trying to close. Now, the first thing to do when we're trying to close any gap is to try to measure it. And so the first thing we do is create a benchmark called Atlas, which tries to test how well harnesses can leverage real-world knowledge. So we created the Atlas benchmark to try to test agents in these tasks. First, we require agents to find entities that match a condition. Then we require agents to enrich the knowledge with as much information as they can find. And finally, we score them against the golden answer key.

**[4:14](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=254s)** And we only count roses correct that correctly identify all aspects of what we're looking for. And so to succeed at Atlas, you need to be consistently right and not just have a decent hit rate for individual searches. So we're going to use this as a benchmark for how we measure agent performance when it comes to knowledge retrieval. And the first thing that we find is that model memory falls off with recency. When we test agents on Atlas, we see that model success rates fall off sharply as soon as they enter as soon as they encounter data that's not covered in the training set. The newer the fact is, the less the models know. And models require or I should say agents require

**[5:03](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=303s)** data to try to achieve these tasks. And so the first thing that we can see is that memory alone, parametric memory isn't sufficient. So when we run agents with just parametric memory without web search, they score around 9% on Atlas. And so we'll use this to try to understand quantitatively how web search improves performance. So the next natural question is why don't they just Google it? And the first reason is agents don't search like people. Generally, people type about three words into Google. Uh and that's up from about two words six years ago. Agents on the other hand search with more or less full sentences. The mean search on X is about 12 words. About 10% of queries on X are 17 words or higher.

**[5:53](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=353s)** And these words add constraints, versioning information, dates, places, all different types of conditions on the on the search that keyword ranking wasn't really designed to handle. And so we'll take a look at an example of that. So this is an actual query from Exa. It's a request for companies. It's a full sentence. It adds a bunch of constraints. And when you feed this into a keyword retrieval algorithm, what you really get is a handful of results that don't really answer what the query asks for. Uh the search didn't understand the query. The result, the third one is specifically in the US and the result asks for data outside the US. And so we're going to come back to this in a few minutes because the second thing I want to focus on is the fact that for a lot of

**[6:40](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=400s)** knowledge on the web, search just doesn't have access to it. Most of the valuable information isn't on the open web. Reported news, people data, financial data, research, they're all paywalled off. And so search engines that crawl the open internet don't ever see these pages. And then lastly, even when knowledge is on the open web and your agents can access it, there's a third problem which is efficiency. You know, if an agent makes 10 searches, reads five pages from that search, gets about 16K of raw HTML from each page, that's about 860,000 tokens just in processing results. And if you remember from the first slide, we serve about 1.3 billion requests a month. So that's a lot of tokens that are just churning to

**[7:28](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=448s)** extract information. And then finally, when you add keyword search and we look at what happens to our Atlas benchmark, the score definitely improves. It's added recent knowledge. But we've gone up to about 28% because most of the rows still come back with incomplete data or just wrong values. And so the challenge when we look at search is how do we actually provide the knowledge to agents that they actually require. So the first thing, I told you we'd come back to this query, is at least at Exa, the first thing we do to try to tackle this task is to extract meaning out of information as opposed to just syntactical matches or keyword matches. And so we look through pages, we

**[8:16](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=496s)** understand the intent of queries and here we give you results that specifically answer the intent with all of the conditionals attached. And so in order to do this we do what you would for a modern web crawler. We crawl the internet, we do a semantic extraction, we embed it in a vector space, we index it. When your query comes in we embed the query in the same vector space and we find the nearest matches. And this lets us move from syntactical understanding and keyword matching to a semantic understanding of the query in the web. And we do this at a volume of up to a million pages a second with a latency of about 3 minutes from crawl to index.

**[9:04](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=544s)** Now for the second problem we need to extend it just beyond the open web. And so here we have to extend what's on the public web with both proprietary data that's partnered and knowledge graph data that we extract and represent. And this way the agent can retrieve questions and answers that it needs to its questions without having to know where to look for them doing this behind a single API. And for the last challenge in order to support the volume of queries that agents make we can't simply point them to web pages. We have to extract the answers from the page and create a token dense representation for

**[9:54](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=594s)** agents to process. It's not sufficient to say the answer to this query lives on this web page. You could take for example this question of who won the Nobel Prize for lithium-ion batteries. If you just point to the Wikipedia page you'll get thousands of characters. The actual excerpt that matters for citation and grounding is about 500. So there's about 16 X more tokens when you have to process data directly from Google than when you can extract that data. And those extractions have to be semantically rich. You have to pick a segment of the text that answers the question and so the query matters. And so what does this actually get us? When we measure with Atlas again to ground ourselves, we seen that we've improved from about 9% on our closed book test to about 56%

**[10:44](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=644s)** when we do a semantic extraction over the internet and extended knowledge. So not only do we get about 5X higher of a score, excuse me, but we also reduce the cost by about 28% due to the token efficiency of the extraction. And so we start to demonstrate quantitatively that improving access to knowledge actually improves performance of the underlying agent. And so yeah, in general, I think the main takeaway that we've hopefully expressed is that while reasoning capabilities on our frontier models are relatively fixed, a lot of improvement can be done in agentic performance by extending the harness and giving it access to semantic meaning across the internet.

**[11:33](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=693s)** That's it. Thank you.
