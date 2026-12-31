---
id: lYi5NC9dVv0
title: "Optimizing Multimodal AI Pipelines at Scale | Boxin Jiang | SGLang Summit 2026"
slug: optimizing-multimodal-ai-pipelines-at-scale-boxin-jiang
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Boxin Jiang"]
channel: "LMSYS Org Official"
duration_min: 15
published_at: 2026-12-10T22:31:33Z
video_id: lYi5NC9dVv0
url: https://www.youtube.com/watch?v=lYi5NC9dVv0
youtube_url: https://www.youtube.com/watch?v=lYi5NC9dVv0
tags: []
topics: ["Data engineering & MLOps", "Inference, serving & GPU infra", "Multimodal, vision, speech & robotics"]
transcript: true
---

# Optimizing Multimodal AI Pipelines at Scale | Boxin Jiang | SGLang Summit 2026

**Boxin Jiang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `15 min`

[Watch the recording](https://www.youtube.com/watch?v=lYi5NC9dVv0) · [Conference site](https://www.lmsys.org/)

## Description

Extracting a field from one document is easy to test. Running the same extraction across an archive raises different questions. Boxin Jiang uses Snowflake Cortex AI Functions to show how model choice, the SQL query plan, and uneven document lengths affect both the bill and the time until the last worker finishes. A food-truck review dataset illustrates how the team tests whether a cheaper model meets the required quality bar.

Chapters
00:00 Multimodal document processing at Snowflake
01:02 One model call versus an enterprise workload
03:44 Calling models from SQL with Cortex AI Functions
07:06 Choosing a model for field extraction
10:02 Moving AI calls within the query plan
12:44 Handling long-tail workers and reusing work
13:06 What changed for customers

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,131 words · source: supa (en, exact timings)*

**[0:06](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=6s)** Um, thank you everyone. Uh, happy to be here. I'm Bochin, Cortex AI's um tech lead manager from Snowflake. So today, um we're going to be talking about something different from what you've been hearing for the past two days. We're talking about optimizing multimodal AI pipelines at scale here at Snowflake. And it's powered by Cortex AI functions. So before we start, I'm pretty sure a lot of them, a lot of you guys have been hearing about uh conversations and sessions about RL, post training, inference, GPU optimization, PDD, RSI for the entire two days. [gasps] But none of these keywords appear in my talk. So you may ask, why is Snowflake at an AI infrastructure conference here?

**[0:57](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=57s)** [gasps] Well, the answer is because most enterprise data is still untapped, and we're here to help. First, let's see some data. Every year, enterprise generates loads of data, and 90% of them are unstructured data. These are your unstructured logs, your image, audio, video, PDF files. And among all of these data generated, it ends up that 68 percentage of this data never got touched by any application or human ever again. They just sit in cold storage on cloud or on premise, and the size of these data every year are zettabyte level. So here at Snowflake, we believe the definition of AI infrastructure is not

**[1:46](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=106s)** only just how you do model hosting or how you do training, but also equally important is the AI data infrastructure. By this, we really wants to provide an easy way for enterprise to mobilize their raw multimodal data and make this data agent ready by going through the large scale batch data processing pipelines. So that downstream AI applications and agent can pick up. Interestingly, though we believe the opportunity size here is is vast. But if we look at Google search interest worldwide for the past one year, the keywords like batch inference, multimodal pipeline only gets that gets less than 1% of the interest

**[2:37](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=157s)** compared to AI agents. So this is a fairly unpopular topic yet, but AI pipeline are a critical unblocker for putting code enterprise data at work. If we take a look at this type of workload at, uh, the uh quadrant of inference workload, we are unlike these interactive agents where you often optimize for latency and the workload type is usually multi-turn and decode heavy; or async agents; or, um, the recently got very popular online scoring use case after the Jeff decision model launches, which are latency bound and usually single turn, preview heavy. We are none of this. We sit in the fourth quadrant where we are single turn

**[3:25](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=205s)** preview heavy workloads, but at the same time, there are millions and hundreds of millions of rows that needs to get processed on the recurring base. So throughput is also very important and equally important cost optimization. So now let's look at um the product surface we've built to provide the primitives for enterprise to build multimodal data processing pipelines. So Cortex AI, oh sorry, Cortex AI functions really is um a set of semantic operators we provide in Snowflake, um expanding the traditional uh well-known query language interface horizontally to multi-model data processing. So these map nicely to the very familiar

**[4:15](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=255s)** sequel query languages. For example, everyone knows where clause here, you can filter your data based on some structured field. Now with within Snowflake, you also have AI filter, which you can filter on your image and PDFs based on whether this image contains a cat, whether this video has two men arguing in the background. You can also have AI aggregate, for example, which maps nicely to your aggregation functions uh in group by clause, where you can easily do, please summarize uh the entire column of different archive papers and give me a key highlights and themes. Some people may ask that to power this new type of multimodal AI pipelines, why do I have to build these primitives

**[5:03](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=303s)** right next to the traditional data warehouse? Well, the key insight is that in enterprise world, this multimodal data rarely arrives alone. Most oftenly, it joins with structured business context. Um there are so many examples I can give here, but maybe just a quick example on healthcare industry. Many healthcare providers, they are looking in a way to um build an end-to-end pipeline where they can process the raw medical notes. These are your uh doctor's handwriting uh medical notes or like your X-ray images um or like your uh personal profile you upload by yourselves to their system. And um healthcare providers wants to wants to build a uh weekly patient after visit summary and

**[5:52](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=352s)** key insights and diagnose uh symptoms um for each patient. To power these pipelines, you you definitely need the capability to process multimodals, but at the same time, usually these providers, they have their structured data tables, um where contains the patient records and patient ID and you to join your multimodal data with the um to generate and maybe group by some patient ID for you to process the um to generate the final patient visit summary. Because of this, we believe one engine for both sequel and inference is very important, so we can co-optimize hybrid queries over structured data and unstructured data in the most effective way. So, throughout the past two years

**[6:41](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=401s)** building Cortex AI functions, we've arrived at a conclusion that there are five core dimensions that's necessary for production grade AI pipeline to succeed. Um for today's talk, we're only going to focus two dimensions. One is the cost quality effective um implementation, and the other one is compilation optimization. First, how would someone implement an efficient uh AI operator? The key insight here is that production use cases are highly heterogeneous. So, um coming back to the same medical notes processing use case, even for this same use case from different healthcare providers, their data complexity and modality might varies a lot. And the customer's requirement on cost

**[7:32](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=452s)** sensitivity and quality also varies a lot. So, from Snowflake, it's very hard for us to build a single set of pre-built operators that can satisfy everyone's need. This is why we arrived at the conclusion that we need agentic evolutionary optimization to generate the most effective AI operators for any given use case. There are a lot of popular agentic optimization algorithms on the market, just to name some, Jepa, Ada Evolve, Coco, uh Popo Evolve, or Open Evolve. So, all of them works in a um fashion where you start with a basic implementation of an executable. In our world, the executable is the function implementation which consists of the sequel function body, the natural

**[8:20](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=500s)** language prompt, and the model of choice. So, starting with the baseline, we'll have an agent or I'm call mutate the candidate to generate the next potentially better candidate. And we evaluate the candidate on both quality and cost to check if whether this is a better candidate. If so, we'll continue the loop and further optimize. If not, we'll discard and come back again. Um throughout agentic optimization, Snowflake also try to add our own value to the algorithm itself. And we published the Coco Evolve this year, which is a new evolutionary algorithm. Um and uh to name one uh unique contribution to the algorithm is that we change the agent mutator into Cortex

**[9:09](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=549s)** code, which is a coding agent from Snowflake that has the built-in harness um that works better to generate Snowflake native sequel. So, with Coco Evolve, we're able to generate higher like higher quality of um function implementation candidates, so making the agentic optimization look more efficient. So, this optimization works quite well and it's able to push each AI operator's implementations Pareto frontier higher. But to customer's point, once they have the Pareto frontier showed to them, they always have the choice at hand to decide where they want their implementation to be in. Maybe some customer prefers more cost sensitive uh Pareto frontier implementation. Some customer will be quality maxing and choose uh the best

**[9:58](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=598s)** quality implementation. Now coming to deep dive number two, competitor optimization. Here the competitor we'll be talking about is uh the query engine compiler. It's a different competitor from what majority of the talks in this summit will be focusing on. So, um on the high level, um the insight here is that we realize we need to teach the query optimizer that AI is expensive because AI workload is something database engines have never seen before. In the naive query plan generated by um database, this plan A is a normal plan. It tries to optimize for join cost because normally join is the most uh expensive operator in database system. However, if we slightly swap the order

**[10:48](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=648s)** of AI operators, we will be able to reduce the number of um calls the same query made from 110,000 queries, sorry, 110 [laughter] um calls down to 300 um calls. So this is roughly a 300X saving. A high level idea of the principles we follow is that [clears throat] we want the query optimizer to optimize for AI cost first. To optimize for AI cost, um let's take join operator as an example. We'll ask the query compiler to estimate how many number of rows does it um produce before and after the join. And we'll try to put AI operators in a place where the AI operator will operate

**[11:36](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=696s)** on the least amount of rows. That's the very high level idea. Um in reality, for different join types, if the join is highly selective like a inner join on an ID, you will produce less distinct rows after the join. So it makes more sense to put the operator on top of the join. Whereas in um joins that's um joining on very a lot of duplicated keys like many to many join or a cross join, it might be a better idea to push down the operator to below the join. That being said, um there's also more to uh the optimization in reality because uh compiler doesn't see the real data, sometimes it cannot tell for sure which position is better for the AI operator. In such cases, we always bias more towards the case where in the worst

**[12:26](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=746s)** case, if we made a wrong query plan decision, at most we're going to produce more duplicated rows. Whereas um the other case we try to avoid as much as possible is that in the worst case query plan, we execute on more unique like distinct rows. Uh the reason we prefer more duplicated rows over more distinct rows is that um in an end-to-end optimization system, we can have response caching sits right after the query execution engine to uh catch the duplicate row. So we kind of mitigate the bad negative impact caused by bad query plan. All right. So um let's zoom out a little bit and come back to the product itself. We've launched Cortex AI functions for

**[13:14](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=794s)** two years and uh there are many, many enterprise customers that's using these operators to power their multimodal AI pipeline in production with trillions of tokens being processed, billions of documents being processed. But as I said from the beginning of the talk, we're barely scratching the surface of the um entire world of code stored multimodal data that's just sitting there. All right, couple big takeaways. First of all, enterprise multimodal data is a huge untapped opportunity and we wish this gets more attention from the community over time. Secondly, AI pipelines belong next to the data warehouse. This is because multimodal data usually comes with rich structured data as well. So co-optimizing hybrid

**[14:04](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=844s)** queries efficiency is super important. And lastly, the semantic AI operators powering these AI pipelines are highly heterogeneous, which opens up a very interesting research direction for cost quality optimizations with agentic evolutionary research. All right. Um the team is working on other things uh that's interesting as well. Uh we're trying to make this AI pipeline self-evolving. We're always we're also trying to zoom out a bit and focus more on optimizing end-to-end business use case. Cool. Um last slide. If you find this talk interesting and want to read more, feel free to check out our engineering blog and also our papers. Uh if you if you get extra excited and decide to join us

**[14:52](https://www.youtube.com/watch?v=lYi5NC9dVv0&t=892s)** to build at the intersection of AI and database, we're also hiring on multiple levels uh across AI quality, database core, and AI infrastructure. Feel free to send me a message on LinkedIn or like catch me um after the talk in
