---
id: bb8vPlPJ4og
title: "Giampaolo Casolla, Steven Mi - From Query to Discovery: An AI Agent for Search"
slug: giampaolo-casolla-steven-mi-from-query-to-discovery-an-ai
conference: pydata
conference_name: "PyData"
category: "Practitioner AI conferences"
edition: "PyData"
year: 2026
speakers: ["Giampaolo Casolla"]
channel: "PyData"
duration_min: 40
published_at: 2026-11-20T16:48:29Z
video_id: bb8vPlPJ4og
url: https://www.youtube.com/watch?v=bb8vPlPJ4og
youtube_url: https://www.youtube.com/watch?v=bb8vPlPJ4og
tags: ["Python", "Tutorial", "Education", "NumFOCUS", "PyData", "Opensource", "learn", "software", "python 3", "Julia", "coding", "learn to code", "how to program", "scientific programming"]
topics: ["Agents & orchestration", "Classic ML & data science", "Evals, observability & reliability", "Inference, serving & GPU infra", "RAG, retrieval & knowledge"]
transcript: true
---

# Giampaolo Casolla, Steven Mi - From Query to Discovery: An AI Agent for Search

**Giampaolo Casolla**

`PyData` · `PyData` · `2026` · `40 min`

`#Python` `#Tutorial` `#Education` `#NumFOCUS` `#PyData` `#Opensource` `#learn` `#software` `#python 3` `#Julia` `#coding` `#learn to code` `#how to program` `#scientific programming`

[Watch the recording](https://www.youtube.com/watch?v=bb8vPlPJ4og) · [Conference site](https://pydata.org/)

## Description

This talk presents battle-tested patterns from building and shipping an LLM-powered discovery system to production. The focus is on three practical problems every team faces when moving LLM features from prototype to production: managing latency and cost at scale, building evaluation infrastructure you can trust, and designing for graceful failure.

**Target audience**: ML/AI Engineers and Data Scientists shipping LLM-powered features to production. Intermediate level, familiarity with LLMs and Python assumed.

**Prior knowledge**: Basic understanding of LLM APIs, Python, and pytest.

**Key takeaways**:
- How to implement a dual-LLM tier strategy to balance cost, latency, and quality
- A deterministic evaluation approach (pass@k with pytest) that avoids LLM-as-judge flakiness
- Production hardening patterns: scope gating, graceful degradation, every stage optional

**Outline (30 min)**:

1. The problem: why natural language breaks traditional search (3 min)
- Live example: "sunset tours in Barcelona for a couple under 50 euros"
- Why keyword/semantic search can't handle filters, preferences, exclusions, and serendipity
- What's missing: reasoning, orchestration, conversational context

2. Architecture overview (5 min)
- Multi-stage LangGraph pipeline: ContextResolver, Interpreter, Parallel Retrieval, NanoFilter, Grading, Synthesizer
- Intent interpretation: concrete example of parsing natural language into structured intent
- Routing logic: SIMPLE/DEEP/FILTERED paths based on query complexity

3. Dual-LLM tier strategy (5 min)
- The problem: one model doesn't fit all stages
- Tier mapping: which model for which stage and why
- Results: 60% latency reduction, 4x cost savings, nano-tier recall 0.9 / precision 0.7

4. Production hardening (3 min)
- Scope gating: reject non-travel queries early
- Graceful degradation: partial results are better than no results
- Every stage is optional: the pipeline adapts when components fail

5. Evaluation infrastructure (10 min)
- Why not LLM-as-judge: non-deterministic evals in CI produce flaky tests, flaky tests kill trust
- pass@k approach: run each test case k=3 times via pytest-rerunfailures, pass if any succeeds
- 816 tests, 21 custom metrics, 4 datasets, 32 parallel workers, 0 LLM-as-judge calls in CI
- Real regression story: date inference change broke text extraction, caught before shipping

6. Key lessons and Q&A (4 min)
- Right model per stage, deterministic evals over LLM-as-judge, graceful degradation by design, invest in eval infrastructure early.

www.pydata.org

PyData is an educational program of NumFOCUS, a 501(c)3 non-profit organization in the United States. PyData provides a forum for the international community of users and developers of data analysis tools to share ideas and learn from each other. The global PyData network promotes discussion of best practices, new approaches, and emerging technologies for data management, processing, analytics, and visualization. PyData communities approach data science using many languages, including (but not limited to) Python, Julia, and R.

PyData conferences aim to be accessible and community-driven, with novice to advanced level presentations. PyData tutorials and talks bring attendees the latest project features along with cutting-edge use cases.

00:00 Welcome!
00:10 Help us add time stamps or captions to this video! See the description for details.

Want to help add timestamps to our YouTube videos to help with discoverability? Find out more here: https://github.com/numfocus/YouTubeVideoTimestamps

## Transcript

*4,359 words · source: supa (en, exact timings)*

**[7:32](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=452s)** Yeah, you have to pay those. >> Yeah. >> Do you want to cut like this? Test test. All right, all if you could please all have a seat. All right, perfect.

**[8:25](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=505s)** So, have you ever had the experience of traveling to another city or to another destination and always arguing with whoever you were there with? You didn't know what restaurant to go to. You didn't know what to do and what was fun. Well, Steven and Jean Paulo travel a lot together and they end up being in arguments quite frequently there. So what they did professionally, they turned this into a product and they have solved it for themselves. And that's what they're all going to tell you about how they've used an AI agent to really make sure that you can find really great things to do in the destinations that you travel to. So please could I have a warm applause for Steven and Jean Paulao. [applause] Hello everyone. A quick show of hands.

**[9:16](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=556s)** who has shipped something in production with an LLM in it. Okay, now keep your hands up if this behaved exactly in production as it was behaving when you were developing it. Okay. Yes, that's when we're going to talk today. This distance between it works in my prompt and survives production. This is our story of how we build our AI discovery agents at getter guide. The agenda for today we will cover the problem. So why standard search was not working enough. Then the architecture of our discovery agent. Then the evaluation framework about how we were able to ship

**[10:06](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=606s)** things with confidence and then the conclusion to wrap up with the key takeaways. Quick intros. I'm John Paulo, senior data scientist at Get Your Guide. Over the past years, I built and shipped AI in our products with smart filters, itinerary builder, rack system, AI classifications. And before that, I was working at Amazon for production ML. Hi everyone, I'm Steven, senior MLS engineer at Get Your Guide. Have been with the company since 4 and a half years. Built many of the core ML systems within our user acquisition, growth, and supply domain. In the last years, I've been mostly focusing on building the AI platform that enables our engineering team to build high quality AI systems. For this project, I focus whether the

**[10:54](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=654s)** discovery agent is giving the right answer. And I try to make sure that it's kind of like fast, cheap, and we don't need to wake up at 3:00 a.m. in the morning. >> So, we kind of disagree a lot >> in a productive way. So we work at Get Your Guide, the marketplace for travel experiences. For example, if you were going to do a paella cooking class in Valencia or a glacer hike in Iceland or a quote bike tour in the desert, those are the type of experiences that we provide. To give you some context on the numbers, we are more than a,000 employees, more than 400 in engineering, more than 200,000 uh experiences from more than 50,000 experienced creators in more than 18,000 cities.

**[11:42](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=702s)** So why building an agent at all? The search landscape was shifting shifting under our feet. In 2025, uh, Chachibd opened submission in their chat from app developers. So, everyone could put their products inside the chat experience and this started to feel like all over the place where we started to see multiple headlines talking about the same topics. For example, from skift share of travelers who say they use chachi or similar tour extensively for trip planning rose 124% year-over-year. Or for example, will agentic turn online travel agencies into passive order takers? Or even from techrunch, Google is expanding AI shopping with

**[12:29](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=749s)** conversational search and agentic checkout. So what we wanted to do is how we started as a team with act spirit and the two of us where we wanted to build something that works and with a simple like idea behind >> and also to my defense the water gun here was for low testing. >> So the goal was simple in a discovery agent that will work inside the chat experience. So this is the experience that we have at the end in the chach app and I will show you this is the end product how it works. The travelers target get your guide and explain what is looking for in natural language. This triggers our agent that we start to look for the activities. It

**[13:19](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=799s)** kind of looks simple but in the background is like looking for understanding your intent. Search over thousand of experiences, ranking the right ones, stay fast, consistent, cost efficient and finding the right activities at the right time and being able to change model and prompt without breaking things in production. Now we will go through Steven's part where we will talk about the problem, what we needed to solve and how we solved it. Thanks John Paulo. So I would like to start my part with a simple prompt that a user would type in chachi. So I'm heading to Tenneref next week with a with my wife and two kids. We want to see the volcano but avoid the cable car. Any guided hikes or ways to explore the

**[14:08](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=848s)** nature around but suitable for kids. So in this prompt we have quite a lot of information already. We have so-called filter and constraints. So where they are going, when they're going and who they're going with. We have so-called preferences and wishes. So they want to see the guano and ideally something that is familyfriendly, kids friendly. Next, we also have some kind of exclusion. So anything that has to do with cable car is something that they don't want to do. And lastly, they are actually inviting us for some recommendations. They are not sure what exactly they want to do, but they want to do something related to guided hikes or enjoying the nature. And so this is kind of the prompts that you will get in conversation AI. So you will get a very the user intent and you

**[14:58](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=898s)** need to understand that intent and only give them two to three relevant highly relevant activities that the traveler really wants to do. So we really need to focus on relevance here. And so one way of solving it especially in this ch context is kind of like this wpper away where hey you have your internal APIs let's expose them as kind of like um tools or MCP to chipt and lett do all of the orchestration syncing and so on and this is quite fast and simple you can do this um quite easily but then when you start to think about what happens afterwards you have so soal like data leakage potential because in order to make this app really great you need to kind exposed maybe some internal data that to in order for CHBT to make the good recommendations

**[15:48](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=948s)** at the same time you're handling over basically this agentic loop or the two calling to charge so it might also lead to slow and many two calls and in the end we don't have any control and so for us what we decided is to be more strategic about it so let's expose kind of like sub agents or skills to ch in for agents that have in our case the search and discovery logic inside it. And this way we can actually use our travel experience and really refine the relevance and as well improve the latency in order to have a much much better user experience. Lastly, all of this work is for us to gather some initial learnings in aentic discovery and ideally we want to be able to experiment with this also in our product.

**[16:36](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=996s)** So in short, what of what are our goals for our discovery agents? Well, the discovery agent should be able to search with natural languages. We should be able to have much much more deeper search than ever before. We want to be able to capture the nuances and preferences of our customers. At the same time, this should all happen under 10 to 15 seconds at a reasonable cost. And finally, we want to keep our secret source secret. Given these scores um how did we do this? So our discovery agent is essentially kind of like a workflow. So it starts with the intent in memory where we essentially get the user query and all of the relevant um historically chat messages and try to understand what does the traveler really want to do. Afterwards, we put it into our planner

**[17:23](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1043s)** model that essentially decides on the kind of like filters and queries that we want to do in our downstream services. Then we have a kind of like a traditional retrieval and relevance step where we essentially decide based on the planners information, hey, what are the relevant activities that are relevant for our traveler? And finally, we have a drafter. This one is essentially just to generate a short user message to explain to the traveler hey these are the activities want to do and kind of also convince him and give a summarization. This looks quite abstract. So let's also look on a example to see how this works under the hood. So we have a user that's asking I'm visiting to Berlin and would love a food

**[18:12](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1092s)** tour in the afternoon. So it should include a stop at a local market. Keep it under 50 per person. what's available and ideally we have some kind of like memory. So we have historical chat messages from that user or within the same session. We take that and our intent essentially rewrites that into a very small and compressed query that removes all of the noise and only keeps the most relevant content in it. So in this case Berlin food that includes a stop at the local market under 50 in the afternoon. Next step is the planner. So there we take that query and structure it for retriever. So it's kind of like an entity um extraction and in our case we have in this query a destination entity budget time and keywords. Now this might sounds quite easy but

**[19:00](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1140s)** then you have quite a vague query such as next week or somewhere around October. So you really need to think about different edge cases. In our case we actually extract up to two uh 20 different entities. Now that we have our structured keyword, we use our more traditional hybrid search plus ranking. So here we do our hybrid search which is BM25 and semantic search to get semantically relevant activities. These semantically relevant activities we put in through our deep learning ranking model that t that takes that and reranks them based on performance and also additional personalized features such as what the visitor clicked or what he booked. And this will give us up to 20 relevant candidate activities. Now that we have 20 candidates, we go to

**[19:50](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1190s)** our final relevance step. So here we look at each of the 20 activities, pass them through our LM and say, is this really relevant for what the user is asking? And you might get something very simple, which is dinner at the dark, which is quite obvious. It is relevant for food, but it's not really something related to a local market. and you have something like a icebar entrance with complimentary drink. But then we have this quite tricky example which is downtown food tour with eight local tasting. And here I would like to ask the audience, do you think this is relevant for our user that's asking for a food tour with um a local stop in the market? Great. So um I see some people not raising their hands but most of you are uh right so it's not really relevant.

**[20:40](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1240s)** And this is something that you can see by looking at description. So the food description is actually talking about Duna, kebab, local beer, local brewery, and German beer. So this is more about a food tour that is walking around top food spots in Berlin. The next example is best street food tour with a local guides. And this is something that we keep and has a high relevancy score. This is something that the AI found not because in the food food description because here it mostly says something about market. So you could actually just pass it and the key to this was actually our itinary. So this is something that we ask our suppliers to provide and we can see here this markt which is a local food market. Great. So now that see we have seen the

**[21:28](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1288s)** heavy path we have a lot of LM calls and kind of is slowed to some degree how do we make it fast resilient and within budget and here I don't think there's a lot of magic going on in order to optimize the latency we essentially do a fan out API call so we have hard cut offs to just paralyze all of the APIs that we have which comes also kind of to this design philosophy for us to design for failure. So we have the core components which is intent and retrieval and everything else besides that is optional and if for example some of the relevance API calls fail then we have still a fallback and so for us a partial results be no results. Lastly tailor the AI based on

**[22:16](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1336s)** complexity. So initially when we were working on this project we had these quite we used the biggest LMS and used the full workflow for all queries. But if you look at this example for Berlin food tours that include a stop at the local market, it kind of makes sense because you need to look at all of the content. But then we will also have kind of like these medium complex queries which are food tours in Berlin under 50 in the afternoon where you can already retrieve the relevancy based on high level descriptions and high level detail. This what we call a nano filter where we also use a much smaller LM. Lastly, we also have very simple queries such as a location lookup which is Berlin where we don't use any LM at all. And this is quite beneficial because here we are using the most of the

**[23:05](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1385s)** performance on the queries where it really matters. Great. So we have seen essentially how we built a discovery agent, how we made it fast and so on. All of these optimizations were only possible because of our evaluation infrastructure and that's why I'm handing over to John Paulo to talk about. >> So now we will go through how we were able to ship changes with confidence. So let's start like when whenever you have a LLM project that you start like they look usually quite simple like you have a prompt you have some examples you have an idea and you say okay let me try this prompt with those example then you try it the first one pass second one also and also the third one so it kind of like okay I think it's it could work let

**[23:53](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1433s)** me add some more examples and then let's see how it works so we make the com the problem a little bit more complex to cover some edge cases Then you add also the examples. You see the first three that you had before still pass. The new one that you added also pass. So you get really confident say okay this project can work will work and we can move it forward. Then you say okay now we need to cover more edge cases that we found. Then you add even other examples. You make the prompt more complicated and still like four over five than before still pass. So pretty good. The new one as you expected there are covering more edge cases. So you expect that all of them don't pass. So it's kind of fine. Then you say, "Okay, now we need to start to cover those ones. How can we do it?" Then you make another prompt, even more complicated, more example, more context, more edge

**[24:40](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1480s)** cases. And now you start to notice that yes, the new one that you added are covered because they're passing. But the one that you had before that they don't pass anymore. And now you are in this situation where you don't know what to change because you don't know what happened. And everything could be the reason like is it because the new example that you added don't work or the prompt that you created is too complex is not covering the right things or just the model is not able to provide like what you are thinking to do. So in our use case as we saw we have a workflow with different failure modes like the intented can have the wrong scope or lose context or the planner can have missed constraints or wrong routing to the different models then the retrieval or can keep noise or drop relevant items. The relevance can have

**[25:30](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1530s)** the good match that are score too low and everything can fail at the same time when you change the prompt and you don't know what to do. So that's what we are used in our development testdriven development for AI system and that's how we started. You have a data set with some example where is defined input and expected output. Then you have your agent where you change your prompt and you run it through the whole data sets or parts of it and then you evaluate how many test cases are successful, how many not. you get some numbers and then you repeat until performance pass the bar that you want to put for your agent. Let's see some concrete uh golden data set examples that we had. For example, for the planner, the exact match, you have a query with different parts of it

**[26:19](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1579s)** and you just want to match expected fields with some parts of the query. It's like destination, this case Rome, the date, the one that you expect, time window, etc. or explicit null checks where you have a query and you want to find the false negatives where you want to actually see that the model is not outputting things that you don't want for example in this case things to do in Paris as keywords I want nothing I don't want that the LLM says yes museums or tours or other things no I want nothing then routting flags where we want to make sure that the planner routts to the right LLM based on the complexity because some query can look less complex than others so we want to make that the planner really understand to which one to route or overlap scores. We said that there is some memory and we want to make sure

**[27:07](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1627s)** that over conversations the agent is able to understand the context also from the previous messages. So in this case you have multiple queries and we want to make sure that the resolved one also consider the one that you had before or simple keep or drop. You have the query, you have some expected fields that are some activities, example activities and which one do you think should be really kept and which one should really dropped. That's our kundra approach. We have the data set with like some rows with LLM nodes, the one that we said the different queries or scenarios and the expected output for each of the queries. And this is all made like manual. You need to do it by yourself when you do this like workflow and everything. What we do is that we trigger with our commit with the evil written like

**[27:54](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1674s)** parenthesis and evil. It will trigger this evaluation that we decide and then we get if it's failing or not and then we get also a report in our PR where all the metrics which one is passing which one not with different categories. So you also see which part of the metrics are not working well and which one you should focus on. And we use also the passet K approach. So you run test k times and needs to at least one needs to succeed to be able to test to pass. In our cases we use we selected k equals three. Uh so you run the first one if it fails you run the second times. If it pass then you stop and you consider this test as a pass. The reason is because as we know llm outputs can vary. So a valid response can happen also after the first time that fails. And we want to have a little

**[28:42](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1722s)** bit more stable CI. So more deterministic type of metrics. So why everything of this evaluation matters? So in our case we have 816 total test cases and we did more than 150 prompt prompt changes to get to the final results and we had zero regression incidents that are caused by code changes. Uh one example we had this query where show me tours in Rome and we expect that the date from and day two is null there is no date but given that we are adding some context in the prompt like the date that today every time we pass this information sometimes the LLM was saying as date from as today and date to null but this is wrong because we don't want

**[29:29](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1769s)** this to have in our filtering they're not mentioning any date so that's like looks like a five minutes fix even less like you just put in the prompt hey if no date is specified do not use today's date as the default and it's simple like here then Rome start to work this the example that we had the problem is we started to do it and we saw that other test cases with temporary times started to fail and this one like we fixed one thing but then we broke other ones and the takeaway is that without this evaluation framework probably we would not have checked and found those examples. We would just have passed because we had some examples that were working other ones not and then we would say yes it it kind of worked for my case then let's push it.

**[30:20](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1820s)** So let's go to the conclusion let's wrap up with key takeaways. So first of all, evil infrastructure as early as possible because investment pays off the first time it catches a regression and you never know when this will happen if you don't have it. Then deterministic evils. Try to use as many deterministic evils as possible over LLM as a judge to have more reliable CI. Of course, sometimes it's not possible, but if you can start always with those ones, then dual LM tiers. As we said, use the right model for each stage. Uh in general during development, we suggest to use the most complex one that you have so that you can see what are kind of like the border of possibility of of the model. You have the right evils and

**[31:07](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1867s)** then you start to reduce complexity of the models to see if the bar of your evils stays the same when you use a cheaper one. And then graceful degradation. Try to make as many stages optional because for our case for example partial results beats no results. Of course this is not general for everything but if you like focus on this usually it helps also the results from a customer or visitor point of view and let's go to the Q&A. Thank you everyone. >> Yeah. Hi um thanks a lot for the talk. I have a quick question about the evaluation. So you mentioned 816 examples and then you were you said 150 prompts uh or

**[31:57](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1917s)** something like that. So you were like evaluating on them. Did you how do you feel about overfitting in a sense like did you keep some of those 816 that you never because the risk is exactly the example you showed at the end. So like you could really fit them properly to the 18 and 816 but if you showed it to 100 then then it does something completely wrong like in a in a worse way. >> Yes. >> So that's a good point. Uh we actually had all of the tests run at the same time. So we kind of had this situation where like in general when we saw some examples we saw where the LLMs were was failing and then we were adding those example every time in our evil test cases. So we were not splitting things

**[32:46](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=1966s)** between uh like training set and valuation set. We just had everything together and the 115 prompt changes were not part of the eval were all the changes that we did over time. So they were not stored prompts. the store things were just the 816 uh test cases. >> Uh due to time we can have one last question and then you can c catch the speakers later. Um so >> yeah thanks for the interesting talk. I was wondering if you could share a little bit on your EVO infrastructure. How do you trigger it or Yeah. >> Yeah. We Yeah. So essentially all of our infrastructure lives on uh brain trust which is a tool. So we put that our traces of our agent and then we also from there s create a data sets and

**[33:35](https://www.youtube.com/watch?v=bb8vPlPJ4og&t=2015s)** trigger those um download those during our CI to run our emails. [applause] >> Thank you.
