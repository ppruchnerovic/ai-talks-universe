---
id: shrWlWvZfBY
title: "AI Launchpad 2026: Golden Analytics"
slug: ai-launchpad-2026-golden-analytics
conference: ai-council
conference_name: "AI Council (formerly Data Council)"
category: "Practitioner AI conferences"
edition: "Data Council / AI Council"
year: 2026
speakers: ["Francois Ajenstat"]
channel: "AI Council"
duration_min: 11
published_at: 2026-06-23T22:57:04Z
video_id: shrWlWvZfBY
url: https://www.youtube.com/watch?v=shrWlWvZfBY
youtube_url: https://www.youtube.com/watch?v=shrWlWvZfBY
tags: ["AI"]
topics: ["Classic ML & data science", "Enterprise adoption & strategy"]
transcript: true
---

# AI Launchpad 2026: Golden Analytics

**Francois Ajenstat**

`AI Council (formerly Data Council)` · `Data Council / AI Council` · `2026` · `11 min`

`#AI`

[Watch the recording](https://www.youtube.com/watch?v=shrWlWvZfBY) · [Conference site](https://www.aicouncil.com/)

## Description

Golden Analytics is an AI-native business intelligence (BI) platform designed to automate mechanical data tasks like data prep, visualization, and presentation generation

SPEAKER:
Francois Ajenstat - Founder & CEO, Golden Analytics

👉 Sign up for our "No BS" Newsletter to get the latest technical data & AI content: https://aicouncil.com/newsletter

ABOUT AI COUNCIL:
AI Council brings together the brightest minds in data to share industry knowledge, technical architectures and best practices in building cutting edge data & AI systems and tools.

FIND US:
X: https://x.com/aicouncilconf

## Transcript

*1,781 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=shrWlWvZfBY&t=0s)** Well, hi everybody. Uh my name's Francois Ajenstat. I'm the founder and CEO of Golden Analytics. And our mission at Golden is to make everyone extraordinary with data. A little bit about me, I've been in the data space now for over over 30 years, or almost 30 years, I should say. I was the chief product of officer of Amplitude, chief product officer of Tableau from the startup days all the way to the acquisition. I've worked in SQL Server, in Excel, and in Cognos. And so I've lived the data problem. But after 30 years of promises of empowering people with data, unfortunately, we're still failing. If you think about data as potential, organizations are collecting more and more data than ever before, and that's incredible potential, which is why we have completely re-architected the data

**[0:48](https://www.youtube.com/watch?v=shrWlWvZfBY&t=48s)** stack over the last few years. But on the insights front, we're lacking. That's the real opportunity. But the tools today are just fundamentally broken. The tools that people get to use data with just don't work. They require specialized skills, they're complicated, they're inflexible, they're expensive, they're just dated. It's time for a new revolution in data. And if you think about that, the state of the art in the data tooling space, and when I talk about data here, talk about the experience lay- layer. How do people consume data? Well, we've had our first generation of tools, Cognos, Business Objects, Microsoft. I used to work at Cognos back in that day. They were built for IT building reports for the business.

**[1:37](https://www.youtube.com/watch?v=shrWlWvZfBY&t=97s)** Well, that became that went the way of the dodo bird. Where the gen two era of analytics came in with self-service tools, Tableau, Power BI, Looker, QlikView, really ushered in a new way of working with data. But since ChatGPT came out, what did the vendors do? They started bolting bolting on AI to their platforms and it just doesn't work. So, it's time for a new era of analytics, which I like to call the golden era of analytics. Now, with golden analytics, we're all about making people extraordinary with data. We want to bring data to everyone. And the way we do that is by providing an AI-native solution. We use the LLM as our silicon. We exploit the LLMs to

**[2:26](https://www.youtube.com/watch?v=shrWlWvZfBY&t=146s)** build experiences for data. You can go from question to answer in seconds. You don't have to prompt it, you just connect and the insights come to you. And our customers say that it feels like magic, but it works like an analyst and you'll see that in the demo. And And it's not just about analyzing data, it's about turning data into beautiful, impactful data stories. All right, enough slides. Do you guys want to see it? I need more. You know, when you're the first one, you need encouragement. It's really intimidating to be up front. Okay, here we are in Golden. I'm going to start by starting an analysis. Now, in data, you always have to start with data. Obviously, we can connect to Snowflake Databricks BigQuery Redshift, etc. You can connect to

**[3:14](https://www.youtube.com/watch?v=shrWlWvZfBY&t=194s)** parquet files, JSON, XML. In my case, I'm just going to connect to this e-commerce data set. Now, when you connect in most tools, you end up on a blank canvas and you're told, "Good luck. You figure out what to do." With Golden, we flip it on its head. You start with what I call the discover page. The discover page describes what this data is about. It highlights the questions you could answer from this data set. We do this automatically with all data sets. We pull out insights automatically without the user having to do any work. In In data set, you can see standard class shipping dominates at 60% or West region leads at 31.9%. There are no dead ends. From every insight, you can go and explore that

**[4:01](https://www.youtube.com/watch?v=shrWlWvZfBY&t=241s)** data very quickly. We also suggest different ways of visualizing that data. These are pretty interesting. I can select one. I can select all. Let's go ahead and build a dashboard. Click. Two clicks, we built a full dashboard. To do this in any other tool would probably require 40 clicks, a specialized course uh to figure it out. We do it in two clicks. No prompting, instant insights, very fast. But one of the core principles in what you're seeing here is what I call a slider of autonomy. Everything is powered by AI, but you're in control. You can dial up or down how much AI you want to use. So obviously this was all built using AI, but I can continue to prompt and say, "Can you add region to the sales trend?"

**[4:51](https://www.youtube.com/watch?v=shrWlWvZfBY&t=291s)** We're not going to reprompt the whole thing. It knows sales trend and it brought it here. I can then go in and say, "Actually, I did it in the wrong spot actually." I can manually go in and change it and boom, there we go. So you have AI generation, you have manual intervention. You're in control. There are no black boxes with Golden. And of course, if this is not the layout you wanted, we've auto generate different style inspirations. Maybe I want a corporate executive report or editorial or mental bento box. I can reorganize it in different ways. You're like vibing with the data, experiencing the data in different ways. This is a whole new experience for data. But let's go backwards for a second. What did we actually build?

**[5:40](https://www.youtube.com/watch?v=shrWlWvZfBY&t=340s)** When we connected to our data set, well, we connected so we can build relationships automatically. So you have a semantic layer, we bring that in. We then discover the data, the questions, the insights, the suggested visualizations. But, what are the next things you do in data? You prepare the data. So, we have that built in. You analyze the data, and then you communicate the data. Every surface is built with the slider of autonomy. So, let's say for instance, we're looking at this data set, and there's a problem. Yeah, we didn't want a standard class. What do you do? Well, we'll call this the AI class. One click, you're done. What if I wanted to split customer name into first name and last name? What's the formula for that?

**[6:29](https://www.youtube.com/watch?v=shrWlWvZfBY&t=389s)** As a user, I don't know, and I don't care. I just can go in and say, pull out first and last name. And the LLM will figure out what the right calculation is, how to interpret it, and split. Boom, you're done. What if I don't know what calculations to add or additional fields? It goes in, and it suggests new fields to put in. Profit margin, days to ship, net sales. It learns from the data, from the domain, and it brings that in. Now, every time I do an operation, there's always safety involved. You'll see this history that's available. I call this a time machine. So, you can go back in time and see what the data looked like at different phases. Boom, boom, boom. And if this is

**[7:17](https://www.youtube.com/watch?v=shrWlWvZfBY&t=437s)** something you like, you can save it as a recipe. Call that a skill in the new world. But, now you can play that back, and the system learns. You also have a data dictionary, so you can import contacts, bring in catalogs, bring in semantics automatically. Now that we have the data in the right shape, we can start asking questions of our data. There's different ways of doing that. Obviously, you you type in, cuz everybody loves to chat. But, I can go in and just double-click and engage with the data, too. At every point, there's always AI helping me. It suggests different visualizations. It suggests the next best step to take. So, imagine you had the best analyst at your side, what would they do? Well, with Golden, we've got one built in. Says, "Hey, you should break it down

**[8:05](https://www.youtube.com/watch?v=shrWlWvZfBY&t=485s)** by category." Click. What's the next thing it would recommend? You should uh analyze it by region or look at trend over time. I can keep on going forward. And of course, just like before, we have a time machine for our data, so we can always go backwards, forward, and every time you make a change, you'll see that history come through, and you have a visual flow for how your user has navigated through the data. It's all intuitive, but the AI is always there for you. So, it'll suggest some insights if you're lost. Boom, brings that in automatically for you. I can go and explore any of these insights and move forward. So, we've seen connecting, discovering, preparing, analyzing. The last step is communicating with data. And yes, a lot

**[8:54](https://www.youtube.com/watch?v=shrWlWvZfBY&t=534s)** of people might want to build dashboards, but there's lots of different ways of communicating with data. Everything is dynamic. It suggests different ways of communicating. Say, create an executive sales and profitability overview. I can choose how I want to do it. But, behind the scenes, we build out essentially a prompt that directs the system how to do that. The user doesn't have to write the prompt, but we expose the prompt, so you can go forward. So, if we were to say, "Make me sound like a pirate." If I could spell. There we go. I'll now generate the dashboard, and dynamically, it will display that data for you. And remember, you're always in control. I can add additional data. We'll add in

**[9:44](https://www.youtube.com/watch?v=shrWlWvZfBY&t=584s)** state and province in here. Boom. I can choose different story inspirations. What if I don't even know what I want? The system creates the stories for you. There's one on profitability paradox, the regional growth pulse, the hidden efficiency machine. Uh I like this first one. Let's pick it up. Let's create a new sheet. And boom. It starts creating that in front of you. So, consider everything that we have done. We've connected to some data. We got some insights. We visualized it in different ways. We prepared it. We analyzed it. We communicated it. All in one brand new experience with data. Everything is powered by the LLM. We don't just use one LLM. We use all the LLMs. We exploit the different models.

**[10:32](https://www.youtube.com/watch?v=shrWlWvZfBY&t=632s)** We have lots of prompts to bring that forward. And of course, all of this can be exposed as an MCP. It's all right there. So, this is golden. This is how we are working to make everyone extraordinary with data. And you can sign up and join the golden era of analytics at goldenanalytics.com. Thank you very much.
