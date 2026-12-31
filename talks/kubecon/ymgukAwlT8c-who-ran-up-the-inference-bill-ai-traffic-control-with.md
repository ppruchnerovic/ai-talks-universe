---
id: ymgukAwlT8c
title: "Who Ran Up the Inference Bill? AI Traffic Control with KServe and... Lasse Vierow, Independent"
slug: who-ran-up-the-inference-bill-ai-traffic-control-with
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "KubeCon NA 2026"
year: 2026
speakers: []
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 16
published_at: 2026-11-20T20:13:24Z
video_id: ymgukAwlT8c
url: https://www.youtube.com/watch?v=ymgukAwlT8c
youtube_url: https://www.youtube.com/watch?v=ymgukAwlT8c
tags: []
topics: ["Inference, serving & GPU infra", "Security, safety & red teaming"]
transcript: true
---

# Who Ran Up the Inference Bill? AI Traffic Control with KServe and... Lasse Vierow, Independent

**Speaker not identified**

`KubeCon + CloudNativeCon` · `KubeCon NA 2026` · `2026` · `16 min`

[Watch the recording](https://www.youtube.com/watch?v=ymgukAwlT8c) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Who Ran Up the Inference Bill? AI Traffic Control with KServe and Gateway API Inference Extensions - Lasse Vierow, Independent

Eventually, every AI platform team asks: Why did my inference bill just explode?

Avoid being caught off guard by using KServe and Kubernetes Gateway API for AI traffic control.

KServe provides a powerful foundation for model serving, with standards-based inference APIs, multi-framework support, and production-grade autoscaling. Layer on a Kubernetes Gateway API-based gateway architecture with emerging projects like agentgateway, and you get an extensible approach to controlling spend.

Beyond standard model consumption features, you can add token-based rate limiting, policy enforcement for guardrails, inference traffic observability, and resilient routing strategies tailored to AI workloads. This session will demo how to solve challenges such as cost control, security, operational visibility, and model failover.

Leave this session with an understanding of how KServe + Gateway API–based AI gateways together support scalable, governable, and resilient AI platforms.

## Transcript

*2,304 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=ymgukAwlT8c&t=0s)** Hello guys. Hope you enjoyed your first day at KubeCon so far. Um today I'm going to talk about who ran up the inference bill AI traffic control with uh KServe and Gateway API inference extension. So that's basically a beginner track and so I try to do every everything simple as possible and as easy as possible to understand and to follow. So before we start, it's actually I think the last session slot for today. So let's do some um energizer hands-up questions. So the first easy question, who works with Kubernetes? Okay. That's expected. Uh who works with Gateway API already in production? Okay. And who uses the

**[0:50](https://www.youtube.com/watch?v=ymgukAwlT8c&t=50s)** uh inference extension already? Okay. Not a lot of people. So that's going to be interesting for you guys. And yeah, Moin. I'm Lasse, uh independent cloud engineer uh working primarily with enterprise customers in Germany. Actually Moin is a northern German slang to say hello in a nice way. And yeah, first of all we talk about the problem like what's the actual actual problem and then we're going to try to solve it uh with different tools and we take a look at each tool and then we combine everything in a live demo. So finger crossed that everything works and then we do a little wrap up, speak about the takeaways and then the day is already over.

**[1:38](https://www.youtube.com/watch?v=ymgukAwlT8c&t=98s)** So before we kind of answer the question, who ran up the inference bill, we need to know why did my inference bill just explode? So probably every organization or every team or if you even tried out at your by yourself at home, you at the end of the month you get a bill from your GPU U nodes or your hyper-scaler or from your cloud model provider and you just see an amount of total amount to pay. But you don't know which team spent the tokens, you don't know which servers or even like how many tokens like if you use your local models on your own cluster. So

**[2:25](https://www.youtube.com/watch?v=ymgukAwlT8c&t=145s)** when you think about and then you look for a solution. So and think like where the cost comes from. So probably the idea would be okay, let's take a look at the requests. But then if you look at the requests, like one request could consume like six 70 70 tokens and other requests like 70 70,000 tokens. And then you don't know like which service is using all my tokens. And they're just not only this difference at the inference traffic side. They're also multiple. So first of all, the duration is different on the new inference traffic side. So on the classic side you had before like milliseconds just pretty fast and now

**[3:13](https://www.youtube.com/watch?v=ymgukAwlT8c&t=193s)** with AI it's like even with seconds to minutes and it's streamed token by token. As I mentioned, the cost differs like on the classic side it was pretty cheap. Now it can get really fast, really expensive and the routing is also different because back in the day just or now also just on the everything in the header on and on the LM side it's more everything in the body of the request. And also the back end is different. And so request limits doesn't work anymore really. Round robin balancing don't work as we as we used to. So now we know what's different, but let's take a step back. So how does a request

**[4:03](https://www.youtube.com/watch?v=ymgukAwlT8c&t=243s)** reach the model? So, we can use to run our local model in our cluster, for example, KServe. The cool thing about KServe is you just have one resource and there you define your model and then KServe does everything for you. So, it creates the HTTP route, the inference pool, the endpoint picker, and so you don't have to do manage all these things by yourself. So, the cool thing if one thing does everything automatically, does everything automatically. So, if you get first of all, you just have one team, okay? So, you know, just one team spends that amount of GPUs, but after some time you have more teams and then you have more GPUs, more requests, and in the end a bigger bill, but you still don't know who who

**[4:52](https://www.youtube.com/watch?v=ymgukAwlT8c&t=292s)** is using how much amount. So, we need a front door. And for that we can use the gateway API for all our calls from the outside as from the inside the cluster and then goes all the traffic through the gateway through the HTTP route and then to our model. So, if we take a look now at the routing, I already mentioned earlier the differences like on the old side or like the round robin principle principle like with services, we just have like it looks at the load of the pod and it says, okay, request, that's my pod with the lowest load. Let's send it there. And then maybe it's not efficient, maybe it's not based on the cache and even

**[5:41](https://www.youtube.com/watch?v=ymgukAwlT8c&t=341s)** like in the end you have a higher bill because the load is not smartly separate. So, with that you can use the inference extension. So the the request goes through the client then to the gateway API and then to the inference pool. And what is does the endpoint picker looks like, okay, which pod is using um uh KV checks the KV cache, the prefix, and also the low rank adapters. Is it like smart to use it or it does I have to calculate twice or is it already calculating this prefix and then it choose the right port? So now we know like how we get to the model, but how do we put now on every token uh name? So for this example today we

**[6:30](https://www.youtube.com/watch?v=ymgukAwlT8c&t=390s)** use agent gateway as our AI aware gateway. You can basically use like every gateway that supports the inference extension. That's the most important part. And then um yeah. So it goes through the now the request through the from the client to the agent gateway, then to the agent gateway gateway backend. We also take a closer look later on the agent gateway backend and then to the inference pool and then to the model. So one thing we have to do before um speak about the differences is to put also a cost to our local models because if you run in your local model it's also spending um some money. So that's like a really easy calculation you can do um like say okay I've pay this much GPU hour, I have this much

**[7:21](https://www.youtube.com/watch?v=ymgukAwlT8c&t=441s)** tokens and then divide it and then you get like okay you pay like for example 40 cents per tokens. It's not a production calculation, it's just like to visualize it. Um yeah. So also with the backend already mentioned you can do like then cool things to do like budget limits. So if you want to uh say our ML research team just is is just allowed to spend 60,000 tokens and not more. So and the other teams can still work if like one team rich reaches the limit of the token consumption. Also one thing you can implement is like a failover scenario, like what happens if our local LLM reaches the limits or is going down in the other cluster and then you can

**[8:09](https://www.youtube.com/watch?v=ymgukAwlT8c&t=489s)** say okay uh if we have a higher peak of requests or something happens, we just switch to our cloud large language model and we're safe to go. But it's important to mention like the cost depends like on every model as the most people know. And yeah, also with the um AI aware gateway you can do like guard rails so that's also nice to have because then never personal information reaches the model itself and it produces even no cost because tokens are nowadays expensive. So now the big question is, can we split the bill by team live? So fingers crossed. And yeah, for our demo we use kind as

**[8:57](https://www.youtube.com/watch?v=ymgukAwlT8c&t=537s)** our local cluster. Everything runs on the computer. Uh we have agent gateway for for our AI aware gateway. And then we use KServe for the inference serving. One thing to mention, there's also a cert manager running in the cluster today, but it's not scope of the presentation, but just you know, it's in this case required for KServe. And yeah, that's our demo setup with our kind cluster where everything is running, the gateway and then it goes through our model. And then there's also cloud LM that says, okay, that's our cloud. And then we're going to send from the outside some requests to our model and from the inside the cluster some requests so you can see it's worked

**[9:46](https://www.youtube.com/watch?v=ymgukAwlT8c&t=586s)** works from the outside as well from the inside the cluster. If you want to follow the demo, feel free to scan the QR code or open the repo by yourself. You can try it out at home and set it up by yourself. So all right. So you can see our our model is already running. We go up here. So let's let's do first check how it would be in the old world. So you send a normal request to your model, you get a 200 back. If you take a look into your normal gateway API logs, you just see okay it's a 200 and a protocol, but you don't see

**[10:35](https://www.youtube.com/watch?v=ymgukAwlT8c&t=635s)** how much token you use, you don't know nothing like which model you spoke to. So now we're going to try it with the inference extension. We send again just a basic request. The request looks same, you you get a 200 back, but now we can take a look into the logs. And now there's all the interesting stuff. Still you get the basic logs, but now you see okay the mock LLM answers we spent six input tokens, we spent one output token. And you have all these information what you didn't had before. Now on this of course you can import it to your monitoring tool and do like all the metric stuff and that's pretty nice. And yeah, and now we did it just with a

**[11:26](https://www.youtube.com/watch?v=ymgukAwlT8c&t=686s)** basic curl, but of course we want to do it now by our teams. And so there's some mock teams and then we're going to send some traffic as well. So the ML research and the support teams now sending traffic from outside the cluster and the data and the platform team send some traffic from inside the cluster to our model. And then now you see okay I think like before like the ML research team just sent three requests, they're probably not spending the most of the money because they just have less traffic. But now if we take a look at our traffic, we're going to see like okay actually the ML research just had three requests, but they spent the most amount

**[12:13](https://www.youtube.com/watch?v=ymgukAwlT8c&t=733s)** of tokens, and that means also the most amount of money. So, now we saw what's possible like at the token side and see all the tokens. But now we can try also the guard rates that I mentioned earlier in the presentation. If we now send, okay, the support team answers for some reason, okay, my credit card number is this, and we get already rejected, and the credit card number never reached the model itself, and already get blocked at the gateway. So, what we can also do is like, okay, say, let's do the ML research team does a

**[12:59](https://www.youtube.com/watch?v=ymgukAwlT8c&t=779s)** lot of research and spends a lot of tokens. And then we're going to see, okay, first we get just 200 backs, but after some time they spent 60,000 token limit, and then they just get 429 back for the next hour or day, whatever we configured. We can send the requests again, and now we see again they're it's not answering. But we can send the request again just from another team, let's say the support team wants still use the model and do some other stuff, and the support team gets still a 200 back, and this can still work. So, now we can also try the failover scenario.

**[13:47](https://www.youtube.com/watch?v=ymgukAwlT8c&t=827s)** When we're going to apply the scenario, and then we see, okay, our mock LM is answering, we get a 200 back everything normal. But now let's say our mock LM goes down or something happens to it, and we say here, okay, first answering the mock LM, we get a 200 back, but it goes down for some reason, We got a 500 back and then the cloud LM instantly jumps in and we get 200 back and the user don't get any interruption in their workflow and can use your application as usual. So

**[14:37](https://www.youtube.com/watch?v=ymgukAwlT8c&t=877s)** back to the presentation. So now we have a bill and can tell okay every team how much they used, how much they spend for tokens and separated by team and yeah so what we learned all in all meta tokens not request tokens lie request lie to you. Put a name on every token control the spend at the gateway already. You can do it already at the gateway and built on standards as usual and keep the policy thin. And yeah if you want to connect with other contributors feel free to either join the K-Serve CNCF Slack channel or the agent gateway

**[15:25](https://www.youtube.com/watch?v=ymgukAwlT8c&t=925s)** Discord or you can try it out by yourself using the guide on the K-Serve site or agent gateway site in the docs and yeah actually that was my first talk at KubeCon. So please leave some feedback. Would really appreciate. Yeah enjoy the rest of the evening. Thank you. >> [applause]
