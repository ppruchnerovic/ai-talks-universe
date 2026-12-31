---
id: Hj4eX9FdjHM
title: "Architecting video search at trillion scale with Amazon S3 Vectors"
slug: architecting-video-search-at-trillion-scale-with-amazon-s3
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 17
published_at: 2026-12-14T12:48:21Z
video_id: Hj4eX9FdjHM
url: https://www.youtube.com/watch?v=Hj4eX9FdjHM
youtube_url: https://www.youtube.com/watch?v=Hj4eX9FdjHM
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "amazon s3", "efim dimenstein", "ran pergamin", "re:invent 2026", "stg365", "storage"]
topics: ["Evals, observability & reliability", "Inference, serving & GPU infra", "RAG, retrieval & knowledge"]
transcript: true
---

# Architecting video search at trillion scale with Amazon S3 Vectors

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `17 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#amazon s3` `#efim dimenstein` `#ran pergamin` `#re:invent 2026` `#stg365` `#storage`

[Watch the recording](https://www.youtube.com/watch?v=Hj4eX9FdjHM) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Storing and querying 1.5 trillion vectors demands rethinking traditional vector database architecture. Join this talk to learn how Bright Data built its video search retrieval layer on Amazon S3 Vectors, covering index partitioning across massive collections, embedding storage layout for sub-second nearest-neighbor queries, and cost/latency trade-offs versus dedicated vector databases at this scale. Bright Data walks through its approach to sharding, metadata filtering, and query routing, with benchmarks comparing throughput and cost per million queries. You'll leave with concrete architectural patterns for evaluating S3 Vectors in large-scale search, RAG, or embedding retrieval systems.

## Transcript

*2,097 words · source: supa (en, exact timings)*

**[0:02](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=2s)** Hi, good afternoon, everybody, and welcome to this session, and we're going to talk to you today on what it takes to build a trillion vector storage of a database. So, I want to kick this off by kind of giving you the scope of what we're going to talk about today. We're going to talk to you a little bit about knowledge and what knowledge means. then a little bit on vector embeddings for those of you may not be familiar and then FVM from Bright Data is gonna walk you through how Bright Data build an amazing trillion scale vector database. So let's talk about knowledge that powers the

**[0:55](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=55s)** agentic AI, right? A lot of industries have data. The data itself is not knowledge, right? In order to create knowledge you need data and you need some context because you want to make sure that you can reason on top of it, right? That's what creates knowledge. Now in order to do that you need somehow in computer science to represent context and vectors is the language of AI, it's the language of context and vector embeddings as they're called, they're essentially a mathematical representation of a piece of data

**[1:46](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=106s)** so you take a piece of sound, you take some text, you take an image, you push it through a box which is an embedding model and from the other side you get a mathematical array of numbers that represents that piece of data in a multi-dimensional space. Now we take all those pieces, we pass them through that model and then we can start finding relationships among them in distance or angles. Now in order to store this kind of data on a massive scale and make it cost effective, you need a system that can handle this amount of data. And this is exactly why we in the S3 developed

**[2:39](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=159s)** S3 vectors because we realize that customers want to store vectors at scale of billions hundreds of billions of trillions but at the same time they won't be a cost effectiveness the durability the availability of S3 so S3 vectors provides you as good as 100 millisecond for the best hits, two billion vectors per index and we support tens of thousands of indexes and we can ingest vectors at a thousands rates per second. Now normally when you build a pipeline to create such vector embeddings you take your organization or the

**[3:32](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=212s)** data you have, you'll start slicing it to the pieces you believe would be the representation you want. You'll run those through the embedding models and you install the representation in the vector database where you can actually do the similarity search and find those relationships in your data through that mathematical representation. We AWS also use S3 vectors internally to power other services you might be using. If it's bedrock or AI application it also has the power to be used in open search if you want that cost

**[4:23](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=263s)** -effectiveness and our own embedding models. But to really know what it's like to build a trillion scale vector store, I'm really excited to invite Efim, who is the CTO of Bright Data, to tell you how they build it. Hi guys. Wow, it's loud. As Ron mentioned, we decided to build a product, but first two words about Bright Data. Data collects and provides a lot of data at petabyte scale. Now, it's built out of layers, and today we'll focus only on one layer, and we'll talk about video search API.

**[5:14](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=314s)** Video search API, so I'll do a semi-live demo. The product is you come in, you describe what you want to find, and in this example, it's server riding a big wave. and within few seconds it will search through almost a trillion vectors and will pull back results now it will not only give you a result which where this is happening but if I zoom in on one result it will show you at which frame it's for its happening and start an end of that frame of that action so in this case there are 10 frames and it starts at 28 seconds and during those frames there is a server surfing

**[6:06](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=366s)** on the waves that's based like a very simplistic explanation of the product today I checked this morning it's about 920 billion vectors and growing it's all running on s3 vectors and you saw the performance this is a real-time kind of screen recording that I showed you its response within a couple of seconds searching billions and billions of videos it shows metadata together with vectors so we store not only vectors but also metadata about that video in the s3 vector and on high level it all started, like all ideas, let's just patch it up to get something simple.

**[6:56](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=416s)** And as Ron mentioned, we started with visual information, we produce embeddings, and we put them in S3 vector database. Amazing. Very, like we're done, and I would not be speaking here if that would work out of the box. So when we started a couple of months ago, and you put a search API on top. So the problem that we came up is very simple how to make it work for a trillion vectors it's 12 zeros it's not that small a number we are used to like millions billions but this is trillions and there were some limitations that s3 vector at that point had since then some of them were solved by s3 some of them will be solved hopefully in

**[7:46](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=466s)** the future but for now we had to build something around it so we started first by analyzing why we are going to use s3 and the philosophy of s3 of being fast enough cost-effective and scalable was a great match for us and it proved itself we don't need millisecond answer but we want to it to scale and be cost-effective for us so that's why we chose s3 top K originally actually was a constraint it was only 100 top K results from each index since then s3 vector upgraded it to 10k and hopefully they'll upgrade more to get more results and one of the constraints that still exists was

**[8:37](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=517s)** two and a half thousand writes per second per index. We need about 100 ,000 writes of vectors per second. So that brought us to the next thinking of how to do it. So like anything in the world, there is nothing new. We use the same approach that relational database have came up with to scale, which is index sharding or partitioning and what we would do is we would shard the metadata which means we would we created a database for shard metadata we would vectorize we would know which shard to write which vectors and we would start writing once this shard would

**[9:27](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=567s)** be applicatively considered full we would write to the next one and And that's how we would approach and save the limitation of concurrent writes. We would continue writing to multiple vector indexes. So in this example, I'm writing at 7,500 writes per second. So imagine that we're using currently about 48 concurrent shards, which gives us to 100. it now at any at some point a shard becomes full applicatively so we would update the shard metadata and put it in status locked so no more writes are happening to that shard that shard is considered locked and we would

**[10:17](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=617s)** continue adding shards to maintain about 48 to 50 concurrently open shards and quite a lot of locked shards. Today we operate about 3 ,000 shards and growing. That solved the writes. So how did we solve the reads? Again, by using the shard metadata that we had, our search API analyzes the query, would understand to which shard it needs to go thankfully a lot of time a lot of our queries by calendar time and our shards are aligned to that so it will figure out in which chart it needs to search and it will go to them get the results from all the shards and would put them back as a one result set and

**[11:10](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=670s)** return it to the customer that solves kind of there and provides an overhead of us orchestrating the query execution across relevant charts so it comes this solution that we've built on top comes with few considerations one of them is performance which actually is a brilliant plus because it stayed within about one plus or minus second and because we parallelize the querying of across two shards, it doesn't grow linearly. So if you query 100 shards, we multiplex one query into 100 queries, then we take back the results, concatenate them together,

**[12:01](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=721s)** re-sort them, and come back. And that all happens within about one second. Doesn't matter how many shards we go. The second one is a bigger consideration. The more shards you have, the more it costs you to run the query. So in our use case, a lot of our queries, we don't need to provide all the answers. So we don't have to go to all the shards. Actually, our customers prefer to prioritize the latest by time results. so what we go to we go to few shards try to get them the results we got them we return we need more we go to a next batch and we enlarge the number of shards we go to not to hold it

**[12:52](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=772s)** again classic technique from regular sharded databases from before one of the current limitations is that some of our queries we want to get all the results and today it's a limitation because each chart can only return 10,000 results we get kind of we distribute our time in our sorry vectors in a smarter way to minimize the impact but still like engineering purity if you want to come and ask for all results that we have and if a short contains more than 10 ,000 we would not be able to return it today. Again we're waiting for S3 to solve this limitation. I know

**[13:43](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=823s)** there is a lot of work happening on it underneath. So in the end we ended up with building kind of a wrapper around the S3 vector that we manage quite a lot of orchestration and when we did it a while back there was even more limit there were a lot more minute limitations one of the limitations that has been solved since then is we store a vector with quite a lot of metadata and when we query we want to filter by that metadata and then vectors so for example find me only videos of 1080p from certain categories that contain a surface surfing and since then S3 vector added some of that

**[14:36](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=876s)** capabilities so it allowed us to select by metadata pre -filter by it and then do a vector search on top which kind of allows us to meet customer requirements better. So a few takeaways. It just works. Like I can't stress enough the S3 vector underneath. It works for what it was designed and the functionality that it now provides. It works easy and cost effective. We kind of, we made that bet just by the family of technologies and it paid back to us currently trillion vector scaling requires some work we needed to kind of orchestrate the index management

**[15:28](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=928s)** the sharding the routing of right operations to the correct shards by our internal logic the shard metadata database and the reading kind of scaling and multiplexing the query across many shards and bringing it back. But we did have it. It's running now. Probably by the end of reInvent, we'll be at about a billion, like, we'll cross the trillion barrier. The one more lesson learned is it's not a regular DB, which is true for a lot of NoSQL databases. But here are simple questions that would come and we would want to ask, how many vectors

**[16:18](https://www.youtube.com/watch?v=Hj4eX9FdjHM&t=978s)** do we have for a certain category of videos? It's a very expensive operation. It's effectively a full scan. Today we are solving it by storing a separate database of metadata. data, we can ask those kind of analytical or housekeeping results. So when a user selects a certain categories, the query goes and comes back and says that we have half a trillion vectors for that. And then within that, you can do a vector search. And with that, I'm done. Thank you.
