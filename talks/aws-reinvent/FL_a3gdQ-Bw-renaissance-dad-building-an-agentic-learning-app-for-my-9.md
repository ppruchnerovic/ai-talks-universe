---
id: FL_a3gdQ-Bw
title: "Renaissance Dad: building an agentic learning app for my 9-year-old with Kiro"
slug: renaissance-dad-building-an-agentic-learning-app-for-my-9
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 17
published_at: 2026-12-14T10:42:00Z
video_id: FL_a3gdQ-Bw
url: https://www.youtube.com/watch?v=FL_a3gdQ-Bw
youtube_url: https://www.youtube.com/watch?v=FL_a3gdQ-Bw
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "agentic ai", "amazon bedrock", "architecture", "artificial intelligence", "com342", "developer / engineer", "generative ai", "it professional", "kiro", "re:invent 2026", "solution / systems architect", "sylvain bruas", "tech for impact"]
topics: ["Agents & orchestration", "Multimodal, vision, speech & robotics", "Science, healthcare & applied ML"]
transcript: true
---

# Renaissance Dad: building an agentic learning app for my 9-year-old with Kiro

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `17 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#agentic ai` `#amazon bedrock` `#architecture` `#artificial intelligence` `#com342` `#developer / engineer` `#generative ai` `#it professional` `#kiro` `#re:invent 2026` `#solution / systems architect` `#sylvain bruas` `#tech for impact`

[Watch the recording](https://www.youtube.com/watch?v=FL_a3gdQ-Bw) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Werner Vogels told us to become Renaissance Developers — curious polymaths who blend disciplines and own what they build. I took it literally: as a dad, I used Kiro and agentic AI to build a learning app that helps my 9-year-old practice math and school lessons. In this session, I'll share the full architecture: an OCR agent that imports exercises from photos of school notebooks, an adaptive agent that personalizes difficulty, and a coaching agent that guides instead of correcting. We'll deep-dive into multi-agent orchestration patterns, vision model integration, spec-driven development with Kiro, and the guardrails required when your end user is a child. Attendees will leave with reusable agentic patterns applicable far beyond education.

## Transcript

*2,056 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=0s)** Hello. I'm happy to be here today to present the application I've created for my daughter. So I will begin by covering the origin of the project, and I will show you how Kiro helped me to accelerate the creation process. Thanks to the agent, we were able to support our daughter even more efficiently. Finally, I will share the key lessons I've learned through the development of this tool. So, it started in July last year. I was on vacation, spending way too much drink experiencing mass problems for my daughter. Honestly, I'd rather stay in the pool a bit longer or with a cocktail in my hand like some of you today.

**[0:53](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=53s)** And then Kiro came out, a new Heidi with Ayal. Hmm, okay, that's a sign. I give the tool a try and try to build a wave app that will not regenerate much exercise for my loader. That was the beginning of the story. Over time, new exercises, lesson to add, but always the same problem, time. How can I create content, where the exercises and track progress efficiently? Let me introduce to Tia, my customer. She's like an angel, right? But when it comes to getting new features into the app, she's a real little devil.

**[1:43](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=103s)** Here you can see the phrases I heard far too often. I need more exercise, I forgot my notebook, et cetera. She needs content that's interesting, but not too hard so she doesn't get discouraged but with enough challenge to push her out of her comfort zone and help her progress it should also work as a backup when she forgets her lessons or expect concepts in a different way Does she revenge you your own kids? It's time to introduce myself. My name is Sylvain Reuss. I have been working as an Adolesal solution

**[2:30](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=150s)** architect at Teamwork for over 10 years. I work with all kinds of customers from start-ups to large enterprises across a large range of subjects like healthcare, transportation and even video games. I'm naturally curious and I love sharing what I've learned. That's why I'm here today and it's what pushed me to become an AWS community builder and also an AWS ambassador. I also teach in an Android school in France, so I understand well the need to find the right way to help my student progress. Generative AI is opening new doors for me to learn and to create. I hope by the end of this talk you will

**[3:22](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=202s)** be convinced that we can use this tool outside of our work once we left the office. So let me show you the project. We have the main page with a title by the subject, along with a link to the page that lists all the lessons. For each subject, we have several exercises. You need to be authenticated to access this website, which is protected by Amazon Cognito. For each exercise, we have between 10 and 20 random questions with time-challenge mode. To review or dig deeper into the lessons, we can display cards with color-coded zone to get learning purple for what you need to know, green for example,

**[4:10](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=250s)** and red for common pitfalls, and so on. As usual, I get interrupted when I'm walking. A new day, a new request, and a very tight deadline. So I need some help to move fast. And Kiro is here to solve this problem. I'm going to ask it to take information from the exercises in my doctor books. For the first version, I worked on Prompt to guide Kiro. It has to take several roles at once. teachers to validate the educational contents, psychologists to make sure that the exercises and

**[5:00](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=300s)** lessons are built around maximizing motivation, designing and encouraging consolidating feedback, conveying that making mistakes is normal and part of the learning, learning to manage stress also because it's a challenge for me and also for my daughter. The problem with the first version is that you don't really know how the point is going to be interpreted and whether it will properly take the roles you ask it to. Thanks to Supergent, introduced in February, we can separate the main logic from what the teacher and the psychologist. I even added an UI and UX designer to make the app even more appealing for my daughter.

**[5:50](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=350s)** Kilro handles the first step of OCR. Then, there is a question file it delegates to a pool of agents. This way, we make sure each role is played by a different entity. We can configure the model used for each agent to optimize cost and give each one specific tools depending on its needs. This version is better, but it's not easy to control who steps in and when. So in September, Kiro introduced workflows. We can now define how steps are changed together in series or in parallel. We have full control over the orchestration, a bit like in our CICD pipelines. So, a first SIR step, followed

**[6:42](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=402s)** by a review by the teachers, which then will be read by the psychologists, who refine the objectives. Then we move to the technical side, putting an architect to work to keep the app consistent and aligned with the best processes. In parallel, the UX designer looks for efficiency at the interface level, so the app stays easy to use. Once the technical certifications are ready, we move to the development and testing files, still with agents focused on their own roles. My daughter's well-being stays at the center, so the psychologist sign off on the implementation and send feedback to the developer if, in his view, the resistance lives up with expectations.

**[7:32](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=452s)** The whole process is now clear and trustable. One thing I particularly like is having the workflow in a separate screen. They are not lost inside the sessions like in the previous version with Subagent. We get a really clean presentation, as you can see on the left of the screen. Workflows are JSON files in the .kiro directory, so it's quite easy to edit and track with your version tools. This time, it's my wife. She voices the worries we both share, the ones I tend to keep bottled up inside. How can I give her reliable information to put her fear to rest and free us up to our

**[8:24](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=504s)** energy toward what is good for the family? I explored the idea of agents deployed on my own Anurisa account and how they can work automously to take some of the load offers. Like us, the agents need data to make good decisions. So I set up a nice and controlled tracking system to have the data even when we are offline, like in a plane, for example. We capture everything we need to be accurate as possible. The score, the time to answer, when the exercises were done, and so we can access consistency, etc. To keep costs down, and since this app is for family use, I went with a serverless model

**[9:15](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=555s)** backed by an Amazon the INEMO DB database. From this data, I asked my agent to create a weekly report that gave me a summary of the week and compared it to the previous one. It also recommends points to focus on for the following week to optimize my daughter's learning. To generate this report, I deployed the following architecture. First, a Lambda is invoked by Ebenridge or manually if you want a custom report. This Lambda receives the report configuration and the child ID. Maybe I will have another child. And sends them to my agent, which is

**[10:04](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=604s)** deployed on Amazon Bedrock Agent Code. I choose a sound framework to build my agent because I've made this before. but you can use another one like LandWeft, for example. I gave my agent several tools so it can, among other things, interact with my data in DynamoDB. Amazon Bedrock model is used to decomple the agent from the model. I keep a consistent API even if I switch models. I can even plug into an AI gateway, like LightLM for example, with minimal effort. So how much this application cost me?

**[10:56](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=656s)** To be honest, the equivalent of a few coffees. I launched a very large lesson with several pages of contents, two quizzes with over 1,800 lines of codes and it cost me less than two dollars. Every month, my operating bill for this project stays under three dollars. All of this is possible thanks to an optimized architecture, project rules, steering, and agile kept under control. It's an end-to-end serverless architecture so I only pay for what I use. I've been working on this project for nearly a year and a half, mainly when the need for new exercises arises.

**[11:49](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=709s)** And the longest operation for me is providing the input images, the example, and the agent will create all the contents. While my agents are working, I can take care of other tasks and doing some good things with my daughter. For new features, like gamification, I mainly work on the requirements, functional tests, and performance. Once that's got it rich, I look more closely to the architecture, if necessary, the code, which is becoming rare since the agent followed my series and with Kiro memory. I've built other modules around gamification and

**[12:42](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=762s)** automatic generation of work plans. They work in a similar way as the module I just showed you. To wrap up, I'm going to walk through the current architecture and share what I've learned through this journey. So I started with the classic static website self -servefront with authentication under Amazon Cognito. Everything is infrastructure as code and deployed with CICD. The goal is to deliver an MVP to free uptime and make progress on other features. The second module focus on observability and data collection. The project is a thing to be mature, adoption is good by my lawyer and it's time to make sure everything is done properly.

**[13:30](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=810s)** Here again we are using classic approach for event invidiation. The workload stays fairly simple given the amount of data. We send data directly to the database with fairly light processing upstream. If traffic grows and app is turned for example to a SaaS, we need to protect the the database by adding for example an Amazon Kinesis in front of it for intermediate event storage. The choice of serverless in this design wasn't oriented by scalability but mainly by the final optimization these technologies allow for small projects. Security is job zero and I review the app at the best practices with the help of my architect agent. The last family of modules

**[14:20](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=860s)** is related to the adjuncts. Here we find the lambda that expresses the essential information so the adjunct can go and fetch the data relevant to the task. We decouple the adjuncts from the models so they can evolve at their own pace and give ourselves the ability to compare models' performance for each task. The adjuncts react on its tools to interact with the world, mainly with the address landing zone. If I had to take away just a few points from this adventure, I would focus on the following. First, requirements and functional ideas are the real value of your project because agents can't identify the problem like you can do. The second point is aim today at all non-critical

**[15:13](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=913s)** and time-consuming tasks to agents and your value is guiding them to the right solution. Be agile and use new features. The Kuro and Amazon Bedrock themes are constantly innovative as you have seen the last weeks. And the last point, which is for me one of the most The most important is you can't leave your agent unsupervised. You remain responsible for what they do and for their impact on your children. They can, for example, write lists that include incorrect content put from the web. The last part and the most important

**[16:05](https://www.youtube.com/watch?v=FL_a3gdQ-Bw&t=965s)** for me is the time we can save and we can spend it on what is really important for us. my daughter, the family, and have fun. So thank you all for coming today. I hope I convinced you that Generative AI can help us event outside of war. So have a great week. Enjoy the event. Thanks.
