---
id: mTlfhStD3VE
title: "If the LLM Can't Find You, You Don't Exist: Discoverability for MCP-Apps and Chat... Vincent McLeese"
slug: if-the-llm-can-t-find-you-you-don-t-exist-discoverability
conference: mcp-dev-summit
conference_name: "MCP Dev Summit"
category: "Practitioner AI conferences"
edition: "MCP Dev Summit NA 2026"
year: 2026
speakers: ["Vincent McLeese"]
channel: "Agentic AI Foundation"
duration_min: 19
published_at: 2026-04-13T23:18:17Z
video_id: mTlfhStD3VE
url: https://www.youtube.com/watch?v=mTlfhStD3VE
youtube_url: https://www.youtube.com/watch?v=mTlfhStD3VE
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# If the LLM Can't Find You, You Don't Exist: Discoverability for MCP-Apps and Chat... Vincent McLeese

**Vincent McLeese**

`MCP Dev Summit` · `MCP Dev Summit NA 2026` · `2026` · `19 min`

[Watch the recording](https://www.youtube.com/watch?v=mTlfhStD3VE) · [Conference site](https://events.linuxfoundation.org/mcp-dev-summit-north-america/)

## Description

If the LLM Can't Find You, You Don't Exist: Discoverability for MCP-Apps and ChatGPT Apps - Vincent McLeese, Ghost Team

The next wave of MCP servers face the same challenge: discoverability. If an LLM doesn't know when to invoke your tool, it doesn't exist. This will compound - ChatGPT has ~80 apps today, but as more LLMs launch app stores and MCP adoption accelerates, there will be millions.

Drawing from research optimizing ChatGPT apps since launch, this talk reveals metadata patterns that determine whether AI systems surface your tools - principles that apply directly to MCP server development.

What I'll cover:
- Two-channel discovery: How static search (registries i.e. ChatGPT's App Store) and dynamic invocation (LLM tool selection) require different optimization strategies.

- How LLMs read metadata: How tool names, descriptions, and parameters shape invocation decisions.

- The golden prompt set: Testing methodology using direct, indirect, and negative prompts to measure recall and precision.

- What converts: Fixed templates, workflow handoffs, context preservation vs anti-patterns that fail.

- Measuring success: Citation tracking, false positive monitoring, and iteration loops that compound discoverability gains.

## Transcript

*2,890 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=mTlfhStD3VE&t=0s)** All right, last talk of the day. Um I think it'll be a fun talk. We're going to talk about discoverability of ChatGPT apps, MCP apps, and I apologize in advance. I'll probably use those terms a bit interchangeably. Quickly about who I am, who we are. I'm Victor Meaklim. I'm CTO and co-founder of Ghost Team. We're a development studio and agency, and we design build ChatGPT apps, MCP apps for mostly enterprise clients. We're also building a platform called app discoverability. Uh once you submit your app, what then? So, today we're going to share a little bit about some of our thinking and what

**[0:48](https://www.youtube.com/watch?v=mTlfhStD3VE&t=48s)** we've been doing on the app discoverability side. So if Who here has submitted a ChatGPT app or a Claude app? I'm curious. See who in the room. Uh good. Couple of you guys. So, if you haven't yet, project yourself in the future. You have developed a a killer use case. You've tested it. You've gone through the submission process. You got it submitted. It's live right? Uh What then? You get it discovered. You want users to use it, right? Okay, great. So, they just come, right? That's it. You just wait around and a bunch of users come. Yeah, that's how discoverability works. Well,

**[1:35](https://www.youtube.com/watch?v=mTlfhStD3VE&t=95s)** once you go live, it's actually a black box. You're going to be blind on so many important questions like are the people that I'm targeting my app to prompting and are my apps or the tools that target those prompts being recommended? Um is an LLM choosing my app and my tools over other similar apps and tools? So, all of these kinds of stuff you have no idea. So, we journeyed a little bit into this black box as best as we could. We sent one of our ghosts and we did a thorough analysis of 148 live ChatGPT apps. And we did over 15,000 simulations, all kinds of prompts. And what we want to do today is try to give you a little bit of light, a little

**[2:23](https://www.youtube.com/watch?v=mTlfhStD3VE&t=143s)** bit of insight into some of this black box so that once you have your own MCP app live, you have a few tools or a few ideas to start to think about how can I optimize? How can I make sure that what I built actually gets to discovered and actually gets used? And we're going to do this by sharing our three discoverability foundations, live LLM monitoring, conversational testing, and continuous optimization. So, we're going to get into these three, uh but first and I'm sorry if you've already had this like five times today. I'll be very brief, but I want to make sure we're all a little bit on the same page. A very quick MCP app recap. So, the MCP app protocol has been adopted by major LLMs and over a billion users are using these LLM clients every single month.

**[3:12](https://www.youtube.com/watch?v=mTlfhStD3VE&t=192s)** Right? So, uh what are we talking about? Like 10% of the the planet's population? Um I actually don't know what the planet's population is now. Anyways, this is getting noticed. Uh in the last few months we've seen a huge uptick of MCP apps, a lot of ChatGPT apps, but also Cloud MCP apps with over 600 now that we're tracking on our app discoverability platform. And these are big brands. Uh this is really taking notice. A lot of brands want to get in on the ground floor because the potential of this distribution channel is gigantic. So, what does this enable? Why why is MCP apps interesting? Brands or companies or developers, if you want to create a game, you can now

**[4:02](https://www.youtube.com/watch?v=mTlfhStD3VE&t=242s)** surface a controlled experience based off of prompts. So, an obvious one is show me a hotel. The model does a little bit of reasoning, decides, "Okay, I want to call a tool." And surfaces a booking.com app. Why, right? Why would it do that? So, that is where we start to get into the discoverability aspect. Why does the prompt lead to the model to call a tool? Uh why would that tool then surface a specific widget? And various clients are doing different flavors of discoverability at the moment. OpenAI, and maybe you played around with it, you would need to go to their app store, you need to actively connect. Then you need to mention.

**[4:50](https://www.youtube.com/watch?v=mTlfhStD3VE&t=290s)** Claude makes it a little bit easier, you just connect, you don't need to mention, so the model's actually reasoning and surfacing apps that you've already connected to. Um Copilot, Microsoft Copilot, they're very early, uh but they're actually testing fully organic discoverability at the moment with a couple of MCP apps where you do not need to connect and you don't even need to mention. So, you say, "I want to learn something." And then a Coursera app might pop up. And this is the expected direction that MCP client LLM clients will go into in the future, and this is also what makes this distribution channel very interesting for a lot of MCP app builders because you want your what you created to be also organically discovered based on the intents in the moments that matter. So,

**[5:38](https://www.youtube.com/watch?v=mTlfhStD3VE&t=338s)** for the rest of this talk, I want to project ourselves a little bit into the future and work on the assumption that this is the direction that is going to go. So, what type of challenges, what kind of uh problems are we going to face when we're really facing an organic um discovery with MCP apps? And here we're going to talk about the discoverability problem. And in our analysis, I think one very one big fact that I want to share and kind of build this narrative around is that 14% of the time ChatGPT apps did not invoke for their really obvious and direct prompts. This is huge. So, one in seven times. Can you imagine if you had a website and one in seven times the

**[6:25](https://www.youtube.com/watch?v=mTlfhStD3VE&t=385s)** website just didn't load? Right? Uh So, this kind of this is kind of like a starting point of where we want to look at for when we're talking about discoverability so that we can get more insight and start to understand really how are we going to make MCP apps that are kind of winning. So, it really just starts with live LLM monitoring. This is the first of the three uh foundations that are critical for app discoverability. So, you have to be able to answer a couple critical questions. Is the LLM calling tools when users are mentioning your app? What model is the user using when they're calling? Right? So, uh is it ChatGPT 5.3 or something else?

**[7:14](https://www.youtube.com/watch?v=mTlfhStD3VE&t=434s)** Are my tools being chosen over competitors? Or did an update, a system prompt update, or some other kind of update change something? And this is not something you can get from MCP server logs. So, stuff like also geography, uh context, and personalization, all that stuff is invisible to you unless you are doing some sort of live LLM monitoring. And this is very tedious. You have to go into ChatGPT or Claude in do this manually. But it is it is really the only way. So, I'm going to give a few examples of the kinds of things you're missing if you're not actively doing this. One thing we found is that model degrades invocation. So, some the exact same prompt, exact same scenario that works on ChatGPT 5.3, doesn't work for other models. And if you're a free user on ChatGPT

**[8:02](https://www.youtube.com/watch?v=mTlfhStD3VE&t=482s)** after just a couple uh big requests, you hit a usage limit and they degrade they they downgrade you for a while. The free user doesn't even know, but in the meantime they may have a poorer experience with the tools that you've created. Another interesting insight is that even if a user directly mentions your MCP app, doesn't mean that the model will actually invoke your tools. Uh the model loves their own training data. And if they think that they can do a better job or your tool description is really unclear, um they'll ignore it. They can be a little bit stubborn. And this is something you can also easily miss unless you're doing these upstream in-client tests. So, mentioning doesn't even mean invocation per se. So, step one, do live LLM monitoring.

**[8:54](https://www.youtube.com/watch?v=mTlfhStD3VE&t=534s)** Track your invocation rates, know what that means, uh track your mentions versus invocation rates, know what models are performing well, which ones are not, and be prepared to take action. The next step is conversational testing. So, I actually looked at a bit of how I prompt. So, these are real prompts I've made. And I'll say stuff to This is to Claude code. Fix this issue on the dashboard and I'll attach a screenshot. And I'll be like, "No, not that issue." And then I'll say, "No, it's still not fixed. Fix it." And then I'll say something in Dutch about my pension, you know, all in the same conversation. This is how I prompt and I think some of you might be able to relate to this because Opus 4.6 is really good. It just gets stuff done and I totally trust it. It

**[9:41](https://www.youtube.com/watch?v=mTlfhStD3VE&t=581s)** knows when to call tools in the background. So, I've become used to prompting in kind of a pretty poor way. How most teams are now testing MCP apps is a little bit like this. They'll create something called a golden prompt set and it's kind of this hand fits glove perfect prompt testing where you know, the tool is extremely happy because it gets exactly the elicitation that it wants. So, exact airport codes, date, the description of search for available flights is pretty much the search the name of the tool. This is just not realistic and even if you create indirect or negative prompts, you're you're really not getting to how people are actually talking to LLMs. Now, you may be thinking, "Okay, well, these models are very smart. They can

**[10:28](https://www.youtube.com/watch?v=mTlfhStD3VE&t=628s)** probably reason even with poor prompts." We did a little bit of testing and we looked at four different personas. It's a kind of a golden prompt persona, a power user, which is very to the point. They they really use the right words. And then we kind of took steps away to people where they start to get less and less correct. With a a non-technical user, they're using incorrect terms. They're all over the place and very vague. So, we did 5,000 prompts to the same models to see what happens with different personas with different types of prompts and very, very striking 20-point difference between a golden prompt set user and a non-technical user. So, they have the same intense.

**[11:16](https://www.youtube.com/watch?v=mTlfhStD3VE&t=676s)** They just explain it in totally different way. Invocations way down. Wrong tools way up. So, if you're not being understanding how your users are actually prompting, you're not going to get an accurate view of is your app actually being invoked. So, be sure to use actual conversational testing. What I recommend is really think deeply about who your target persona is. Try to create model conversations that are very messy, have Claude extrapolate. Create hundreds. So, that you can really throw a lot of yeah, unclear prompts just to start to understand, okay, are my tools able to capture this? And

**[12:03](https://www.youtube.com/watch?v=mTlfhStD3VE&t=723s)** the last piece is continuous optimization. So one I think Stanford-led research earlier this year found that almost 100% of tools have quality defects. And they found, I think, even half of tools failed to even clearly describe what they're looking at. I think they had a sample set of a couple thousand tools across, I think, not necessarily MCP apps, but just MCP servers in general. And we do a lot of tool descriptions for our clients, and we know how critical every single word can be in a tool description. So, for one MCP app we're doing for Statista, just a single word increased the tool success rate by nearly 6%. So,

**[12:51](https://www.youtube.com/watch?v=mTlfhStD3VE&t=771s)** you have to be extremely diligent, extremely careful when you're crafting these tool descriptions. And when we start to think about organic discoverability, you also have to start thinking about your category. So, don't think in a silo. You have to think comparative to uh let's say you like you're in the travel industry. We did an analysis of six different ChatGPT apps in travel, and we threw increasingly less clear prompts at it. The higher quality the tool descriptions were, the better it did. So, you could see that descriptions that are very clear, you know, this is the Open AI official guidance by the way to start with the use this when and very clear differentiating language on why you should be using this tool outperforms unclear vague tools for apps

**[13:41](https://www.youtube.com/watch?v=mTlfhStD3VE&t=821s)** that have similar purposes. At the end of the day, these tools all want to do the same thing. One very important thing is that this is not a one-time fix. You can't just go in and be like, "Hey, I have the perfect tool description. Works super well. It works with my conversational testing." Because things change, right? The model changes. Um your user behavior changes. Um so it needs to be continuous. You need to think of a cycle. You need to be doing this every few weeks. This cycle of continuous monitoring, continuous improvement and also be looking at how are your competitors doing their tools. Make sure you're you have alerts on. You see if they're updating their tool descriptions and be prepared to react. And

**[14:27](https://www.youtube.com/watch?v=mTlfhStD3VE&t=867s)** the good news is we have seen this before and we have seen this before with SEO. Right? In 2005, we were kind of one-shotting metadata for websites. That's exactly what we're doing now with tool descriptions. We're We're kind of doing our best. We're doing tests and then we submit and then we kind of let go and hope for the best. Well, I think this is a nice peek into the future because now we're doing autonomous agentic-driven SEO, right? Where we're essentially continuously updating and monitoring in a very fast cycle. So this is likely the direction that MCP app discoverability will go in as well. So at Ghost team we're working with coparty loops actually to try to roll up the LLM live monitoring

**[15:15](https://www.youtube.com/watch?v=mTlfhStD3VE&t=915s)** the conversational testing and iterating on the tool metadata to see if we just worded this way or if we add a word here, is that something that is improving that score? So, we either revert or keep so that we can continuously monitor and cycle and get into that continuous optimization flow. So, the takeaway is don't just lock it in and let it go. You have to be very active with your tool better data. You have to constantly be looking at competitors. You have to be looking at invocation rates. Obviously, there's a bit of a limitation. You need to always resubmit. But, for instance, apps on the iOS store is the exact same thing. You just need to get into a cycle and continuously be monitoring this especially as it gets

**[16:03](https://www.youtube.com/watch?v=mTlfhStD3VE&t=963s)** more crowded on the playing field and you want to win those organic prompt discoveries. So, that's the talk. Thank you very much. Um we're building out app discoverability to help CP app builders get their app discovered. So, navigating that black box, making sure that they're constantly optimizing their tool descriptions and winning for the target marketing user personas they're targeting. Um we have the LLM monitoring live on our platform. It's in a beta phase. So, if you have a chat GPT app or you're also just curious to start monitoring a chat GPT app to kind of see how it's performing, also maybe see some of the failures, uh feel free to sign up, have a look.

**[16:52](https://www.youtube.com/watch?v=mTlfhStD3VE&t=1012s)** And that's it. So, thank you for attending and think we're ready to to get some drinks, but I'm also happy to answer some question if there's any in the audience. Yeah? So, on chat GPT, is it Is it such a thing as like organic at all? Because I know you mentioned that you have to mention >> So, there the I'll give you the full story. When they first launched, there was organic. So, I even have a I even have some some screen recordings I've made of like I

**[17:39](https://www.youtube.com/watch?v=mTlfhStD3VE&t=1059s)** want to book a flight and then Expedia gets recommended. They have turned this off and there's a couple theories why. One is they're figuring out the technology. Um obviously there is still some challenges with cool tool context and tool loading. There's also was a little bit of critique are they ads or not, right? So, they're figuring out the user experience side. There are some reports where you can on ChatGPT connect and not mention, but it's not consistent. I haven't found a consistent behavior there. So, the dominant pattern I'm seeing there is you have to connect and mention, but we've heard from the OpenAI team that organic discoverability is on the road map. You're welcome.

**[18:29](https://www.youtube.com/watch?v=mTlfhStD3VE&t=1109s)** All right. Thank you very much.
