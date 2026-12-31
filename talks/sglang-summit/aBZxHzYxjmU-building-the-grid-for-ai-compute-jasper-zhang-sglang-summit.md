---
id: aBZxHzYxjmU
title: "Building the Grid for AI Compute | Jasper Zhang | SGLang Summit 2026"
slug: building-the-grid-for-ai-compute-jasper-zhang-sglang-summit
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Jasper Zhang"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-09T18:33:37Z
video_id: aBZxHzYxjmU
url: https://www.youtube.com/watch?v=aBZxHzYxjmU
youtube_url: https://www.youtube.com/watch?v=aBZxHzYxjmU
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# Building the Grid for AI Compute | Jasper Zhang | SGLang Summit 2026

**Jasper Zhang**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=aBZxHzYxjmU) · [Conference site](https://www.lmsys.org/)

## Description

Jasper Zhang of Hyperbolic compares a GPU cluster to a power plant and asks what it would take to buy compute as easily as electricity. Different chips, networks, and workloads make capacity difficult to exchange. The financing problem is just as important: a provider can own a fully financed cluster and still struggle to keep it busy.

Zhang uses an illustrative B300 cluster to examine utilization and margins, then explains how reselling idle capacity and scheduling jobs across providers could connect the supply to customers.

Chapters
00:00 A grid for AI compute
02:12 Growth in compute demand
03:00 Differences across chips and workloads
05:58 Connecting clusters to customers
06:24 Financing compute and hedging risk
07:36 Economics of a B300 cluster
11:10 Trading idle capacity
14:02 Scheduling work across clouds

Recorded at SGLang Summit 2026 on November 13 at Fort Mason in San Francisco.

## Transcript

*2,558 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=7s)** Yeah, thanks for the introduction. Hey everyone, great to see you guys here. My name is Jasper and I'm excited to be here. We are like a big fan of SGLang community and I guess you already like watch a lot of talks about technology all the stuff but then we wanted to share how we think about the like the compute as a new commodities and utility and how we're going to solve the problems. So yeah, I mean today our topic is about how we are going to build a grid for AI compute. And so so to start with I I can do a quick introduction. So I'm Jasper, I'm the CEO and co-founder of Hyperbolic. My background is in math and quant trading. So I spend like I grew up doing math competitions,

**[0:55](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=55s)** won the at different math competitions and and then went to Peking University for my undergrad graduate highest honor. I and then went to UC Berkeley for my math PhD finishing in two years which made me the fastest person to finish a PhD in the history of Berkeley. And then I worked at Citadel Securities on market making as a quant researchers kind of understand how the market works and I've been building Hyperbolic for four years now. We yeah, so to start with let's start with the analogy. So we we think that compute is the new electricity for AI and GPU clusters are generators and Neo Clouds are power plants. But just like whatever you see on this market, like we

**[1:45](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=105s)** everyone just get stuck with like three-year contracts on compute. But for your house, you don't use that, you don't do that, right? Like, you just tap me to the grid, you don't sign a contract with the power plants, and you will basically just draw whatever electricity that you can and you just pay whatever you need. And so we see there is a big gap here, and we're going to go through the like the the how how we see the analogy between electricity and compute and what are the gaps. And so first, I would say like we can start with the demand. And so I mean probably everyone's here familiar with like all the numbers here, right? Like Open Router just crosses 10 tokens per rate a year, and it's going to continue double every 10 weeks. And across the full stack, there like the enterprise also growing very fast in

**[2:36](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=156s)** terms of the token adoption. But then like even just like for general like AI compute, the the revenue also keep growing very fast across all the hyper scalers and definitely all all the new clouds. And we're starting seeing other use case for like other services required for AI like sandboxing and agents related services. But however, on the other end, we also starting seeing the hardware heterogeneity. And I assume everyone here also very familiar with like there are different chips, architecture and memory design. They're like yeah like the chips designed for specific compute precision and there are also different ways to access compute. So you can sometimes like the supplier will give you like a just an SSH access to

**[3:27](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=207s)** the cluster. Sometimes they will allow you to use API to provision compute. And sometimes they will even give you like out of band management like IPMI, BMC, Redfish. And as we kind of continue growing, as the the market continue growing, it actually getting more and more heterogeneous and fragmented. And so we think there is like also a big problem that we need to solve here. And and then also we also want to like talk a little bit about the the workload. And there you can see a lot of similarity here as well. So for um inference, we think that it's similar to the workload of AC. So you basically have a consistent base base load. But then let's say if the room has a lot of people, then AC is

**[4:15](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=255s)** going to like kind of use more electricity. And then like if there is like just no one's there and it's going to just use the basic uh electricity that it requires. So it's very similar to inference. And then for oven for training, it's basically very close to oven. So basically you have you say like you want to cook this steak for like like an hour and then you just require this amount of electricity. So the same as training, although it's a much bigger size. For agents workload, that kind of sometimes you ask a request and the agent's going to take like some time to finish it, but it's really hard to predict. So it's similar to the lights usage. And and then you also see batch workload that's close to washing machine. And definitely there are a lot

**[5:03](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=303s)** of other different types of workload. And all of them are kind of you can find some analogy and similarity in the electricity space. And so if you kind of think about this like there are so many heterogeneity on the hardware side, but then also the heterogeneity on the usage side. And naturally just like electricity, there's no way that your usage is stable. But if you're going to just rely on three-year contract, five-year contract to support your compute need, then there only there only have you have will have two potential possibilities here. One is you're going to face that the problem that when at the peak demand, you don't have enough compute to support you. Or there's another scenario which is off peak, you don't you have a lot of idle

**[5:51](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=351s)** compute. And I think every AI companies and new cloud starting facing both of these problems. And so we think that just like electricity, the world for compute required a a global compute grid that can connect all the generators, aka neo clouds uh across the world and allowing people to draw compute elastically. And then they whenever they have idle compute, they can also sell it back whenever they don't need it. Um and then we also think that once you starting having the compute grid, the financialization of compute we're going to also starting evolve. Uh right now we see a lot of people publishing pricing index uh for GPU. And also uh CME IC they are

**[6:42](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=402s)** planning to launch uh cash settled derivatives. But if there is no way to connect the physical world with the financial world, then it's really hard to for people to hedge. For example, if you are a company that locked in three-year contract, one of your biggest risks is actually not the price going to go down or go up. It's actually that you don't need the compute at some point and then you don't have ways to liquidate it. And so if you can actually connect uh allowing providing providing the grid as the physical settlement layer for the cash settled instruments, then actually you give people much better ways to hedge the risk. And the same also apply to neo clouds etc. And so we think that having a compute grid is actually fundamental not just to engineer neo clouds, but then also to

**[7:32](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=452s)** the whole GPU financing uh world. In In addition to that um the unit economics also kind of uh is very is matter matters a lot even especially for neo clouds, but I am pretty sure that all the AI companies are also going to face that. So uh as everyone know here um actually I'm curious like how many people here buy GPUs like uh like buy GPU hardware? If yes, then raise your hands. Okay. And then how many people rent GPUs? All right. So uh okay, so only half, then I assume most people are engineers that just use compute. Is that right? Okay, great. So yeah, I mean like so I probably you can view

**[8:19](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=499s)** this as like another angle to looking at the economics. Um so basically if you think about infrastructure, it's actually not just about ARR. Like as a Neo Cloud, the the key metrics is not just about how many contract they close, how many GPU that you sell, it's actually uh what is the margin and the IRR, which is means like the return that you can make uh after you make the investment. And so uh basically if you your utilization is not high, you can even losing money. And even your utilization is high, but then your price is low, then your margin is going to be very very small and that will impact your capital efficiency, which means that there might be some other Neo Clouds that have much higher margin and IRR,

**[9:07](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=547s)** they will be able to raise more money and you gradually your own business is going to die down. And so what we think is having the grid will also help with both. So first uh if let's say your your GPU is sitting idle there and or like your customer default or you sign startups and they don't have money to support to continue paying for the compute, then in this case they the utilization going to be low, but then now you can tap into the grid and being able to generate actual revenue on top of that. In addition to that you starting seeing there there are like actually margin that you can make if you sell short-term on demand compute. Uh but then also on top of that you can also sell uh actually like value-added services like inference. And so having this grid will allowing people to

**[9:55](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=595s)** generate more revenue per GPU hour and therefore they allow them to recycle their cash much faster, which means that they can invest more into building more data centers and GPU clusters. And so yeah, I mean maybe this is what we try to build here. So hyperbolic, we're trying to make compute unified, liquid, and productive. So for AI startups, we'll we'll want it to turn all the fragmented compute into one unified AI cloud. And so it allows people to easily to buy in a very flexible way. They can always manage and orchestrate compute globally. And they can whenever they don't need the compute, they can sell it back to the market.

**[10:42](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=642s)** And then for Neo Clouds, I would say we we play also a very instrumental role here. So we wanted to help them to turn their bare metal GPUs into very productive access and allowing them to maximize their utilization and sell GPU price at a much much higher per hour. So we we kind of build different layers of the technology. We start with building the global compute grid. And so let's just like look at some examples. If you are an inference company, at peak hour you might need 1,000 B300s. But then off peak, you only need 200. And that's like very normal for a lot of use case here nowadays. And so if you just like saying you just

**[11:31](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=691s)** let the computer sit idle there, you're going to waste like tens of millions of dollars per year for nothing. But then actually if you can actually leverage the compute grid and being able to sell back the compute at like a very market rate, then just based on this example, you'll be able to cover 35% of the cost, which effectively allow you to sell compute to buy compute at $2.9. I I mean a lot of people probably here kind of experience the pain of negotiating GPU pricing. But if you actually know that you can sell those GPUs when they're idle, it probably give you more confident that you're happy to just sign a three-year contract whenever you need the compute, and allow you to experiment fast, build

**[12:20](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=740s)** solutions faster, and to get to the next milestone that you anticipate. On top of that, we also so so basically if you look at the compute grid, we call it we're building a unified control plane called Forge that allow us to orchestrate compute globally. But then on top of that, we're also building virtualization solutions, so then now you no longer just need to buy like a full GPU cluster. Let's say you only need two nodes for three days, we can virtualize this 128 nodes GPU cluster and you just get access to the the amount of GPU that you need. And then you will be able to just like deprovision it whenever you don't need it. In addition to that, we think there is

**[13:07](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=787s)** another really important features that we are doing R&D right now, which is that the provisioning time. So if you think think about this, you have a lamp, you plug into the outlet, you don't want to wait 30 minutes for it to turn on. And that that's like the the current status for bare metal. Sometimes if you have some human in the loop and try to figure out how to provision it, it's going to take days. It's going to make compute like just waste there for nothing, and also the user experience, developer experience is going to be really bad. And so what we are doing here is we're trying to achieve like sub 10 seconds provisioning time for VM, and ultimately we want to achieve sub second less than 1 second provisioning time so that actually people can feel like they're using compute just like using

**[13:55](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=835s)** electricity, and they can immediately switch on the compute whenever they need, and then they can turn it we can take it switch off whenever they need. So ultimately what we wanted to do is that we we call it multi-cloud orchestration. And so on top of the compute grid, we think that companies they don't just want uh access to raw compute, they also want a lot of like AI services to run uh and with uh open source community like SGLang and uh SkyPilot and other other solutions that we see on the market. Uh we are going to deploy all the necessary services for customers to use. Uh we're already kind of um like for for example inference we've been running inference for like more than two years and uh we're gradually rolling out other services like sandboxing and uh RL training as well. Uh and ultimately what

**[14:44](https://www.youtube.com/watch?v=aBZxHzYxjmU&t=884s)** we think is a customer will be able to come to our platform. They can say I want to uh run this workload. I want to pay this amount of dollars and I want to get it done with this amount of time. And then the system basically just run this giant orchestration optimization problem to allocate the right resource to the right workload at the right time so that we can maximize utilization so uh utilization across the whole GPU globally. But then also uh maximize the revenue per GPU hour for suppliers as well as maximizing value per GPU hour to the customers. So yeah uh that's it like that's our vision and hope everyone um learn something from this talk and look forward to talking to you guys after this talk. [applause]
