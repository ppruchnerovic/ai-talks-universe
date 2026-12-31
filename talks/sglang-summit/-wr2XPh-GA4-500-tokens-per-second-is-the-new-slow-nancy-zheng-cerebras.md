---
id: -wr2XPh-GA4
title: "500 Tokens per Second Is the New Slow | Nancy Zheng, Cerebras | SGLang Summit 2026"
slug: 500-tokens-per-second-is-the-new-slow-nancy-zheng-cerebras
conference: sglang-summit
conference_name: "SGLang Summit"
category: "Practitioner AI conferences"
edition: "SGLang Summit 2026"
year: 2026
speakers: ["Nancy Zheng"]
channel: "LMSYS Org Official"
duration_min: 16
published_at: 2026-12-02T10:13:59Z
video_id: -wr2XPh-GA4
url: https://www.youtube.com/watch?v=-wr2XPh-GA4
youtube_url: https://www.youtube.com/watch?v=-wr2XPh-GA4
tags: []
topics: ["Inference, serving & GPU infra"]
transcript: true
---

# 500 Tokens per Second Is the New Slow | Nancy Zheng, Cerebras | SGLang Summit 2026

**Nancy Zheng**

`SGLang Summit` · `SGLang Summit 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=-wr2XPh-GA4) · [Conference site](https://www.lmsys.org/)

## Description

Nancy Zheng of Cerebras explains why reasoning and agents increase the demand for fast inference. She covers memory-bandwidth limits in decoding, wafer-scale computing, and a heterogeneous serving architecture that runs prefill on GPUs and decode on Cerebras hardware.

The talk includes a computer-use demo, production-serving results and Cerebras’ roadmap for faster inference.

Chapters
00:00 Introduction
00:30 Why reasoning and agents need faster inference
02:17 Why decoding is limited by memory bandwidth
04:09 Cerebras wafer-scale architecture
06:04 Computer-use demo
07:16 Running frontier models at high speed
08:50 Heterogeneous disaggregated inference
11:40 Throughput and interactivity results
12:10 Nexus and the CS-5 / CS-6 roadmap
14:17 How to get involved

Recorded at SGLang Summit 2026 on November 12 at Fort Mason in San Francisco.

## Transcript

*1,946 words · source: supa (en, exact timings)*

**[0:07](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=7s)** Hello, hello. Hi everybody. How's your afternoon going? Getting getting there. All right, cool. Hi, my name is Nancy, VP of engineering for inference at Cerebras. And uh today I'm here to talk about why 500 tokens per second is the new slow. Uh as you guys may know, over the last few years, AI has been evolving a little bit. In 2024, we were still in the era of single-shot inference where you you know enter prompt and you get a result. And you may remember that last year was the year when reasoning became all the vogue. Everything became reasoning. And now every time you type in a prompt, you

**[0:55](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=55s)** get you build a plan, you you break it down, you review it, you verify it. A few more stages. And this year we went agentic. And so now for every prompt, you spin up agents and sub agents and so on and so forth. And the amount of compute that you have to do per prompt is exploding. But there's a tradeoff. As AI gets smarter, it's also becoming slower. And uh some of our uh you know friends on X have noticed. Uh so Zara here for example says the number one thing I want from any model right now is speed.

**[1:46](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=106s)** And intelligence is already good enough, but waiting one to five minutes per task, sometimes 20 minutes is the worst possible window. And some of you have felt the same thing. And as Sam Altman puts it, with AI responds in real time, users do more with it and they stay longer and they run higher value workloads. But let's get to the heart of this. Why is inference slow to begin with? Well, inference decode is fundamentally a sequential process, right? So when you're running that decode process,

**[2:33](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=153s)** you have to load the weights into memory, you compute one token, you generate the KV, and then you and then you run that again, load the weights again, you compute another token, and so on and so forth. And that is pretty slow. And the bottleneck here is no longer the compute. The bottleneck is really the memory bandwidth. And what you see here is how things work with GPUs. You have No, I hope I'm not blocking it. you for every for every token, you need to load the weights from HBM, which lives far away

**[3:22](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=202s)** from the GPU, and you load it through a bunch of wires to do the compute. Now let me give you a a visual of what that action looks like. Here is the back of a Rubin NVL72. And you see all the cables back there. We have about 5,000 cables. As Jensen puts it, there's more bandwidth than the internet. And he makes it sound like a good thing, but what I see is a lot of distance and power and heat and terabytes of data going through these cables for every single token. And that's why it's slow. Now with Cerebras,

**[4:11](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=251s)** we built a big chip. And in fact, I have it right here. This is our Cerebras wafer scale engine. It's the largest processor ever brought to market. It's got a million cores on this thing. 4 trillion transistors and 44 GB of on-chip SRAM. And together, this chip has 2,000 times more memory bandwidth than your traditional GPUs. It is the perfect chip for doing inference.

**[5:02](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=302s)** And here's the difference. Here was here's what it looks like. You can now actually load your weights onto the on-chip memory and now just run inference and and then the distance that the distance that this the weights have to travel is literally here versus the wires before. So it's just physics and that's why it's faster on this chip. And just for comparison, here is the back of our Cerebras CS-4. No cables running all on chip. And that's why we power the fastest AI

**[5:52](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=352s)** inference in the world. Up to 15 times faster than GPUs. And I've enough, you know, of course I can tell you 15 times, but I think it's always good to just experience it. And I'm about to show you a video of me trying to buy a monitor with a computer use case, a computer use use case. And let's see how long that takes. Please cue the video. All right, so we want to check Best Buy for a new monitor and let's try to buy it. Here we're going.

**[6:41](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=401s)** And this is running Kimmy K 3 1 Pro. And we're done. 11 seconds. 11 seconds to go through the whole flow with 2,000 tokens per second. And now I think the only rebuttal that I hear when I do this demo is that it should be illegal for anyone to buy a monitor that fast. But if you ever need to hand it off, you can give it to me. I'll take it. And I think the second question I always get is, well, okay, does it work? What kind of models does it work on? Is it just small models? Well, Cerebras runs really fast on pretty much any kind of model, right? What you saw earlier was Kimmy 3.1 Pro.

**[7:33](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=453s)** But also we have shipped in a partnership with OpenAI, we had shipped GPT 5 6 Soul Ultra Fast with Cerebras. And here is a quote from Peter Steinberger, who is the inventor of Open Claw, saying that Cerebras is like giving him a Thor's hammer. And he said 10 times the speed here, but we actually run it for almost 14 times the speed, up to 14 times. And so we're able to run frontier models at insane speeds. And so, of course, when we shipped, after we shipped uh GPT-5 so ultra fast, this is our SVP of product. Her name is

**[8:21](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=501s)** Jessica Liu. She came to me and she said, Nancy, the demand for fast tokens is infinite. And we're going to need a lot more tokens. And to that, I said, cool, Jessica, thank you. Um I'm going to need like a few more data centers, please. And she said, yeah, like the data center is one thing, but can you please squeeze as much tokens out of the current data centers that we currently have as you can? And I said, challenge accepted. And we did that with heterogeneous disaggregated inference. And what is that? Well, as many of you may know already, inference has two stages. In the pre-fill stage, we basically process the user's prompt

**[9:09](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=549s)** and we are able to process the context. And this is a parallelizable process because you already know the whole prompt. And it's something that you can easily parallelize across GPUs. And then the second stage of the decode where you're generating token by token, that's the slow part. Remember, that's the what we talked about earlier. And that is memory bound and serial. And so, in a usual aggregated world, we run the pre-fill and decode on the same hardware, whether it be GPUs or Cerebras or whatever else it might be. But what we believe in

**[9:56](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=596s)** is using different hardware for different types of compute. We already know GPUs are really good at highly parallel compute. It has high throughput. And Cerebras has really high memory bandwidth and is ultra fast. But now what if we can offload the prefill onto GPUs for what it's because it doesn't need that high memory bandwidth. And what if for the parts that GPUs are slow at we offload the decode onto our Cerebras WSEs. Then we get the best of both worlds.

**[10:47](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=647s)** What you get I'm getting with heterogeneous disaggregated inference, efficient prefill on GPUs, and the fastest decode in the world on Cerebras WSEs. And we did that. In fact, we combined them in a cluster to bring you the first non-GPU heterogeneous disagg cluster running in production serving our Cerebras cloud. And from that we got up to 15 times faster speeds versus GPU alone and up to five times higher throughput than with Cerebras alone. And this is running live today. That you guys can clap. It's okay. It's a big deal. It's a big deal. Thank

**[11:35](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=695s)** you. Thank you. And here's what that looks like. You have your Pareto curve. Um on the left you see the GPUs on the lower ends of interactivity, higher throughput, Cerebras far to the right. Very interactive. And here is together Cerebras and GPU disagg together at 15 times faster and five times more throughput. But it doesn't stop there. What are we doing next? Well, Cerebras actually, we have some grand plans. We are planning to double

**[12:25](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=745s)** performance every year for the next several years. If you look on this graph, that thing far up high and to the right is where we aim to be in the second half of 2027 with Cerebras. At four times the speed and 20 times the throughput of where we are today. And how are we going to do that? It starts with our Nexus rack scale platform, um the rack that houses that's going to be housing multiple generations of our chip that's built to be higher performance, higher throughput, and custom built for disagg. And then next year, we're going to be

**[13:15](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=795s)** shipping our Cerebras CS-5 uh chip. And we are going to blow that 500 tokens per second out of the water. For the smaller models, we get up to 10,000 tokens per second per user. >> Yeah. >> And then for those large trillion parameter models, up to 5,000 tokens per second per user. And up to 3 million tokens per second per milliwatt. So more efficient and faster. And it doesn't stop there. And this is the one I'm really excited about, our Cerebras CS-6. Uh this is combining our already crazy giant chip with 3D stacked SRAM.

**[14:04](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=844s)** And so th- that's basically the the compute of a data center in the footprint of a chip. That that's one way to think about it. And so, how can you get involved? We would love to hear from you. I mean, I think the first part is we're hiring. And I think in particular, we're looking for AI build, performance engineers, folks interested in running inference at scale, distributed systems engineers. Please reach out, apply at our website. We are also looking for partners uh to help us build a new frontier with Cerebras and come and program models and optimize them on the

**[14:56](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=896s)** Cerebras chip. And in fact, we are already partnering with our friends at to work on this together, and maybe we could work with some of you in the audience as well. Um and so uh you know, please our head of growth, Daniel Kim, is actually in the audience right there. If he's he's waving. Um you know, please talk to him if you are if this sounds interesting to you. Um and then finally, I think what we talked about is expanding the token capacity in our Cerebras cloud. Well, that's one way of looking at it. But the way I see it is how do we bring this ultra fast inference to all of the GPU clouds out there?

**[15:45](https://www.youtube.com/watch?v=-wr2XPh-GA4&t=945s)** And we are now partnering with AWS, Gimlet, and others to bring disaggregated inference to their clouds and giving them that ultra fast speed. And hopefully we can bring some of that to you as well. And that's pretty much it. Thank you so much. And uh please don't be shy and don't be shy reaching out. Thank you. Thank you.
