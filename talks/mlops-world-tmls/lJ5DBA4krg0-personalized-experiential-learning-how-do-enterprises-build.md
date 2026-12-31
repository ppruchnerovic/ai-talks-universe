---
id: lJ5DBA4krg0
title: "Personalized Experiential Learning: How Do Enterprises Build AI Agents That Learn and Adapt"
slug: personalized-experiential-learning-how-do-enterprises-build
conference: mlops-world-tmls
conference_name: "MLOps World / Toronto Machine Learning Summit"
category: "Practitioner AI conferences"
edition: "MLOps World / TMLS"
year: 2026
speakers: []
channel: "Toronto Machine Learning Society (TMLS)"
duration_min: 29
published_at: 2026-12-28T18:01:44Z
video_id: lJ5DBA4krg0
url: https://www.youtube.com/watch?v=lJ5DBA4krg0
youtube_url: https://www.youtube.com/watch?v=lJ5DBA4krg0
tags: ["machine learning", "artificial intelligence", "data science", "machine learning simplified", "automated machine learning", "developers", "Automated ML", "ml", "machine learning operations", "mlops", "education"]
topics: ["Agents & orchestration", "Classic ML & data science", "Data engineering & MLOps"]
transcript: true
---

# Personalized Experiential Learning: How Do Enterprises Build AI Agents That Learn and Adapt

**Speaker not identified**

`MLOps World / Toronto Machine Learning Summit` · `MLOps World / TMLS` · `2026` · `29 min`

`#machine learning` `#artificial intelligence` `#data science` `#machine learning simplified` `#automated machine learning` `#developers` `#Automated ML` `#ml` `#machine learning operations` `#mlops` `#education`

[Watch the recording](https://www.youtube.com/watch?v=lJ5DBA4krg0) · [Conference site](https://mlopsworld.com/)

## Description

Kumaran Ponnambalam, Principal ML Engineer, Cisco Systems Inc

About the Speaker:
Kumaran Ponnambalam is a technology leader with 20+ years of experience in Generative AI, Machine Learning, Data and Analytics. His focus is on creating robust, scalable Gen AI models and services to drive effective business solutions. He is currently leading Generative AI initiatives at Cisco, building next-generation AI innovations and products to help enterprises. In his previous roles, he has built conversational bots, ML platforms, data pipelines and cloud services. A frequent speaker at technology conferences, he has also authored several courses on the LinkedIn Learning Platform  in Generative AI and Machine Learning.

Abstract:
This session examines how a traditionally static enterprise agent workflow was redesigned around AI-driven adaptation. In most enterprise settings, agent behavior is defined through fixed prompts, rules, and workflows that apply broadly across users and tenants. We redesigned that model into an adaptive agent architecture built around explicit policy layers, feedback loops, and governed personalization. Structurally, this changed the system from one-time configuration to continuous learning: policies were separated from model reasoning, policy scope was organized across global, tenant, and user levels, and agent behavior was connected to both explicit and implicit feedback signals that could influence future decisions.

The session will focus on what changed in the system architecture and operating model to support this shift. It will cover how policy-driven personalization was introduced, how feedback became part of the runtime and improvement loop, and how adaptation was managed without losing enterprise control. It will also discuss the practical challenges that emerged when moving from static agents to adaptive ones, including handling conflicting user and tenant needs, keeping personalization aligned with core guardrails, and making behavior changes observable and manageable in production.

Attendees will walk away with a practical understanding of how to redesign enterprise agent workflows around adaptive AI capabilities. They will learn the core concepts behind Personalized Experiential Learning, the structural changes needed to support policy-based adaptation, and the key lessons and best practices for making adaptive agents workable in real enterprise environments. They should leave better equipped to think about how to introduce governed personalization, feedback-driven improvement, and policy evolution into their own AI agent systems.

## Transcript

*1,157 words · source: supa (en, exact timings)*

**[0:08](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=8s)** So, we start with >> Now, this is: I didn't neglect the

**[2:05](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=125s)** "but." And requirements vary based on the... so we are trying to say what happens? Then the customer starts complaining, then we make one change to make one. When we look at that's another challenge we have, that is very... I would move from just one.

**[3:09](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=189s)** So, an example that we would use... we end up... so we try to... but this is where. >> and then we realize that risk. How

**[4:06](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=246s)** customers supposed to So this is the system that we built and then in this system every decision that we make it is based on policy. A policy is nothing but a set of business rules based on which we make a decision. So we will see more of policies essentially policy Now we talk let's talk about the policy layer. Now the policy layer you can

**[4:54](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=294s)** simply say it's just a part of the system So typically we have this policy context that we get which The policies are first Policy changes are more

**[6:00](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=360s)** Once we have the policy we want to understand which part of the policy >> Important we came up with what we call as a spoke activation. When is this policy activated? There are two types of activation. One is the policy which is the policy. The policy is always on for all customers. Or it can be conditional, which is that policy is activated only for given condition. And then we have spoke which is So what is it global universal policies then? That what what can policies

**[6:49](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=409s)** provide? The first thing is the role of the agent itself. What kind of hard core barriers that you have for the agent to These are what we call global universal policies that typically we change. And a global conditional policy typically is Now then you have what we call the tenant specific policies. And this is where we So when you say connect universal, these are typically which are necessarily the tenants can

**[7:47](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=467s)** override the global conditional rules or they can have to they can enforce more and they can say not for me I want this to be changed. So we kind of set policies qualify and each box gets a different >> Let's look at an example matrix for So in this case, the global universal will be like just the definition of the which means So we have this four box system

**[9:20](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=560s)** of policies. And this also means that for the We put all these in a database and all the So one will be those policies that apply based on the This is an example of a policy file for this >> And in terms of precedence, which policy

**[10:19](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=619s)** always So because the policies So the global universal policy And anything So

**[11:07](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=667s)** so much for the policies. So as I said, the policy So this is the standard. And then comes the question of Whenever we talk about experiential In our case, the problem was that we got

**[11:58](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=718s)** 2,000 You can't manage >> Rather than that, why can't we use the policy documents as the source of knowledge? And why can't we use the same principles of reinforcement learning to keep updating the policy documents? So the classic RL group is essentially

**[12:49](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=769s)** you have a policy, you act according to the policy, you then get a reward from the environment, and based on the reward, you update the policy. In our case, the policy is already there. Based on user feedback, we create one of attempted performance. And then that is you are not changing the base policy but creating an additional Then that is used in future recommendations. Even to the user and see how the user reacts to that. If that is possible, then we update our base policy. This is kind of our approach. Going forward,

**[14:20](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=860s)** >> Exploration and baby sampling is exploring the changes. Policy evaluation is based on. The last region is. Let's look at how this policy works. So we have the policies tools. Now, what we do with the feedback is

**[15:10](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=910s)** that Once then analyze the feedback Then we also have a global condition. So global Let's look at the feedback. So you get

**[15:58](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=958s)** feedback from the users. Now the feedback could be coming over a base policy or it could be coming when you show that and then you will and we consider this feedback. We take the separate for that. If not, we classify what type of feedback. Remember that the feedback would be also about the quality of the We got to clarify and understand which one lead to policy and which part of the policy. That's what we more feedback and understand that balance that we Once we have the

**[16:57](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1017s)** that is only But we do update the base policy. This is some kind of We look at the third one If the thing is about If you look at how the

**[18:07](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1087s)** Again, we also do >> and force more rules but you didn't match. So we also want to check that what you can try to do. But any place you get an anomaly,

**[20:17](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1217s)** a positive reaction, >> user priority. These are all examples of We go and group and match. So we group

**[21:19](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1279s)** all the Also, we have that So

**[22:38](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1358s)** in this case After exploration

**[24:11](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1451s)** So this is just a >> We have time for a few quick questions.

**[26:12](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1572s)** >> So, similar >> like the agent to have like a >> Another thing about and the reason why

**[27:00](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1620s)** we are doing all this condition is that only those that pass the conditions go into the The conditions are outside of the So only those parts is going to Yes, it's not one >> Hi, designer, not a developer.

**[27:59](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1679s)** So, quick question. I might have missed it in the context, but when you say so, if you're thinking of an enterprise, you know, it does a lot of this with technical people. So, I guess the question is, is the endpoint somewhere where they're accessing all these policies? Are they maybe interacting and >> user interface. So this example is a start started with the risk recommendation. So there are the user interface where they will go and say it's actually a part of a bigger bigger workflow which is migration project. Migration project is a user use the user

**[28:48](https://www.youtube.com/watch?v=lJ5DBA4krg0&t=1728s)** interface for people to go outside the project and everything. As a part of it, they go to risk analysis page and then after some time they will be shown a list of here are the risks. And then they have a way to provide feedback on the risk, right? So it's the user interact with it. They don't have a general purpose thing of they can ask a question. And then the feedback system then takes the input which is the
