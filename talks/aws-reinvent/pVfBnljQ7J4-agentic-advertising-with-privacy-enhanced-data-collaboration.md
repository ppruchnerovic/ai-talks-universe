---
id: pVfBnljQ7J4
title: "Agentic advertising with privacy-enhanced data collaboration"
slug: agentic-advertising-with-privacy-enhanced-data-collaboration
conference: aws-reinvent
conference_name: "AWS re:Invent"
category: "Vendor events"
edition: "re:Invent 2026 lightning talks"
year: 2026
speakers: []
channel: "AWS Events"
duration_min: 17
published_at: 2026-12-14T11:05:29Z
video_id: pVfBnljQ7J4
url: https://www.youtube.com/watch?v=pVfBnljQ7J4
youtube_url: https://www.youtube.com/watch?v=pVfBnljQ7J4
tags: ["#amazon", "#amazonwebservices", "#aws", "#awsreinvent", "#awsreinvent2026", "300 – advanced", "agentic ai", "artificial intelligence", "developer / engineer", "devops engineer", "ind3339", "industry solutions", "re:invent 2026", "ryan malecky", "zelle steyn"]
topics: ["Agents & orchestration", "Governance, ethics & regulation", "Inference, serving & GPU infra"]
transcript: true
---

# Agentic advertising with privacy-enhanced data collaboration

**Speaker not identified**

`AWS re:Invent` · `re:Invent 2026 lightning talks` · `2026` · `17 min`

`##amazon` `##amazonwebservices` `##aws` `##awsreinvent` `##awsreinvent2026` `#300 – advanced` `#agentic ai` `#artificial intelligence` `#developer / engineer` `#devops engineer` `#ind3339` `#industry solutions` `#re:invent 2026` `#ryan malecky` `#zelle steyn`

[Watch the recording](https://www.youtube.com/watch?v=pVfBnljQ7J4) · [Conference site](https://aws.amazon.com/events/reinvent)

## Description

Programmatic advertising is shifting from rule-based heuristics to autonomous agents that plan, orchestrate, and bid inside the millisecond bidstream. This Lightning Talk shows three AWS building blocks combining into one agentic ad tech stack: multi-agent collaboration on Amazon Bedrock AgentCore for media planning and inventory optimization; ARTF-compliant containers running deep-learning models on NVIDIA Triton and Amazon EKS for real-time bid shading, audience activation, and deal management; and AWS Clean Rooms ML as the trust layer, training lookalike models on collective data without exposing underlying records. Leave with a reference architecture for where inference, orchestration, and privacy all work together.

## Transcript

*1,943 words · source: supa (en, exact timings)*

**[0:01](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=1s)** All right. All right. Thanks. Thanks, everyone, for joining us. I'm Ryan and Zell. We're going to be talking about a little bit of ad tech, a little bit of privacy-enhancing technology, as well as agents. So the run of show, we're going to start, look at the big picture ideas, and then Zelle will be presenting a great demo she's put together. Alright, so just to set this scene, we're going to be using some language that some of you may not be in ad tech, so I'll just explain what we're talking about.

**[0:52](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=52s)** We're going to be using the words buyer and seller a lot, And when we say buyer and seller, what is being bought or sold is the opportunity to show an ad to a consumer, right? And the seller would be, this is, my voice is a bit off time, sorry. The seller would be the owner of this space where that ad would be shown, right? So it could be a web page, it could be an app, it could be a streaming service, right? The buyer would be the platform that buys that ad space for an advertiser and then obviously the advertiser is who's selling the products in the ad, right?

**[1:42](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=102s)** Okay, so this is where the industry is heading right now. agents are starting to plan and optimize campaigns in real time and just like any AI they get better the more they know about what the outcomes were what worked and what didn't however the data the information to know that it doesn't sit with one company all right the buyer knows what it bought it knows the context of the campaign it knows whether or not it won or lost the bid

**[2:31](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=151s)** right but that's pretty much it and then the seller knows what it sold it knows about its inventory and it and basically the same information as the buyer, right? What won and lost, but it also has a little bit more because it knows about the other bidders. And then the advertiser has the really valuable information, right? So the advertiser knows what happened after that ad. They know whether or not a consumer actually purchased something after seeing the ad. So throughout the course of this talk, these are sort of the three building blocks that we're talking about.

**[3:20](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=200s)** So first of all, AWS CleanRooms ML can train your models on the joint data between the advertisers and the buyers and the sellers and measurement providers, etc. They can train your models without that data having to ever leave the accounts of those different parties. And then secondly, what it learns about that when it's retrained, that means now your model in real time can make better decisions, right? So it's actually activating, it's actually acting on that in real time once it's trained. And then third, the concept of this sort of

**[4:13](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=253s)** near real time asynchronous loop where agents can actually tune your strategy. strategy, it can change campaign strategy, and it can essentially put bidding into the right path based on what it's seen from the real-time outcomes. So we're going to talk about a very complex example, but I'm going to oversimplify it that's just for illustration. So, big shading. So, in digital advertising, when an ad shows, most of the time it's opening up an auction, right?

**[5:06](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=306s)** And then the DSPs, who are the buyers, they will bid on that ad space that's being sold right now when an advertiser sets up a campaign in in these systems that the bidding strategy would be based on I need water whatever an advertiser sets that up they will set things like how much how high they're willing to bid and how much one impression is worth for a campaign right but that's like a static setting so that would be the same strategy for all impressions which means that if I said okay I'm willing to pay 25 thousand

**[5:57](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=357s)** 25 dollars for a thousand impressions that's what I'm going to pay, right? So what happens in real time bidding, and I'm just going to go to the end of this animation because I might forget. What happens in bid shading is, yes, it will come back with a bid using that 25, but then the bid shading model will assess the likelihood of that in question converting meaning the consumer actually bought something and then based on that it will lower the bid to just above what it needs to be so that the they win right so in order to actually went too fast

**[6:54](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=414s)** in order to understand what that what that impression is worth and what the likelihood is the DSP will have to join their data with the advertiser data and it's usually by impression ID but it could be something else this is illustrative and that's how they will start to predict the value of an impression. Okay. Now, excuse me. So it's just a kind of visual showing how bit shading works. You can see here that with bit shading, shading by expected value, the advertiser saves. However much that

**[7:44](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=464s)** is, my math is not great but that's essentially the shaded bid which is 1.89 of the value per dollar spent all right now I think you see I noticed me so all right so um but the ultimately the advertisers goal in the end is to again pay the lowest price it can while still winning that bid oh my god thank you all right thanks zell so the goal here the dsp wants to figure out what that right price to bid is and we're going to look at two ways it can figure out what to bid.

**[8:38](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=518s)** First is looking at, in the aggregate, how do you adjust campaign level sitting that apply to every opportunity to buy a path. The other is looking at how you can customize the bid for each particular opportunity, looking at all the nuances, all the data available on an individual basis. Before we get into how, I want to take a look at the data that's involved. There's a lot of steps here. I'm not going to go through them all, but I do want to highlight there's two data sets. One is the data the DSP is

**[9:29](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=569s)** collecting looking at the context of each individual bid opportunity and the other is the data an advertiser ultimately collects on their sales or whatever outcome they're trying to drive. I'll call those the conversion logs. So to do this in a way that doesn't involve sharing potentially sensitive data about consumers and about an organization's overall strategy, we'll use CleanRooms. AWS CleanRooms is a service that allows two or more organizations to bring together their data to generate insights without having to share or copy raw

**[10:23](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=623s)** data. So on one side, the DSP will have their impression logs stored in the Amazon S3 and on the other side the advertiser will have their conversion box. They'll set rules on how that data can be used and when the cleaner runs a query it'll enforce those rules to make sure the privacy of the data is protected. The result of that query will be an aggregate result showing how the campaign is performing. From there those results will be sent to the advertisers account and the advertiser or their agent

**[11:14](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=674s)** will be able to tune how the campaign is performed. The other phase, the individual bid level optimization, will follow the same starting path. You join together the conversion and impression logs and then a model will be trained. that model that's specific to an individual advertiser will then leave the clean room and be used at bid time to adjust up and down the bit. So on to the pretty videos. So first I'll show an example, it's like a visual of bid shading so you can see exactly what happens

**[12:07](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=727s)** in a real-time bid and it does show bid shading and then the second will be showing an actual adaptive bidding agent looking at outcomes and deciding to change course okay all right so I'm not moving my hands right now I'll just talk through this so this is auction theater this is on one of our guidances and it's currently running a bid two times. So it's running through pre-bid and it's running it without bid shading and with bid shading. So you can kind of see the difference here. All right. So with the first one, the DSP bid $25 and that's what it paid. Right. And then the second, this is a little bit too

**[12:56](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=776s)** fast for me, but in a second, after bit shading, 1667, which is negative 33 % of the original bit. And then there's a second scenario that will also run. All right. So in this scenario, there is a setting for the floor, right? So the DSP will decide to bid lower than the floor, I think. And then it'll be capped at what the actual floor is, which is three. There's some other stuff happening there. There's some metrics added to the bid. By the way, what you see here is what the seller knows. That's the bidder on that side. And

**[13:45](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=825s)** in the middle is the bid response. Okay. Now, I think the second, this is the adaptive bidding agent. So the first scenario is large room held at max range. Hopefully you guys can read that. So let me just, this This is not going to the maximum. Any case, so what you see, I'll just explain what's going on here. This is what the agent reasoned over, this result that came back. And the agent decided here to hold at the max. Okay, so I think at this, it was underbidding

**[14:39](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=879s)** and it decided to increase the shade factor. And then in the second scenario, it's also underbidding, oh here, it's changing the shade factor. And then there's a third scenario where it's getting conflicting results, and that's where the adaptive bidding agent will say well I can't fix this by just changing parameters so I need to you need to retrain your models so just to bring it back to where we started um a dsp is going to price or they're going to bid at a lower

**[15:30](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=930s)** price and increase maximize roi uh if they know more about what an impression is worth all right and then Clean Rooms ML is what will let it learn without seeing the advertisers records right so first of all just the three takeaways train where the data stays that means that you can use Clean Rooms ML AWS Clean Rooms ML to train your models without having to move any data. And then keep the bid path self-contained. What that means is keep your model, try to keep your model and your data and your everything you need to make a decision on the same container without dependencies because of latency, right?

**[16:22](https://www.youtube.com/watch?v=pVfBnljQ7J4&t=982s)** And then the third is leverage agents to tune, give them bounce, but let them tune your campaigns and your bidding strategy on your behalf. So the demos that you saw, those are the two solution guidances that were used for that, particularly the first one, which is the genetic bidding on AWS. It's actually called Accelerator Optimized genetic bidding on AWS but you'll see that if you open that QR code. Finally please remember to complete the session survey before forgetting about this talk unless it's going to be a bad review then don't do it.
