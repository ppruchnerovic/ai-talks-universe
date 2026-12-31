---
id: axGe0xwztAg
title: "What Happens When AI Models Get 9x Smaller | Omead Pooladzandi, PrismML"
slug: what-happens-when-ai-models-get-9x-smaller-omead
conference: ai-council
conference_name: "AI Council (formerly Data Council)"
category: "Practitioner AI conferences"
edition: "Data Council / AI Council"
year: 2026
speakers: ["Omead Pooladzandi"]
channel: "AI Council"
duration_min: 23
published_at: 2026-12-17T15:35:44Z
video_id: axGe0xwztAg
url: https://www.youtube.com/watch?v=axGe0xwztAg
youtube_url: https://www.youtube.com/watch?v=axGe0xwztAg
tags: ["AI"]
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# What Happens When AI Models Get 9x Smaller | Omead Pooladzandi, PrismML

**Omead Pooladzandi**

`AI Council (formerly Data Council)` · `Data Council / AI Council` · `2026` · `23 min`

`#AI`

[Watch the recording](https://www.youtube.com/watch?v=axGe0xwztAg) · [Conference site](https://www.aicouncil.com/)

## Description

Omead Pooladzandi is co-founder and co-head of research at PrismML, the Caltech team shrinking AI models down to about one bit per weight. At launch, their largest model was smaller than most people's Spotify cache.

Pete Soderling and Omead get into why the biggest models may be the easiest to compress, when to shrink an off-the-shelf model instead of training your own, how to check whether a "2-bit" model is really 2 bits, and what ternary (1.58-bit) weights are.

00:00 "Your Spotify cache is bigger than our largest AI model"
01:08 What a 1-bit model is, and the moment it worked
03:19 Has anyone done this before?
03:53 What PrismML does
04:55 Putting the smartest model on any hardware
05:59 Compress a big model or train a small one?
08:33 Why bigger models are easier to compress
10:40 Do 1-bit models break the scaling laws?
11:25 Does it work for every kind of model?
12:41 Bringing tomorrow's intelligence to today
15:17 How to judge quantization claims
16:47 Ternary and the 1.58-bit math
19:38 PrismML's newest model
20:05 How long compression takes
20:52 Why efficiency is the point

About Omead Pooladzandi

Omead Pooladzandi is co-founder and co-head of research at PrismML. After his PhD, he worked at Caltech with Professor Babak Hassibi on how far neural networks can be compressed. That research became PrismML's 1-bit and ternary Bonsai models.

Follow PrismML

- PrismML website: https://prismml.com/
- PrismML on LinkedIn: https://www.linkedin.com/company/prismml/home/

Follow Omead Pooladzandi

- LinkedIn: https://www.linkedin.com/in/omead-pooladzandi-8a5051109/
- X: https://x.com/HessianFree

About Pete Soderling
Pete Soderling is the founder of AI Council and Zero Prime, the early-stage firm behind it. A software engineer turned four-time founder, he started a data engineering meetup in 2013 that became the first data engineering conference and grew into AI Council. He invests in technical founders at pre-seed.

Follow Pete Soderling
- X: https://x.com/petesoder
- LI: https://www.linkedin.com/in/petesoder/

About Zero Prime
Zero Prime is the show from the team behind AI Council, the technical conference for people building AI systems. Subscribe so you don't miss an episode.

Follow Zero Prime
- X: https://x.com/ZeroPrimeVC
- LI: https://www.linkedin.com/company/zero-prime-vc/home/

👉 Sign up for our "No BS" Newsletter to get the latest technical data & AI content: https://aicouncil.com/newsletter

ABOUT AI COUNCIL:
AI Council brings together the brightest minds in data to share industry knowledge, technical architectures and best practices in building cutting edge data & AI systems and tools.

FIND US:
X: https://x.com/aicouncilconf

## Transcript

*3,956 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=axGe0xwztAg&t=0s)** So I'm here with Omid Pultzani, co-founder and co-head of research at Prism ML. And Prism ML is the Caltech team shrinking AI models small enough to run on your phone. So Omid, um you've been a a speaker at AI Council before and a friend of the community. Um it's great to be talking to you again. So welcome to the show. >> Yeah, thanks for having me. It's uh great to see you again, Pete. >> So I wanted to call out this cool tweet that you made um the day you came out of stealth. You tweeted your Spotify cache is bigger than our largest AI model. Um what inspired you to write this tweet? >> I mean, I was trying to think of something that might go viral and I think that tweet um did a pretty decent job of doing so. It's also true, right? Our um largest

**[0:47](https://www.youtube.com/watch?v=axGe0xwztAg&t=47s)** model at the time was smaller than most people's Spotify cache. So um I mean, this is unheard of to have a model that is so small, yet able to retain most of the performance of a full precision model. So it was a really proud moment for me personally and for the whole team um at Prism. >> So I want to um understand the basics of your tech because you make some pretty extraordinary claims. And um I think it's important for people to understand the basics of um how your tech works. And so can you explain to me what what a one-bit model is and when the first time was that you realized that this was something that was actually feasible? >> Yeah, so a one-bit model is a neural network, right? Mostly we've been

**[1:35](https://www.youtube.com/watch?v=axGe0xwztAg&t=95s)** working on LLMs. Um it's a model that basically only has weights that consist of plus one or minus one, right? A ternary model would have plus one, minus one and zero. Now, um we're not 100% that, right? We have some scalars and things like this throughout the the model, but that's the gist of what binary and ternary is. Um you asked when was the time I thought this could be feasible. After my PhD, I spent some time at Caltech working with Professor Hassibi and some of his other students looking at how we could shrimp models as much as you could basically imagine. And so I remember being in the lab on my Google Colab notebook training a ResNet 18 to basically be uh binary and

**[2:27](https://www.youtube.com/watch?v=axGe0xwztAg&t=147s)** I saw that this model had no, you know, degradation performance, right? So usually these ResNets are starting, you know, fully trained ResNet 18 on CIFAR-10 is something like 94 and a half percent uh accuracy. And when I ran these algorithms uh that we were developing uh you know, with Professor Hassibi, uh you know, I saw, you know, really no loss in performance. So 94% within the noise, right? And so at that moment, it was like, wow, you can really do this binary thing and get these neural networks to be um much smaller than anybody had seen in the past, right? And that was kind of a ResNet. So this was a classic vision model. And then soon after that, I kind of branched out and started looking at, you know, uh language models, diffusion models and

**[3:15](https://www.youtube.com/watch?v=axGe0xwztAg&t=195s)** other things. That was really the first moment that I remember. >> At that time, was it common for people to be playing with one-bit models or what was the current consensus on how useful they could be practically speaking? >> There's been like some prior work. Um so if you go back, there's like I'm sure there's a Schmidhuber paper on binary neural networks, uh but nothing that really retains the performance the way that we were seeing it, right? And so um there's definitely like history of binary neural networks, but not not to this um retention. >> So tell us about Prism ML and what the through line is from the discovery of the usefulness of these one-bit models to what you guys are doing now?

**[4:03](https://www.youtube.com/watch?v=axGe0xwztAg&t=243s)** >> Yeah, so I mean, Prism ML at the end of the day is an efficiency company, right? So we take these neural networks and we figure out how to make them the most efficient. And so if you take a standard model and you make it binary, you have to now figure out how to accelerate it. So you have to look at the hardware. So there is some hardware um and quantization scheme, if you will, co-design to basically make these models efficient. Uh and then there's also, you know, you're working with these vastly advanced LLMs and so this requires you to really understand the full stack, right? So you have to understand Evals, you have to understand data, everything that might be important for a large lab are are things that we find important at

**[4:52](https://www.youtube.com/watch?v=axGe0xwztAg&t=292s)** Prism. >> And I guess my my question is how is this tech used and what are the implications and applications of it in real world scenarios? What have you discovered so far? >> Yes, I mean, this tech is really cool, right? So at Prism, uh one of the things I like to say is we can put the most intelligent model on every piece of hardware. So whether that's your phone, your laptop, your desktop, an on-prem server, or the largest of largest um servers, we we can put the smartest model that is servable today on that, right? And so that gives us a lot of ground to cover. And so we can really choose, do we want to focus edge um or do we want to go to the, you know, frontier of

**[5:39](https://www.youtube.com/watch?v=axGe0xwztAg&t=339s)** intelligence and train uh or or take the, you know, let's say an OpenAI model or an Anthropic model and help them be more efficient, for example. So it really gives us the ability to to touch all these different um surfaces, which I think is a very unique piece of tech that we have here. >> So talk to me about when you might want to take a larger model and quantize it versus when you might want to just train a more bespoke model from scratch in the first place. Like what's a mental model for thinking about um the trade-offs and what's a better approach for any given situation? >> Yeah, I mean, that's a great question. Um I think it's hard to say, right? So, if you have infinite resources, my suggestion is always train a bespoke

**[6:28](https://www.youtube.com/watch?v=axGe0xwztAg&t=388s)** model and then use our tech to shrink down the size, right? So, this is kind of a trend we're seeing that, you know, okay, we've we've had these super generalized models and we've done general pre-training, general post-training on many different uh tasks. And then um what we've been seeing more recently is, you know, I want to actually do a very specialized pre-train and then I'm just going to create an expert on a certain task and I don't actually care about anything else. So, these are both valid ways to do things, but then your specialized model is specialized. Uh, so what you could do though is, let's say you take a generalized model off the shelf, for example, and you can fine tune this whole precision model for a certain task, and then that can be

**[7:17](https://www.youtube.com/watch?v=axGe0xwztAg&t=437s)** quantized using Prism's tech, and now that's going to be a highly efficient, uh, specialized model, and you don't have to pay the pre-training cost. >> Mhm. And basically what you're saying is that let's say for argument's sake, it's it's always been possible to build small models from scratch if that's what one wanted to do. I mean, this is the whole ML world of 10 15 plus years in a nutshell, right? Like building specialized models. So, it's not unusual to be running a small model that's purpose built. What's actually unusual is taking an extremely smart model and quantizing it down so it retains most of its accuracy across so many use cases um and is also like very small and performant um but but retains a lot of

**[8:05](https://www.youtube.com/watch?v=axGe0xwztAg&t=485s)** intelligence. Like that's really the unique thing that you're doing that wasn't possible before. Is that true? >> Yeah, that that's completely fair. So, I mean, there's specialized models and there's specialized models, right? So, I talked about a ResNet 18, you know, that's a very specialized, you know, ResNet 18 CIFAR 10. That's an extremely specialized task, right? Um there's a huge gap between, you know, maybe quantizing that down and quantizing this generalized intelligence. >> Now, what about the bigger model and the assumption that the more you lose when you squeeze it? Um I was reading prior to the show that your co-founder Bobak says it's the opposite. Um explain how how we should think about that. >> Yeah, yeah. So, we believe that the

**[8:54](https://www.youtube.com/watch?v=axGe0xwztAg&t=534s)** larger the model is, the easier it will be to compress. Um there's a few different hypotheses for this. One hypothesis is just, okay, we're, you know, more overparameterized. Um so we have more weights and that makes it easier to kind of compress. So we have maybe more redundancy in the weights. Um another thing that you might consider is, well, these ultra large models are you don't really have anything to distill into them. So the less they've been distilled, again, um the easier it might be to quantize because the less has been packed into them. Um another kind of angle is well, the cost, right? So, if you have a really small model, it's really easy to train that small model for a lot of tokens during pre-training. This is like the chinchilla loss. And so you could say,

**[9:42](https://www.youtube.com/watch?v=axGe0xwztAg&t=582s)** hey, if I train a 100X chinchilla or whatever X chinchilla, it might be harder to quantize that model. And the larger you scale, the less multiples of chinchilla people are able to actually train these models, which is again, you know, oh, these these models tend to have more redundancy in them. There's less packed into them. Um internally, you know, we have some understanding of how this is. So we we have some, you know, empirical evidence that the smaller models are actually harder to quantize as you grow in model size, um the easier it becomes. This also may or may not fame based off of the neural network's uh generation. So let's say Q 3 versus Q 3.5. Um Q 3.5 is definitely packed more in a 9B network than Q 3 packing 8B. There's many different

**[10:32](https://www.youtube.com/watch?v=axGe0xwztAg&t=632s)** factors that go into this, but um generally the the larger the model gets, we believe the easier it is to quantize. >> So does this notion of binary models, does this challenge the Chinchilla scaling laws in any particular way? >> Not not necessarily. Um, it's just that, you know, um, you can kind of look at the world through these Chinchilla laws and maybe deduce that, hey, it's because of the Chinchilla scaling laws, it's because of, you know, how many times Chinchilla people have trained these models for, which is very common these days. Um you might be able to infer maybe how easy it is or how hard it is to quantize a given net. And these are kind of very

**[11:21](https://www.youtube.com/watch?v=axGe0xwztAg&t=681s)** hand wavy rules of thumb that I'm saying right now. >> So let's talk about some trade-offs. Um what are the applications for this model that make sense and and what are some that don't make as much sense? Cuz as engineers, I think we're conditioned to think in terms of trade-offs and um we know that one solution, as elegant as it can be for one problem, might not be the best solution for a different problem. So I'm just curious how you think about that and how you would coach folks to to think about how do you see smalls in practice. >> Yeah, so we really do think that we are model agnostic or application agnostic. Um we try to show this by we did the bonsai image, right? So we took uh a diffusion model, image diffusion model, and we also quantize that.

**[12:09](https://www.youtube.com/watch?v=axGe0xwztAg&t=729s)** So we've done both image diffusion and language models and uh internally we've done other types of models and so we really haven't seen a place or a application that has struggled with our tech. So we're actually quite confident that, you know, this is actually quite ubiquitous to all different types of models, all different types of applications. And, you know, we invite people to go on Hugging Face, download our model, try it out, see what they like, what they may not like, and definitely give us feedback. >> And in terms of your personal excitement, um like what are you most excited about in terms of fantasizing about the applications of what this tech could do? >> I kind of alluded to it earlier, but I want to see the most intelligent

**[12:59](https://www.youtube.com/watch?v=axGe0xwztAg&t=779s)** serverable model using this tech. So right now, let's say in the biggest labs, maybe 10T scale is what is being served. Um so why don't we take, you know, a 100T model, let's eat the cost of training that and let's serve like a 10T model on cloud for the same cost, right? Okay, let's eat the cost for a order of magnitude on the training side, but get next level of intelligence today, right? So that that really excites me. I think um another really cool application is like ubiquitous AI where you can now afford to have models everywhere, always on, and with your own privacy, right? Because none of this needs to necessarily go to the cloud. Um so I think that's another very cool

**[13:47](https://www.youtube.com/watch?v=axGe0xwztAg&t=827s)** application. >> Well, it's so interesting to hear you talk about, you know, we're talking about a compression technology and making things smaller, and you're actually going the other direction and saying, "Well, why don't we use the compression technology to compress a um historically large amount of intelligence like into a model that we can actually run on the maximum size hardware that we can possibly throw at it," which is fascinating. And uh that that could be a step change um for sure in thinking about how to jam intelligence onto a small footprint. >> Yeah, I mean, bring tomorrow's intelligence to us today with kind of a tech. Yeah, so that that's kind of my my my feeling. I think that would be super, super cool. >> And so far, have you picked up on any researchers that I mean, I guess somebody has to put the the training bill like you said. So, um, you know, someone has to A, foot the training bill

**[14:35](https://www.youtube.com/watch?v=axGe0xwztAg&t=875s)** and then B, be willing to to use the prism tech to be able to compress it down to something that's that's runnable. And then, of course, I suppose they have to afford the hardware um just for inference. So, I guess the dollars behind such an experiment are maybe a little bit larger than than a small startup could single-handedly do on its own, but uh maybe you'll have to cozy up with a cloud provider or something like that and figure out how to >> I mean >> how to do your Skunk Works project. >> Yeah, let's let's see what happens. It would be it would be very fun. >> It's like the it's the Guinness Book of World Records model, um you know, that is enormous, but uh but runs relatively efficiently on a relatively modest amount of hardware. >> Yeah, I mean, that that's great. >> So, back to the small models idea. I think that people are being

**[15:24](https://www.youtube.com/watch?v=axGe0xwztAg&t=924s)** pitched and marketed to um all kinds of tech that does various types of um quantization compression um fine tuning, etc. Uh, do you have any advice for folks out there who are looking to get some of the advantages of a quantized model, um, but want to make sure that they're not picking the wrong one or, um, that they understand how to dive into the KPIs or the metrics on how it actually performs and they don't just take some company's or researcher's word for it when they claim that it's extremely accurate and extremely small at the same time? Like how is a mere mortal to to pick and choose between these options and and uh pick what's best? >> Yeah, so I mean, um there's a lot of models out on Hugging Face. There's a

**[16:11](https://www.youtube.com/watch?v=axGe0xwztAg&t=971s)** lot of people claiming a lot of things. I think people should definitely just go download the models, try them out. Whatever works best for them, they should use. Um one thing to kind of be careful of is a lot of people will claim a certain quantization, right? So, let's say somebody claims a two-bit quant. Uh look at when you go to download it on Hugging Face, look at the memory size because a lot of those quants are actually, you know, three and a half bits, three bits, whatever it might be. So, it's not always as advertised. But, you know, some of them are great quants. You should you should try out the model and see what makes the most sense for you. >> And explain to me the big deal with the ternary model. Obviously, it adds another state for a bit. So, you have instead of two states to simply on or off for a bit, you have three states. Is

**[17:00](https://www.youtube.com/watch?v=axGe0xwztAg&t=1020s)** it just that it it adds more information um into that bit? Is that basically the idea behind the success of this architecture or is there something else to it that I'm missing? >> Yeah, so it just adds a little bit more information. You could dream things even sub one bit if you want. I don't recommend it necessarily, but um you can go all the way from I mean, not zero bits, but sub one bit all the way through full float, float 32, float 64. And so, each one of these have a certain representation. >> Mhm. Mhm. >> And so, what we do at Prism is we know how to take, you know, open source weights and quantize them out, compress them down into a neural network that performs very, very well given the number of bits we choose to represent it. And nobody has really been able to

**[17:48](https://www.youtube.com/watch?v=axGe0xwztAg&t=1068s)** get down to ternary um we feel to the level that we've been able to. >> And ternary is actually 1.58 bits? I'm not the researcher that you are, but that wasn't necessarily immediately intuitive to me. Explain to me how that works. >> Yeah, so there's just a formula you can basically write out that says, you know, one bit is is just the plus minus one. And when you add that extra state, you can basically just calculate that it's 1.58 bits. Now, um the models that we've put out aren't exactly always 1.58 bits. Sometimes there's an extra scalar that is represented in float 16 or something like this. So we're oftentimes closer to 1.7, 1.73 bits. >> Because part of the information encoded

**[18:40](https://www.youtube.com/watch?v=axGe0xwztAg&t=1120s)** in your model uses these scalar values in in certain isolated situations that increases the the the bit size of the model overall. >> Yeah, so basically the way to think of it, like you have a let's say a matrix and across the rows, right, of your matrix, you might want to group, you know, a group of 64 or 128 um and give that group a certain scalar value. So this allows you to represent more, basically. And so, I actually had a, in, in, in the talk I gave at the Inference Conference, um, basically I had a nice graphic of this where I show how you could break, you know, a matrix down into these groups, and each group has a scalar, whole float of Brain Float 16, something like this. And then within that group,

**[19:29](https://www.youtube.com/watch?v=axGe0xwztAg&t=1169s)** right, you're going to have plus minus one and zero. And that representation is a representation we've found to be um quite good actually. >> What are you most excited about um in in this space that we should be looking for around the corner? >> So I guess depending on when this interview comes out, we'll be dropping Bonsai 2.527B. >> Exciting. >> So yeah, yeah. And this this model focuses a lot on software engineering tasks and long horizon objective tasks. And so we we think you guys will really enjoy it. >> And talk to me about the process to quantize and compress one of these models. Obviously, we're all getting familiar with the cost of pre-training compute and the amount of time it takes

**[20:16](https://www.youtube.com/watch?v=axGe0xwztAg&t=1216s)** and um things measured in weeks and months and not days. What's the general time horizon for something like compressing a model like you just did. >> Yeah, so I'd say, you know, it's it's orders of magnitude less than the cost of pre-training, post-training, and things like this. If it was much more expensive, right? If it was the same cost as like pre-training or post-training or the whole >> Then it wouldn't make sense. >> It wouldn't make sense, right? Or or, you know, we wouldn't be taking off the shelf models. We'd be training our own models from scratch and doing the whole thing ourselves, which we might do one day. I'd love to do it. But yeah. >> Well, I guess basically what it comes down to is they're all economic tradeoffs for a certain quality standard, right? And >> Yeah.

**[21:02](https://www.youtube.com/watch?v=axGe0xwztAg&t=1262s)** >> everything that all of us have been doing in this community for the last six plus years in playing with AI and even those of us who are in the community before that, you know, building machine learning models, etc. But it feels especially poignant with the pre-trained models. Um, it's really about like the cost benefit that you're getting from spending a certain amount of time or or compute cycles >> Yeah. >> um, and acquiring training data, of course, and whatever that sort of how to measure that cost is compared to the output of the model that you actually want to serve. And then I guess there's a another factor of how expensive that model is to serve from an inference perspective as well. Um, we didn't talk too much about inference on your quantized models, but I suppose that's another um, there's an implication there um as well that should be considered.

**[21:50](https://www.youtube.com/watch?v=axGe0xwztAg&t=1310s)** >> Yeah, I mean like like why are we doing what we're doing? Right? It's to reduce the cost of inference. It's to speed I mean, you you can reduce the cost of inference a few ways, right? You could require less hardware. You can um have higher throughput, lower um time to first token. There's a whole bunch of different metrics and this all basically plays into efficiency, right? How efficient can you be while serving this model? And can you do so without losing the intelligence of the model, right? And we've picked quantization as the first axis to kind of work on. >> Well, it's cool to have >> a conversation with you, Omid. And excited to see the company move forward. So, thanks for chatting with us. >> Yeah, absolutely. Thanks for uh hosting me.
