---
id: tVUVOMkfUOM
title: "A Day Without Handoffs: Telecom Operations With AWS Quick"
slug: a-day-without-handoffs-telecom-operations-with-aws-quick
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 15
published_at: 2026-12-14T11:02:25Z
video_id: tVUVOMkfUOM
url: https://www.youtube.com/watch?v=tVUVOMkfUOM
youtube_url: https://www.youtube.com/watch?v=tVUVOMkfUOM
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "200 – intermediate", "agentic ai", "amazon q", "business executive", "ind213", "industry solutions", "innovation & transformation", "it professional", "peter mckiernan", "re:invent 2026", "solution / systems architect", "subhash talluri"]
topics: ["Enterprise adoption & strategy", "Science, healthcare & applied ML"]
transcript: true
---

# A Day Without Handoffs: Telecom Operations With AWS Quick

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `15 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#200 – intermediate` `#agentic ai` `#amazon q` `#business executive` `#ind213` `#industry solutions` `#innovation & transformation` `#it professional` `#peter mckiernan` `#re:invent 2026` `#solution / systems architect` `#subhash talluri`

[Watch the recording](https://www.youtube.com/watch?v=tVUVOMkfUOM) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

See how telecom employees use AWS Quick to handle billing disputes, automatically address network issues, and manage service requests from a single workspace. Pulled from real-world use cases at telecom companies around the world, these demos pull context from OSS/BSS, run complex workflows, and close the loop without handing off to another team!

## Transcript

*1,617 words · source: supa (en, exact timings)*

**[0:01](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=1s)** Thank you. So I was really excited when I heard the name for this presentation because it reminded me of one of my favorite stories. And it's about the Rio Olympics and the track and field 100 meter relay. And in that event, if you took the Japanese team's individual runners, personal bests, and you added them all up, it was greater than the speed of any other team in the final. But when they got to the final leg, the final handoff, they were tied with the Jamaican team. Now, if you remember that team, Usain Bolt was running the final leg,

**[0:51](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=51s)** fastest man in the world. But the Japanese team took home silver. So how did a team that was slower than everyone end up placing second? Well, they did it by absolutely mastering the handoff of the baton. Their technique was so smooth that they gained time on the other team every time they passed that off. So I love that story because to me it shows the power of handoffs. How much benefit they can have when they're really smooth and how much they can really slow you down at the same time. Because let's face it,

**[1:39](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=99s)** today we're the integration layer when there are handoffs at work. You're going to different teams to get reports. You're combining them together. you're opening tickets with different teams. All of that happens and you're the integration layer between systems. Doesn't work. On top of that, work doesn't just stay in one place anymore. You need to go to different departments to get different information. They might have different priorities. What's a prior one to you might be a prior three to them. They might be in a different time zone. They might be from an acquisition and just speak a different corporate language. So information can also become trapped and

**[2:33](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=153s)** make these types of handoffs more difficult. So it causes confusion, it causes errors, and it causes delays. So I'm going to show you show you what we're proposing as the solution and it's AWS Quick. Now if you're familiar with Quick you know that it's an AI tool that is deeply personalized. When I go into work and I say find my notes from my last meeting with Rob, it knows where my notes are and it knows my boss's name is Rob. It changes how you work. I no longer spend time looking for stuff but the most

**[3:27](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=207s)** important thing about AWS Quick is that it is built for business. It has the security and the manageability tools that you would expect from enterprise software. So now instead of the person being the integration layer, now Amazon on Quick can do all of those things. You're able to create applications. You're able to create agents that then go and deliver workflows that operate across all of these systems without the user having to be involved in every single step. So I'm going to hand things off to Subhash, who's going to show you how that works.

**[4:18](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=258s)** All right. Thank you, Peter. So, quick, if you're familiar with, is a productivity tool, right? It has user context, so your context, your data, what you're connected to. But in order to make that work with, you know, enterprise employees, they need to have team context, departmental context. They need to understand every day these employees work with enterprise systems, you know, OSS, BSS, SaaS applications, et cetera. So while Quicken connects to everything, that's great, but it takes time to build those connectors, right?

**[5:05](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=305s)** You need to connect to each system one by one. Create your guardrails. Takes months to reach production. So today, we announced AWS Quick for Industries. This is a catalog of specialized plugins, connectors, agents, tools. These are all primitives that are part of the Quick ecosystem. And it's not just Telco. We have announced this for multiple industries. So, all that put together, AWS Quick becomes the user surface. It has telco connectors and agents that I will show as part of a small demo today. Binds to open protocols, MCPs, APIs, event streams, so that they can

**[5:56](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=356s)** tap into your carrier systems of record. So, one chat interface backed by the agent layer, having a shared contrast of the enterprise connected directly to your systems. And we've been working with all these companies to bring you connectors and many different primitives that's part of the quick ecosystem. So, one surface across multiple departments. You know, some of the questions that we often find challenging in answering is, you know, across supply chain, network operations, customer retention, these simple questions that they may see tap into multiple systems of record. So

**[6:46](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=406s)** you need to be able to pull information accurately and infer that to take it all the way to production. So I'm going to show you an example of how that is done. Let's take the example of a simple question like which subscribers are likely to churn. This involves understanding which customers or which subscribers are at risk, why they are unhappy, how we reach them, and how we launch. Answering just these basic questions is a set of manual processes. So this is what AWS Quick effectively automate. So let's look at the demo.

**[7:37](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=457s)** As part of AWS Quick, this is a Quick interface. There is now the customized feature. When you go there, you see the ability to discover agents, skills flows connectors knowledge basis etc and you can browse by industries so this is where along with some of the other verticals like financial services energy etc there's also telecom that we have launched today and part of telecom when you go into it you will find templates and these templates are coming today and we are announcing data to launch with some of our partners that include Tekken, MC,

**[8:26](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=506s)** MoEngage, and Symfarmica. And these templates are readily available for you to customize to your own data, to your own systems, and then use them right away. So let's take the example of the trend prediction and orchestration. So here We are using the Mo Engage, using model context protocol, connecting to their app, to their MCP server. And once you sign in, it's now available and quick. So now the user asks this question. From event activity in the last 30 days, identify the churn and the reason for users who

**[9:21](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=561s)** have the high to medium propensity to churn. So it's going to call the skills from MoEngage, loading all the tools. Right after this demo, I will show you the actual architecture and the flow behind this. So remember that this is the churn prediction orchestrator. It's orchestrating between multiple systems. Then we have MCE, which is deriving churn score based on network and device experience. What we are doing next is within the quick

**[10:15](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=615s)** environment, we are calculating the aggregate churn. Combining churn scores from two different systems, merging them, and then we need to act upon it. For that we need, we'll look at retention campaign. So we're simply asking create a campaign for the for the identified high-risk subscribers. You have the option. There's going to be continuous back and forth between the user and quick where you will guide it to the desired response. And it sends it for approval to have human

**[11:09](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=669s)** in the loop within this entire process. Okay. So let's spend just a minute or so on this flow and architecture. This is a seven -step gated flow. From the more engaged connector, we are identifying the engagement risk of the subscribers, the high-medium propensity churn cohort. From the MCE connector, we are looking at device and network risk. The churn score comes from the device network health.

**[12:01](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=721s)** And within the quick environment, we're looking at churn score aggregation. So that calculates the total list. And then we use the Emo Engage again, call their skill to create a reason -aware campaign, and finally send it for approval for a human in the loop. So, all these manual steps, all done through AWS Quick. Now, that was awesome, but how do you scale this, right? In operator environments, data is truly distributed with no shade context, multiple vendors with multiple handoffs, no unified governance, and the challenge is to move into production. AWS Quick now allows you to go from first

**[12:54](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=774s)** idea to running in production by way of building it, which is authoring the agents, the churn prediction orchestrator that you have just seen. We haven't shown you the agent authoring itself, and that's something that you can do as part of defining the desired automation for your processes. And then discoverability and composability. This is very important. Today, we are launching with four of our partners. Now think about all the first party and third party primitives, which could be agents, skills, tools, connectors, et cetera. They all have to be discovered, and you should be able to compose them into your process.

**[13:41](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=821s)** And the third step is deployment and orchestration. AWS Quick can stand up the whole workflow in your AWS environment. And finally, the lifecycle management. Approve before use, and you have to have human in the loop all the time. We are actually doing this with two of our operators on scaling agent AI with AWS Quick. one is Liberty Latin America and Vivo and yeah and this is a session that's happening on Wednesday at 12 noon a breakout session and you will learn more about the customers from the customers directly right

**[14:34](https://www.youtube.com/watch?v=tVUVOMkfUOM&t=874s)** so that is that is it for the sessions and I'm open to any questions thank you
