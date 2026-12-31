---
id: z78zu6pl5j4
title: "Cents and Sensibility: Cost Aware Practices for Tool Calling Agents - Erica Hughberg, Tetrate"
slug: cents-and-sensibility-cost-aware-practices-for-tool-calling
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Erica Hughberg"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 10
published_at: 2026-11-20T01:43:31Z
video_id: z78zu6pl5j4
url: https://www.youtube.com/watch?v=z78zu6pl5j4
youtube_url: https://www.youtube.com/watch?v=z78zu6pl5j4
tags: []
topics: ["Agents & orchestration"]
transcript: true
---

# Cents and Sensibility: Cost Aware Practices for Tool Calling Agents - Erica Hughberg, Tetrate

**Erica Hughberg**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `10 min`

[Watch the recording](https://www.youtube.com/watch?v=z78zu6pl5j4) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Cents and Sensibility: Cost Aware Practices for Tool Calling Agents - Erica Hughberg, Tetrate

Every team making LLM calls hits the same wall. Rate limits are measured in requests or tokens, but the people paying the bill care about dollars.

Tool-calling agents can quickly spend dollars through iterations and context growth. A short burst of expensive model calls can blow a budget while sitting comfortably under a token quota. Neither requests nor tokens are a stable unit of cost. A token is priced differently across models, inputs, outputs, and cached contexts.

This talk explores the latest practices for cutting tool-calling spend, what it takes to set limits in real currency enforced where the traffic actually flows, and how a policy that understands model pricing turns “requests per second” into something a budget owner recognizes: dollars per team per day.

Attendees leave with a mental model for cost-based rate limiting that they can take to any AI gateway or proxy.

## Transcript

*1,674 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=z78zu6pl5j4&t=0s)** Welcome to sense and sensibility, who we hopefully have either sense or sensibility. One of the two would be great. And uh this is a little tale of tokens, budgets, and the gateway that hopefully keeps the ledger, if we're lucky. And now we're going to see if this clicker works. Is it this button? No. That button? Ah, we moved forward. Fantastic. Now I've navigated the clicker. So I'm going to just step back before the AI era for a moment because I used to work in fintech and it was the problem when I did so. I was responsible for something called a portfolio analysis API and it was tricky, you see, to cost or charge correctly for that. Imagine a portfolio of 10

**[0:50](https://www.youtube.com/watch?v=z78zu6pl5j4&t=50s)** US stock holdings and you wanted to analyze the last month's performance. Easy, cheapest chips. Well, our clients figured out that we charged them for number of requests. So they were like, well what wait a minute. We just make one massive portfolio and we send one massive request to analyze it for a really big No, that was genuinely some multinational multi-asset portfolios that needed years of analyzing. And that cost a lot of money and our servers were on fire. Those cloud bills Well, the number of requests in our cloud bills were not properly aligned. So then it seemed like the AI era brought a solution to our problems, tokens. We can now measure maybe. I say tokens here because we're not only talking about

**[1:37](https://www.youtube.com/watch?v=z78zu6pl5j4&t=97s)** tokens in the sense of the tokenization token, but we could People got used to the idea that we could charge them not per request, but by a different unit. The only problem was that when we looked at AI, tokens and tokens ain't the same. Not every token cost the same, not even using the same model, just to mess with you. Now we click the right button. No, we click the wrong Look, I thought I got accustomed to this. We're going to talk about some lessons that maybe seem obvious, learned, or maybe they're new to you. But there are lessons that I'm going to share. There tools you shouldn't give your agent. And sometimes why the cheaper model can end up costing you more. And when to call a grande, greater, better model. And make sure your exams or your evals actually come with a price tag.

**[2:27](https://www.youtube.com/watch?v=z78zu6pl5j4&t=147s)** And lastly, the gatekeeper's ledger. So I think I'm pretty good at maths, but maths got really hard. As I said, we thought this whole like requests cost you bought 10,000 a million requests per month and you could go off and have fun. That was in the old API. [sighs] Was called like the you turn to your APIs into like a business thing. Then things everyone wanted to sell APIs at one point. But yes, so then tokens became a it depends question because what the model changes it, the provider changes it. Are they cashed? Well, that'd be good. Are they in input tokens or output tokens? And [sighs and gasps] which also like are we having like a high reasoning or not high reasoning and

**[3:15](https://www.youtube.com/watch?v=z78zu6pl5j4&t=195s)** all the different things is called the high effort, low effort. And yeah, maths got complicated and I can imagine it got quite complicated at the gateway level as well. But just for an illustrative point here, I'm sticking to one provider in this little graph because I thought about throwing in a different provider and suddenly it got really complicated because all providers don't work the same. But if we just look at one provider, you can see that there's a variation in just some of the simplest things we're looking at, cashed, non-cashed input tokens and the output tokens change price and to be fair, there's so many more levels, levels to pull. And a little fun fact that I learned quite recently I should have paid attention to was that when you get over 100,000 tokens on haiku

**[4:02](https://www.youtube.com/watch?v=z78zu6pl5j4&t=242s)** 5.5 suddenly the cost goes up dramatically. But [gasps] I just want to talk about the budget problem and budgets is counted in dollars not in tokens. Why is this important to me? Because two years ago here in Salt Lake City actually we announced the Envoy AI Gateway project and one of the key things we were doing back then was counting tokens. But quite quickly we realized if you think about the request as you go into the supermarket and your tokens is maybe what you put in the cart. So imagine you pick up your like wonderful like organic bananas versus your bog standard bananas. They look like bananas both of them.

**[4:48](https://www.youtube.com/watch?v=z78zu6pl5j4&t=288s)** But when you get to the till they cost differently. So at the end of the day different dollars and if you want you can think about your tokens that way. We're clicking the right button. So let's get in to some of our lessons. Do not give agents tools and only when they need them because agents pay for their whole conversation every turn in tokens. And this is the important part. It's in tokens but in dollars. I just wanted to overlay this little line here because if you properly leverage the cash into tokens suddenly it doesn't run away so badly. Sounds obvious but it's wonderful really. And to just set us into this we're on the same page and we talk about

**[5:36](https://www.youtube.com/watch?v=z78zu6pl5j4&t=336s)** things. I think one of the most important things to think about is the session [laughter] because we have the agent and the model. I personally like the idea of keeping the same model per session. We can talk about how we break up sessions but that's how you can make the most out of the caching. And so lesson one, the tools you shouldn't give. So there are different approaches to minimizing tool token usage like search tools, instead of preloading them. So, some Anthropic did reported they like were able to save 77,000 tokens to they saved them by getting them into under nine because they used search tools instead. Another option is scripting and I think this is what we

**[6:27](https://www.youtube.com/watch?v=z78zu6pl5j4&t=387s)** also call like the code mode. Cloudflare I think coined that term. And lastly, just use the cache in. Well, not just, but that's a really important thing. Lesson two. This is where things can get more more expensive if you do not watch out. And this is when you switch mid session. You want to keep your cache warm. I think one of the biggest mistakes I've seen in some attempts of auto choosing a model is like this switching mid session. So, here's a bit more of an illustrative point because you can end up spending more money by switching to say hike to mid task. But then you also thought why would you ever do that Erica? Opus is the smartest, so why would you scale go

**[7:15](https://www.youtube.com/watch?v=z78zu6pl5j4&t=435s)** down? Yes, that's correct. Start cheap and only escalate on failure. So, it's better you start on Haiku and move up to Sonnet or Opus for example. What's really fun is that Anthropic has actually tested this themselves. I talk about a lot about Anthropic, but this applies largely to all the providers. I know that I'm running over time, so I'm speeding up a little. And [laughter] their fourth lesson, ask what the correct answer costs when you do your evals. Make sure that you don't just look at how cheap it was or how many tokens were used because test your entire setup and make sure you evaluate it to that correct outcome that you're after.

**[8:03](https://www.youtube.com/watch?v=z78zu6pl5j4&t=483s)** I think this is really really important in multi-turn agents. And [gasps] you need to price it, budget it, and hand back the receipt. So, now we talk about the gateway here. By the way, if you haven't spotted it, my little choice of artwork is an automaton. I think that's probably the most original little agents we ever had, but I think that's quite cute and funny. But at the gateway, as I said, we started out doing these token counting, and then we learned that the maths were quite complicated. And I want to be fully transparent. This is a continuous working progress that we are doing as a community to make sure because, as I said, the providers keep making things a little bit tricky, and the maths is hard.

**[8:51](https://www.youtube.com/watch?v=z78zu6pl5j4&t=531s)** So, my five lessons for tool calling agents is send less. Like, for example, you can have shorter tool lists. Even that will help you. Only give your agent what it needs. And switch at the sessions. Don't switch mid-task, but also don't escalate down. Why would you do that? Well, I think that's de-escalate. Escalate up on failure, so start on a cheaper model if needed. And price the answer, price the correct correctness. Run your own tests for your own situation. And then enforce that spend at the gateway. One of the most common use cases we see in the agent router project is that people want to set budgets for their teams or their applications or their agents.

**[9:41](https://www.youtube.com/watch?v=z78zu6pl5j4&t=581s)** So, some of the questions that I have here, but I'm going to end over here because where should the model decisions be made? I think this is a question I battle with very often. The agent harness, the agent harness has the idea of the session, and the gateway has the context of what's been going on. And we are at time. So, budget owners pay the bill. They don't speak tokens. They speak dollars. And if you want to connect with me, find me on LinkedIn. I'm quite sociable. and talking to people. The Agent Traitor project that I mentioned and I work for a company called Get Right. So, thank you very much, everyone. And I need to run across the hallway to another talk that I'm giving. Thank you.
