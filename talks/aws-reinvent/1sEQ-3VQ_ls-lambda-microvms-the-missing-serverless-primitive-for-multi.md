---
id: 1sEQ-3VQ_ls
title: "Lambda MicroVMs: The Missing Serverless Primitive for Multi-Tenant Agents"
slug: lambda-microvms-the-missing-serverless-primitive-for-multi
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 17
published_at: 2026-12-14T10:40:29Z
video_id: 1sEQ-3VQ_ls
url: https://www.youtube.com/watch?v=1sEQ-3VQ_ls
youtube_url: https://www.youtube.com/watch?v=1sEQ-3VQ_ls
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "agentic ai", "amazon bedrock", "amazon eventbridge", "application security", "artificial intelligence", "aws lambda", "com340", "darshit pandya", "developer / engineer", "devops engineer", "it professional", "re:invent 2026", "serverless"]
topics: ["Agents & orchestration"]
transcript: true
---

# Lambda MicroVMs: The Missing Serverless Primitive for Multi-Tenant Agents

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `17 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#agentic ai` `#amazon bedrock` `#amazon eventbridge` `#application security` `#artificial intelligence` `#aws lambda` `#com340` `#darshit pandya` `#developer / engineer` `#devops engineer` `#it professional` `#re:invent 2026` `#serverless`

[Watch the recording](https://www.youtube.com/watch?v=1sEQ-3VQ_ls) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Lambda Functions are stateless and time out after 15 minutes. Fargate tasks are expensive to keep warm. When building multi-tenant agent platforms, I needed per-tenant isolation without per-tenant cost. Lambda MicroVMs solve this: Firecracker VM-level isolation, 8-hour stateful execution, auto-suspend when idle, instant resume on next request. This session walks through the architecture I built, replacing always-on containers with MicroVMs as per-tenant agent sandboxes. I'll share the tradeoffs, what surprised me, and a deployable pattern you can take home and ship.

## Transcript

*1,709 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=0s)** Hey hey. Good afternoon, everyone. How's the environment going so far? Great, great. Good to know. It's great to be back here on the stage second year in a row. And I'm really excited about to share what I have been exploring with serverless and AI agents. But before we dive further into it, I'm curious about something. Please raise your hand if you have built an AI agent using private customer data, internal documents, or financial records. Anyone in the room? Quite a few. Please keep it up. Please keep it up. During that one, if your later tool

**[0:50](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=50s)** call are depending on the previous one, Nice. Good to see. The same hands are up. Great. So you are in the right room. Here is the Langfuse screenshot. Workspace 42, that is my tenant name. 847 contracts been ingested so far. 4237 embeddings. That's into the 7 minutes and 50 seconds of work. Now, the customers went out to grab a coffee, coming back, and asked about liability clause to their agents. And agent says, please start over.

**[1:39](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=99s)** Very politely, but this is a very expensive one, because that's called rebuilt tax. every time the state disappears the tenant pays it again the model didn't forget here the next environment never owned that index so the real question is where does the tenant works live and before we dive into the architecture let me introduce about myself I am Darshit Pandya from Auckland, New Zealand, Senior Principal Engineer at Serco, AWS Community Builder for serverless category, and please scan this QR code to connect with me and find more information about the

**[2:29](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=149s)** sessions and previous sessions as well. Now, for these sessions, we have four stops. First, the deadlock. Second, the what changes when tenant owns the resumable environment. Third, the boundaries we tested. And the fourth one, the trade-offs. And all these start with three requirements. And these three requirements needed at the same time. First is the isolation. second, the state and third is the ideal cost so, let's look at the services I have explored so far

**[3:17](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=197s)** same story on every row ingest build idle and query top row, lambda function environment A builds the index the tenant goes idle middle row AWS forget the task stays alive so state survives but along with the bills because multiple tenant means hundreds of forgets that keep burning your bills and the bottom one is AWS agent core runtime, manage isolation, manage boundary,

**[4:06](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=246s)** but it doesn't have that own suspended and resumes lifecycle. So every row gets two, but none of one gets three. Now, we don't need every call to find out the same warm container every time. We need an environment that belongs to the particular session. An environment, what we are going to see about for belonging to the sessions means stop passing a session around like string between the strangers. Give it a home with a life cycle, run, idle, suspend, resume, and terminate. That's the life cycle. So,

**[4:56](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=296s)** Lambda micro VMs give us that exactly primitives. Left to right, run set up the session. Workspace 42 ingests and builds inside its own micro VM. The human poses idle policy suspense. Firecracker checkpoints memory and disk. Saving compute no longer means throwing away the index. Means on the next request, resume the same environment, not hoping that some warm container or some warm lambdas will be there. Means the three lines of fine prints. Eight hours of maximum.

**[5:47](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=347s)** Suspended time included. Suspenders skips Compute charges Not the snapshot charges Memory survives Live locations May not But That holds the thought entirely Preserving a session Is the one problem But deciding Which tenant can reach out to that one Is the another one So Who can reach it? three boundaries, authorization, execution, and life cycle. Follow one query, top left, Workspace 42 hits the agent core. SIDAR authorizes the tool call and

**[6:36](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=396s)** permits the Workspace 17 as well. This is interesting. Now Workspace 42 and 17, both are separate tenant. SIDAR guards the gateway, not the session. So, session manager asks DynamoDB, does this session belong to this tenant? Active route, suspend a resume, missing run. Inside the firecracker, Workspace 42's document and its index below the line, EventBridge, CloudWatch, cost per tenant, none of them touch the private index, means separation of the concern. Means policy, routing, isolation, that is the three jobs. Blur them, and we have built cross-tenant path.

**[7:28](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=448s)** That means every architecture diagram looks secure that tested on next one. So, I tested with the three questions. Can another tenant get seen? Does it survive the idle? And what breaks when it's waking up? First, let's send the Workspace 17 after a session doesn't own. So, Workspace 17 goes after Workspace 42 session. Layer 1, SIDAR, validate the tenant. Layer 2, the session ownership. Layer 3, the firecracker. That's the farm inside. means no shared kernel memory or disk

**[8:20](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=500s)** ever a micro am can't authorize the caller a policy can't isolate a process we need both means here is the deny in the real trace The real trace, principal, workspace of 17 Attempted session, workspace of 42 That's the contract review Means SIDAR says yes, ownership says no And workspace 42 micro VM, never reached That's the wrong tenant, can't even wake your VM Means, so Workspace 17 stays out, but can Workspace 42 come back to the work it's already paid for?

**[9:11](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=551s)** Let's see. Workspace 42 comes back in the seven steps. Ingest, build, idle, reading the answer, suspend, and tenant returns. Resume the query. Bottom row is the whole story. Lambda function, recycled. Lambda Micro VM suspended, but not recycled. The invariant is in one line here. Query index must never quietly trigger another build index. That's preserving a session, not just remembering its ID. So what does proof actually look like? It looks like five minutes of suspended memory disk preserved.

**[10:02](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=602s)** Zero index rebuild here. Same workspace, same micro VM. Suspended resume query one trace, no second rebuild. Remember the beginning. Please start over. Now with this one, the rebuild tax is zero. So green trace, right? Seems like things are working fine. And it's kind of a victory lap. No, but not yet. So because the next query will fail immediately, because the assumptions was firecracker preserves the memory. So everything my tools need it already there? No. The reality, runtime error,

**[10:53](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=653s)** bedrock client not initialized index interact documents intact the connection of bedrock is gone restore the clear motor 3 connection pool and we reuse the stale client that isn't a bug from the opening but that's a new one and it only exists because of the suspended work so resume can't be an unpost button for here. And it can be a lifecycle event. So a lifecycle event, resumehook.py, that's the file, runs before any tool. It rebuilds the bedrock and length use clients. Same

**[11:42](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=702s)** session, run it again, status ready, index is intact. Five results, no error. What is that for? Re-ingest, re-embed, rebuild Keep the expensive state inside Repair everything outside So, the isolation state and recovery Now, let's turn that into something that you can deploy The pattern You can take a home Follow it in the sequence. One, the tenant calls the query index. Two, the gateway routes to the call. Three,

**[12:32](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=752s)** SIDAR authorizes the call. Four, session manager checks the ownership. Tenant and session, never the only ID. Then its routes resume or runs. Five, a scoped token reaches to the micro-VM. Tenant isolation means the index answer not to rebuild. 6 to 8 of the request build, event bridge for the lifecycle, CloudWatch for visibility and streaming that locks to the length fuse, DynamoDB for cost per tenant. cdk deploys this pattern in the one go every box

**[13:23](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=803s)** has a file path the repository you will receive at the last slide and that is the blueprint of this pattern and that is the true build running it well doing its job now running it well means three questions how long can session alive how much state do we keep when is suspending worth it three three dials you own as an engineer all three of them So, dial 1, life cycle 8 hours suspended time included Rehydrate or start fresh before you hit the

**[14:16](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=856s)** wall Dial 2, memory The index leaves in the process about 4 kB per vector Too small, out of memory Too big, you are paying for the error dial three idle time out a contract reviewer pause for a minute an API client is back in the seconds match the tenants rhythm here so when you when should you reach out for this all all three the honest answer not always stateless event-driven. If you want to go for that,

**[15:05](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=905s)** go with the Lambda function. And still, that is my first choice. But steady container, AWS target, and managed agent hosting, agent core runtime, that is where we started earlier, right? And Lambda micro VM, when you need a VM per session, the same working set across the call, and your own hands on suspend and resume. So the lesson isn't the big disservice, it's make the boundary explicit. So make the boundary explicit means first micro VM isolate the execution. Two, authorization is more than I am.

**[15:57](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=957s)** Three, suspend is a feature. Life cycle is a job. Expiry, race, cleanup, all the cost, still as an engineer you are owning that. Isolation state life cycle, the same three where we started with. And it all comes back to the one idea. Beyond the isolation, engineer the agent life cycle. Your AI agent will go idle. Keeping its state shouldn't keep its compute running. No more, please start over, and no more rebuild tax. And here is how to take that pattern home. The repo is

**[16:50](https://www.youtube.com/watch?v=1sEQ-3VQ_ls&t=1010s)** it in the QR code, the full pattern ready to deploy, the other QR code to connect with me on LinkedIn and follow me on my website. So let's continue to chat on how to tackle the tenant state and please rate this session in the app. Thank you for coming to the win and see you around.
