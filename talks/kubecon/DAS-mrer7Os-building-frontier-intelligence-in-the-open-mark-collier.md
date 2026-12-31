---
id: DAS-mrer7Os
title: "Building Frontier Intelligence in the Open - Mark Collier, PyTorch Foundation"
slug: building-frontier-intelligence-in-the-open-mark-collier
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon + PyTorch China 2026"
year: 2026
speakers: ["Mark Collier"]
channel: "PyTorch Foundation"
duration_min: 11
published_at: 2026-09-24T20:35:39Z
video_id: DAS-mrer7Os
url: https://www.youtube.com/watch?v=DAS-mrer7Os
youtube_url: https://www.youtube.com/watch?v=DAS-mrer7Os
tags: []
topics: ["Inference, serving & GPU infra", "Training, fine-tuning & model building"]
transcript: true
---

# Building Frontier Intelligence in the Open - Mark Collier, PyTorch Foundation

**Mark Collier**

`KubeCon + CloudNativeCon` · `KubeCon + PyTorch China 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=DAS-mrer7Os) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

The pace of AI innovation requires an open ecosystem where researchers, developers, model builders and hardware companies can innovate together and where breakthroughs can move quickly from experimentation to production.

This keynote explores how PyTorch has become a foundation for that ecosystem, enabling intelligence to be built and optimized across a rapidly expanding landscape of models and compute. From open models to new accelerator architectures, we'll look at how an open development ecosystem expands who can build AI, how quickly they can innovate, and how that intelligence connects to the infrastructure that ultimately runs it. Huawei sponsored keynote to be included We’ll also welcome the PyTorch Foundation’s newest Platinum Member, marking a significant new investment in the open ecosystem and the future of AI hardware innovation.

## Transcript

*1,766 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=DAS-mrer7Os&t=0s)** So, I'm excited to be here as Jonathan mentioned, this is the first ever PyTorch conference in China. It's a big deal and Yeah. Woo. Thank you all Thank you all for coming and um you know, I want to talk a little bit about building frontier intelligence in the open. And as we've been hearing all morning, there are many layers to the stack and we need to be working across all of these different layers and bringing the experts together. And it is a huge opportunity for us by combining this event and having the Open Infra Foundation and their uh developers here along with the CNCF and the PyTorch Foundation. So, I'm going to talk, of course, about the PyTorch Foundation, the layer that our community is working on to help advance open source AI

**[0:48](https://www.youtube.com/watch?v=DAS-mrer7Os&t=48s)** for this era. And that's really the the layer that's for building and serving intelligence. So, the brains that we all are using every day to power our agents. That's what these tools are for and we now have six projects. So, originally Meta open sourced PyTorch many years ago, which was an incredible moment and then created a non-profit foundation several years later called the PyTorch Foundation. And last year we expanded and we now host six critical projects for this work of building, serving, optimizing models, and orchestrating them for things like reinforcement learning. And so, we've seen incredible growth in the past year. Not a big surprise, we

**[1:36](https://www.youtube.com/watch?v=DAS-mrer7Os&t=96s)** know there's more model training going on than ever and inference as Chris talked about earlier has become the biggest workload in human history. It's actually outpacing training now for what's running in data centers. And so, that's where a lot of these projects come from and the growth behind them. So, PyTorch has grown 44% in contributors in 1 year. VLM has actually grown 185%. Um we're really excited to have You Cai Chao here actually from the VLM project co-founder. So, those are the kind of folks that we have in the room and we have an opportunity to get to know and talk uh about the progress we can make together. But, all this great software is only as interesting

**[2:23](https://www.youtube.com/watch?v=DAS-mrer7Os&t=143s)** as the people using it. And we just heard from MiniMax this morning. Now, they are building and releasing frontier models using a lot of these open-source tools, but they're also releasing the weights uh for their models to create uh some of the benefits downstream, which really benefit everyone. And when we think about frontier intelligence that's open, it's incredible what happens in terms of the benefits that you get if you fully embrace an open strategy. MiniMax is absolutely seeing these benefits. So, within 48 hours of the new model, there was already integration with ComfyUI, which is a very popular tool for taking video models and and and using them to do interesting and wild stuff that you

**[3:12](https://www.youtube.com/watch?v=DAS-mrer7Os&t=192s)** may see some of the examples earlier. So, that's what happens when you really embrace open-source. And another example is actually just published today, which is that AMD took an open weight model from MiniMax. They took the VLM project, which is a very important inference engine that's widely adopted. And in 19 days, they were able to optimize this model on a new AMD architecture and improve the performance 11x. So, 11 time performance out of the same piece of hardware in less than 3 weeks. I mean, that's never really existed before in our industry. And in an era where we're so compute constrained, we really know how important it is to

**[4:00](https://www.youtube.com/watch?v=DAS-mrer7Os&t=240s)** invest in the software layer, and none of that would be possible without open source. And so, really it's about speed that you get. And if you think about the frontier these days, it's very much defined by speed. If you go back a few months, even no, a year ago, the standard method that you would see is thinking of training is very distinct from inference or serving, right? So, you might spend months and months training a model. Then you hand it off to your platform engineering team, they scale it up, scale it out, and you know, you start to train another model somewhere down the line, and that's the that's the speed of the process. Well, what And that's still perhaps what some enterprises do today, but if you look at the frontier, the people that are really pushing the envelope,

**[4:47](https://www.youtube.com/watch?v=DAS-mrer7Os&t=287s)** they're actually getting much closer to the sort of continuous learning loop. And the bottlenecks in these situations really the flow of information. And if you're trying to coordinate this very rapidly evolving architecture of hardware with new chips, a new new generations, new vendors entering the AI accelerator market all the time, and you're also having new model architectures, and you're uh trying to keep up on the inference engines, this is a coordination problem. And so, the faster the information can flow, the faster the progress can be made. And that's exactly what open source, you know, where open source really shines. So, both vLLM and SG Lang uh as an example, on day zero when these new models came out, these open models,

**[5:36](https://www.youtube.com/watch?v=DAS-mrer7Os&t=336s)** Kimiko 3, MiniMax, and Twin 3.8, had day zero support. Th- This is an incredible uh result and effort of a lot of hard work in open source. And again, no possible way this could be done by one company in isolation or one country or anybody who's trying to do this in a way that's not very collaborative. And to give you a concrete example, I'd like to go back to the users, right? Who is actually using this software? What are they doing it for? So, Shopify is one of the largest e-commerce platforms in the world. And they recently published a report to talk about what they're doing. And they've deployed agents uh deeply into their business straight to the merchants that use their platform.

**[6:22](https://www.youtube.com/watch?v=DAS-mrer7Os&t=382s)** And what they've done is they've run those in production and every day if there's a failure, if the agent doesn't answer the question correctly, they use that failure to go right back into training using PyTorch and right back into serving the model as it improves using vLLM. And so, they're updating the model weights every single day. I mean, that is just mind-blowing. So, I think if you look at these people on the frontier and see what they're doing today, gives you a glimpse of where the market's moving. And again, all of this is only possible because of open source. Um and when we think about the frontier, it's also important to think about how you define it. It's not just, "Hey, how how who has the highest benchmark

**[7:10](https://www.youtube.com/watch?v=DAS-mrer7Os&t=430s)** score?" You know, bench maxing as they call it in the the AI world. Uh it's also about what problem are you trying to solve? Where's the business value? How much does it cost? And what's the speed? So, they receive they produced 96% reduction in cost and incredible speed. They they started with an open model, a 2N model, and they scaled it down, they made it they reinforcement learned, they fine-tuned it, they uh you really made it much faster, and they got 2,000 requests uh per minute out of it. And so, if we go back to sort of the PyTorch Foundation and our projects in our community, what the vision is, it's it's actually quite ambitious. And I think it's going to take the entire world working together to achieve this. But the the vision really is that with open

**[7:58](https://www.youtube.com/watch?v=DAS-mrer7Os&t=478s)** source software focused on the training and serving of models, we would love to be able to get to a place where any model can be trained and served on any chip in any cloud for any agent anywhere in the world. And yes, this is very ambitious. But if you look at the companies that are members of the PyTorch Foundation, they're leaders in all of these areas. And in fact, some of these companies are investing in more more than one of these areas, right? So, you have companies that are training models that are also building chips. They're also, you know, running things in production or running cloud platforms. And this list continues to grow. We have seen tremendous growth in the number of companies that

**[8:46](https://www.youtube.com/watch?v=DAS-mrer7Os&t=526s)** are members of this ecosystem investing in pursuing this vision. And so, I'm really excited to announce that we now have Alibaba Cloud as a platinum member as well as Ant Group as a new gold member and Cambricon who's a new platinum member. And so, when we think about this vision and the hard work that's required, the companies that we work with, that we invite to come invest, co-invest in sort of this upstream work, we have to have the right interfaces in the software and PyTorch and elsewhere to allow different backends to be supported and we want help with that. We need contribution upstream to actually enable those different accelerators. And then the

**[9:34](https://www.youtube.com/watch?v=DAS-mrer7Os&t=574s)** testing, I can't emphasize this enough. We have a massive CI testing infrastructure. And the long-term goal is really to be able to test against every accelerator in the world with every commit that comes into PyTorch. That's very ambitious, but we're working on it. And if you look in the latest release of PyTorch just came out a few days ago, 2.14, you can see the progress being made. You can see a lot of these AI accelerator companies contributing directly upstream. A lot of what they're contributing is in pursuit of this vision to enable, you know, any chip on any cloud to power any agent and to to to train all these different models. And one of the most important things the foundation can do is organize this

**[10:21](https://www.youtube.com/watch?v=DAS-mrer7Os&t=621s)** activity. We have a work group, the accelerator integration working group. We have the two co-chairs that will be giving a keynote tomorrow. And this is one of the most important groups pursuing this this incredibly important work. Now, I said that we we really need the ecosystem to invest, and that's exactly what we've been seeing. And I can't think of a better example of a company that's so committed upstream and with all of the other areas that we need to pursue this vision than Huawei. And so I'm really excited to uh invite up to talk about what they're contributing with John LeYoung.
