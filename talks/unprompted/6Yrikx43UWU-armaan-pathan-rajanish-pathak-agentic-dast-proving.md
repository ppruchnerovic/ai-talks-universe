---
id: 6Yrikx43UWU
title: "Armaan Pathan & Rajanish Pathak - Agentic DAST: Proving Vulnerabilities | [un]prompted 2, 2026"
slug: armaan-pathan-rajanish-pathak-agentic-dast-proving
conference: unprompted
conference_name: "[un]prompted"
category: "Security conferences"
edition: "[un]prompted 2, 2026"
year: 2026
speakers: ["Armaan Pathan", "Rajanish Pathak"]
channel: "unprompted"
duration_min: 10
published_at: 2026-11-25T09:35:04Z
video_id: 6Yrikx43UWU
url: https://www.youtube.com/watch?v=6Yrikx43UWU
youtube_url: https://www.youtube.com/watch?v=6Yrikx43UWU
tags: []
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: true
---

# Armaan Pathan & Rajanish Pathak - Agentic DAST: Proving Vulnerabilities | [un]prompted 2, 2026

**Armaan Pathan, Rajanish Pathak**

`[un]prompted` · `[un]prompted 2, 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=6Yrikx43UWU) · [Conference site](https://unpromptedcon.org/)

## Description

Armaan Pathan, Application Security Engineer, TACTICA AI & Rajanish Pathak, Security Researcher, TACTICA AI, speak at [un]prompted 2, 2026 on: Killing AI Slop: Building an Agentic DAST Scanner That Only Reports What It Can Prove.

## Transcript

*1,446 words · source: yt (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=6Yrikx43UWU&t=7s)** Hey guys, good morning. I think we'll just take it out. Yeah. Good morning and good to be here in SF. So here we are going to present our harness which is called Geer. And the the title of our presentation is killing AI slop, a multi-model orchestration framework that only shows the finding that it proves and it can basically reproduce. So about us. Okay. So this this framework this harness has been created by our team. So it's three of us. It's me, Arman and Hardik. We cumulatively have more than like 30 years of experience in bug bounties, a lot of bug bounties

**[0:56](https://www.youtube.com/watch?v=6Yrikx43UWU&t=56s)** and security engineering, security research. So when this AI boom started, we started building our own harness like everybody else. And when we started doing that, what we identified is that first of all, if you are just shooting prompts through the agents, the the outputs are not reproducible. They're not consistent every time and without having the context of the application, the the models don't produce actual, you know, deep insights about any target that you are looking at. So that was our problem statement. The biggest problem with the shooting prompts to the model is the models have no knowledge of the application. They have no context basically. And they start hallucinating and

**[1:45](https://www.youtube.com/watch?v=6Yrikx43UWU&t=105s)** showcasing findings. Not sure every finding is valid. And then the POCs that the generator are not actually every time right. They might be broken a lot of time. And then there is no coverage tracking. So the the model says that we've completed the assessment of XYZ application, but there's no way of knowing if it is covered all the paths, all the routes, all the parameters, all the input fields. So, these were the problems that we started facing when we started using the frontier models for a lot of our work. And this was the problem that we wanted to solve. And how did we do it? So, the problem itself are self-explanatory and the solutions is

**[2:32](https://www.youtube.com/watch?v=6Yrikx43UWU&t=152s)** even more self-explanatory, I would say. So, the the models don't map the entire application. So, we can start by mapping the application. And for that, we created our own custom crawler. We call it AKG. It's an application knowledge graph. My friend Arman will tell you more about it. >> Yeah. So, while building this tool, what we have observed that, you know, with our experience of bug bounty, the more you know about the product or application, the detailed and depth bugs you will find and you will, you know, know how to change those bugs. Now the problem was, it was, you know, finding endpoints, parameters, knowing the application, but it was not going into a depth. So, we came up with an

**[3:20](https://www.youtube.com/watch?v=6Yrikx43UWU&t=200s)** idea to create our own crawler. Now what that crawler does, whenever, you know, it gets the target, it spawns the headless headless browser and it takes a snapshot and gives the lightweight models of that particular page or a source of that page. Model figures out that where are the buttons, where to navigate, where to fill the forms. It fills the forms, make an action, it goes to a next page, and that's how it will crawl all the data of of the application. After then, what what we did to we stored all the context in a structured way and later our main concern was to you know make models understand about the application.

**[4:09](https://www.youtube.com/watch?v=6Yrikx43UWU&t=249s)** So we converted all the structured data into vectorized form. So models can easily make a query on the whole context of the application. Once it was done we we decided to do a threat modeling analysis on the whole application that what are the test cases which can be performed and which needs to be performed. Now for that we selected the reasoning models. So it can go into more and more depth and by using the queries on the vectorized database it started building the test cases and according to that it launches different different agents for different different test cases and from that

**[4:58](https://www.youtube.com/watch?v=6Yrikx43UWU&t=298s)** >> Yeah. So this was basically what we used to do when we started looking at the applications and we wanted to kind of implement the same workflow and the knowledge into our harness so that it reproduces what we used to do but without a presence 24/7 365 days a year. So this was our attempt and then we can show you. So it started as an CLI application and then we had to give it a good looking GUI interface. So the application knowledge graph that my friend Arman was talking about. So we done some sample assessments here. So this is kind of the application knowledge graph of a four page

**[5:47](https://www.youtube.com/watch?v=6Yrikx43UWU&t=347s)** application that you're looking at here. So it scrapes through all the available JavaScript the endpoints it brute forces a lot of endpoints and then the reachable endpoints have been captured and thus it knows structured way of representing this to a model. So we have a very well structured representation of an application that the model can use to go ahead and start looking at that application in depth. Once that is done, we follow the stride methodology, which is like a standard threat modeling methodology. It goes through the application context, generates a threat model, and then knows for which kind of say it it is a shopping shopping application and there is a cart with ID

**[6:37](https://www.youtube.com/watch?v=6Yrikx43UWU&t=397s)** XYZ. Based on the threat model, it knows that it needs to spawn certain agents which would look for SQLi, which would look for XSS, XSS, XSS, whatever like based on the context of the application itself. And these generate a plethora of test cases. And then for each of the test case, we have our So this is what a knowledge graph looks like and for each test case, we have specialized agents. And agents is something that everybody you know fancies and so so do we. So we have created a list of specialized agents to do specialized vulnerability classes. So right now we are focusing a lot on the application

**[7:24](https://www.youtube.com/watch?v=6Yrikx43UWU&t=444s)** security that is web application security, but the idea is to go into mobile applications and networks eventually. So there is a agent orchestrator which ingests all that information and then launches specific agents to do specific test cases. And those agents then go ahead and execute their playbook which is a list of predefined tasks and also some you know a sequence of events to get out some results out of it. Once that has been done, we have a lot of hits. So every finding is not a finding unless it is proven. This is what our philosophy So every head may be a valid finding.

**[8:11](https://www.youtube.com/watch?v=6Yrikx43UWU&t=491s)** So we've leveraged Andrew Karpathy's agent council. So basically we use the multi-model agent framework to debate amongst themselves individually and say prove a finding that has been identified. So the council comes in play. There are few questions that the council asks based on whatever is in scope, if if the endpoint is reachable, if it can be replayed, if it is observable. So there are like few parameters that we've added in and based on those parameters the finding is being evaluated and once it is approved, it becomes a valid finding and it shows up in our dashboard.

**[9:02](https://www.youtube.com/watch?v=6Yrikx43UWU&t=542s)** So so yeah like every finding would come up with a set of reproducible steps. How did it reach to that specific endpoint? What was the process? What were the you know like for example the agent had to go through multiple endpoints, go through a click, then fill in some details and then the excesses occurred. So similarly every finding is validated. It is backed by solid evidence and then there is a POC that comes out which can be used replayed and as a valid finding. So we we we we have been using this a lot. It started as a CLI again as I mentioned it could be as simple as just clicking on it and launching the scan. But we had to give it a nice looking

**[9:51](https://www.youtube.com/watch?v=6Yrikx43UWU&t=591s)** interface. So the idea is to open source the CLI so that the community can use, give feedbacks and improve it more and more and then have the GUI version for the for our organization. So yeah that was what we have and thank you much for inviting us. We live in all the way from Dubai. It was a fun conference and good to see you again next year.
