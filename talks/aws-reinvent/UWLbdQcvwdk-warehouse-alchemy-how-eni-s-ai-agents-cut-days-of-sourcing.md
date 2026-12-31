---
id: UWLbdQcvwdk
title: "Warehouse Alchemy: How Eni's AI agents cut days of sourcing to minutes"
slug: warehouse-alchemy-how-eni-s-ai-agents-cut-days-of-sourcing
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 19
published_at: 2026-12-14T11:04:30Z
video_id: UWLbdQcvwdk
url: https://www.youtube.com/watch?v=UWLbdQcvwdk
youtube_url: https://www.youtube.com/watch?v=UWLbdQcvwdk
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "agentic ai", "amazon bedrock", "andrea corneo", "artificial intelligence", "developer / engineer", "ind3333", "paolo romagnoli", "re:invent 2026"]
topics: ["Agents & orchestration"]
transcript: true
---

# Warehouse Alchemy: How Eni's AI agents cut days of sourcing to minutes

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `19 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#agentic ai` `#amazon bedrock` `#andrea corneo` `#artificial intelligence` `#developer / engineer` `#ind3333` `#paolo romagnoli` `#re:invent 2026`

[Watch the recording](https://www.youtube.com/watch?v=UWLbdQcvwdk) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Eni operates one of the world's most complex upstream supply chains, managing exploration and production materials across warehouses on multiple continents. Tubular items alone represent €1.5 billion out of a €2.5 billion inventory — scattered across dozens of facilities with fragmented visibility. Engineers searching for available spare parts faced a manual, days-long process of cross-referencing spreadsheets, navigating import restrictions, certifications, third-party stock, and delivery schedules — often resulting in unnecessary new purchases while surplus materials sat idle in distant warehouses. With Eni's expansion into fast-track development, biofuel production, and CCUS, the traditional material management approach couldn't keep pace with the speed and complexity of global operations.

## Transcript

*2,374 words · source: supa (en, exact timings)*

**[0:05](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=5s)** Hi, thank you for being here. My name is Paolo Romagnoli, I'm a solution architect from AWS, working for customers in the energy industry. Today I have the pleasure to share this stage with Andrea Corneo from ENI. Andrea, thank you for being here and welcome to ReInvent. The stage is yours. Thank you, Paolo. So, I'm Andrea Corneo. I'm a lead data and data scientist in ENI. ENI, for those who don't know, is an Italian energy company, and we are present in 60 more countries worldwide. And we have a problem. We have a problem that we can summarize with a single question. What if the spare parts you are looking

**[0:56](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=56s)** for is already somewhere in your company? You are going to purchase it, but it's there in a somewhere else with some kind of coding standards and it's already technically compatible and ready to solve your problem. So, with Paolo, today we are going to see how using agents we can improve the search. We pass from searching to reasoning about the solution that you need. So, we will go through the business problem and the challenges. We will also see why we are not just improving a search.

**[1:46](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=106s)** but we are building agents then paolo will show you the agents and how their works and eventually we will close with the results and the expectation that and the roadmap that we have for this so as I was saying any is present in 60 plus countries in the world we have We have a huge inventory, we manage millions of parts from the small part one to the equipment weighting hundreds of tons. We have remote locations because most of our operations are for example offshore, so we have several remote locations and we have also some kind of heterogeneous ownership because we

**[2:39](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=159s)** have joint ventures, we have business combination, we have several companies involved. And in this scattered paradigm, we have several materials tied up in our warehouses. We have estimated that we have $1 billion of equipments tied up in our warehouses. So, the challenge is not really knowing what we have in our inventory, but is to understand whether the spare parts we have are compatible for our application. So, we had several challenges to tackle. First of all, several companies involved at the Business

**[3:30](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=210s)** Combination Joint Venture means disjointed systems. Everyone was using its coding standard, everyone has its own information in its own system. The traditional manual process relied on emails. Some person in the world would just drop an email to our colleagues in the third quarter and they would scatter email across the world to understand that if someone had that kind of material. We need to be faster to retrieve these materials because when we operate, for example, during drilling activities, if we read the material every minute that the drilling ship is stopped, it costs us a lot.

**[4:23](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=263s)** And then also, there's a complexity that is increasing over time. There are less and less onshore plans. We are moving towards offshore, we are moving towards remote location and so on. So that's the challenge that we had. So the question can be why not just searching and improving the search. The reason is that our database was built around some kind of minimal standards. We have some coding assigned to every part. We have the quantity and sometimes also a brief description. And they typically search for keyword match,

**[5:18](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=318s)** so if the keyword were wrong, you will not find the results you are interested in. And we should consider that most of the time engineers do not know the code that they are looking for. They know the problem, so they know what they want and what is the application. And so we built something that works like they work. So that's why we shifted our mind from the challenge of how we can search the catalog more effectively. And we started asking ourselves. How can we reason with the knowledge contained in the catalog?

**[6:09](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=369s)** How can we reason to solve the problem and not to find just one spare part? And so we started to build our solution. Our solution is built upon three pillars. We have the smart request intake because first of all we must be able to understand their language so we we need to talk the same language engineers do we have a domain specific rules built in so that we can understand for example when someone asks for CSG we know that they're talking about the casing. Then after that, to perform a research, to perform some reasoning, we need to make sure that

**[7:01](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=421s)** we have all the information. And so we have a conversational requirement of the request. The business user and the agents can dialogue so that we can correct in accuracy, we can resolve ambiguities, we can also fill gaps in the request. After that we have the search process and the search process is built also around compatible alternatives. We spent a lot of time defining knowledge nuggets that can tell us for example when some kind of material grade that is compatible with other material grade because they are good for the same kind of application for example, in an asset environment, and so on.

**[7:49](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=469s)** And so the engineer receives an answer that is built by extra metrics, but also compatible ones. And now Paolo will deep dive into the details. Thank you, Andrea. I'll try now to cover the architecture that we build, and I'll try to do that following the path of our request coming from my user. At ENI, there is a portal that is the go-to place for people working the upstream business unit to get access to AI agents. So people simply go there, throw their question, and the portal figure out which is the best agent throughout the request. So when a user go there and make a question about material

**[8:38](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=518s)** available in some warehouses around the world, the portal route the request to the requirement agent. So that's the first agent that we engage. And as a first thing, this agent try to understand what is the topic of the request. Are we talking about a motor, a pump, or a tubular casing? Okay. After this is clarified, the agents make sure that we have some set of specs there to make sure that we have the information required to execute an actual search. As you can imagine, there is some back and forth between the user, the agent, in order to refine the requirement. When the request is clarified, it's sent to the search agent. The search agent can go back to the other

**[9:29](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=569s)** user with two possible positive answer. In the very happy case, the agent find out an exact match, the exact part the user were looking for in the exact quantity and that's the happy case and also it's the most easier one. If that not is not possible, which is happened most of the time, the search agent relax some constraint from the user request in order to find compatible matches. That is basically alternatives that can do the job. Both agents are built on strength agents and runs on agent core runtime. And they access bedrock models and galleries into a D&I platform through an AI gateway.

**[10:20](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=620s)** So A&I centralized access to model in order to have governance, auditability and cost control. In order to operate agents need to access tools and data and this happens through the agent core gateway but before I dig into data and tools there are some of these tools that requires the user identity to be pushed down to the tools in the downstream. This is the on behalf of use case, and we make it happen by means of the agent core identity. Talking about data, the first data that we talk about behind the agent core gateway is a knowledge base from bedrock built on top of S3 vector, and here we have information that

**[11:10](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=670s)** is basically semantics that help the requirement agent to understand what is the subject of the request. Talking about a tubular, a pump, stuff like that. And then we have a fleet of query tools powered by Athena that act like a data consumer into a SageMaker catalog. The SageMaker catalog was created to build a data platform for warehouse and a variety of data products were created in this data platform. For this specific use case, we created a material registry. The material registry basically is a list of the possible items that can be in a specific warehouse and they come with their part number and with some details. In addition to that, we have the material inventory,

**[12:02](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=722s)** which is the picture of the actual state of the stock in the different warehouses around the world. And here is some significant work that E&I had to do in order to integrate the different ERPs around the world. that use different standards, as explained before Drea, and make sense of the data, homogenize, and in order to provide a standardized view, a homogeneous view for the agents and the user. We then have data sheets collected from material providers, and then we have some material description. This is a curated, enhanced description of materials that is created by ENI engineers and field engineers that is built on top of the material registry and the material data sheet.

**[12:52](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=772s)** And basically, they stitch in their experience, their knowledge, and this comes with very useful information for the agents to make their work. Okay, I'll now try to provide you a little bit of the feeling of what's the user interaction. As a first thing, the user goes to the portal and submits the request. In this case, it's looking for 1,000 meters of 3.5 inches of tubular made with a given type of steel with a specific connector type. The portal realizes that in some way this is a request about material and proposes the user to work with a two-step approach with refinement of the request and then the search. The user accepts it and the request is immediately routed to the requirement agents that

**[13:44](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=824s)** realize that, okay, the request makes sense. However, that kind of connector does not exist. It's not even a typo. There's something that is not there. And propose an alternative connector type. The user can say, okay, I like it and select it. So the request is now well-formed and it's passed to the search agent. In this case the search agent returned zero exact match. That means that that material is not in stock. And so the agent relaxed some constraint and by relaxing some of the constraints, 15 alternative requirements were sorry 15 alternative alternative options were found for the user. The user can of course review each of these alternatives

**[14:37](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=877s)** in order to understand whether there is something that works for him or not, and then can also get access to the search criteria that were formed by the search agent. Some of the constraints are hold firm, like the length and the diameter. However, other constraints were relaxed. For instance, the type of steel was relaxed and also the type of the connector. The agent is also smart enough to work with different unit of measure. In this example, we are mixing imperial and metric, which is very common to happen. Okay, Andrea, I get back to you for the conclusion. Okay, thank you, Paolo. To close up,

**[15:25](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=925s)** what is the value of the solution? For tubular casing only, today our engineers are able to reuse up to 40 million euros a year of material. And their target is to take up 10%, so 4 million euros of material reused more than before. and this is related to tubular casing only we manage a lot of different materials and so we have a roadmap first of all we want to cover the end-to-end material sourcing so once we know that that material is present in that country we wanted to be able to put an

**[16:17](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=977s)** internal order to make the customs and so on, so that the material is sent to the one that is needing it. The second thing is that today those 40 million euros here are made by four or five people in our HQ. Tomorrow, every engineer in the world should be able to perform their use itself, So, we are going to scale also to every subsidiaries, every countries we are involved in. And finally, the last part, obviously, apart from scaling to every kind of material, is that we would like also to work more on the application.

**[17:06](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=1026s)** And so, the request Paolo showed before, I need 1,000 meters of that kind of equipment will be I need 1,000 meters of casing for an acid well and so that we can directly provide that the compatible solution for that kind of application. What we learned from this experience is that first of all we do not have to approach every problem as before the first thing that we asked ourselves was do we have enough data do we have enough knowledge and when the answer was no we started to be the we started to be the compatible rules we started to be

**[17:57](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=1077s)** the knowledge that we can use to reason and not just filters on our inventory that our research. The second thing is that we need to reason solution and so we need when building agents you need to avoid to reason as before. It's now a matter of how will I make use of my system better but it's how can I reason with the data I have and the knowledge I have. And the third thing is that all of this work because we scale it step by step. We started with five users, we scale it to 20 and now we have 60 active users in the world using this.

**[18:49](https://www.youtube.com/watch?v=UWLbdQcvwdk&t=1129s)** So with this, that's it. So thank you everyone. Thank you. Thank you for the patience for our accent? Thanks. What can we do?
