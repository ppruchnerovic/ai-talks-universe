---
id: vJNrnBdIqfg
title: "Object Capabilities for AI Agents: Preventing Credential Leaks in Agentic Runtimes"
slug: object-capabilities-for-ai-agents-preventing-credential
conference: qcon-infoq
conference_name: "QCon / InfoQ Dev Summit"
category: "General software conferences"
edition: "InfoQ"
year: 2026
speakers: []
channel: "InfoQ"
duration_min: 24
published_at: 2026-12-07T10:08:24Z
video_id: vJNrnBdIqfg
url: https://www.youtube.com/watch?v=vJNrnBdIqfg
youtube_url: https://www.youtube.com/watch?v=vJNrnBdIqfg
tags: []
topics: ["Agents & orchestration", "Enterprise adoption & strategy"]
transcript: true
---

# Object Capabilities for AI Agents: Preventing Credential Leaks in Agentic Runtimes

**Speaker not identified**

`QCon / InfoQ Dev Summit` · `InfoQ` · `2026` · `24 min`

[Watch the recording](https://www.youtube.com/watch?v=vJNrnBdIqfg) · [Conference site](https://qconferences.com/)

## Description

In this podcast episode, Ariadne Conill and Kavitha Daula from Edera detail how object capability-based bounded authority (OCAP) simplifies isolation by attaching authority directly to transferable capability objects rather than granting broad ambient permissions. For AI agentic workloads, this mechanism prevents credential leaking (such as OAuth 2 tokens) caused by prompt injection by routing API requests through a local broker that holds the necessary authority on the agent's behalf.

Read a transcript of this interview: https://bit.ly/4B8Quj1

Newsletter:
Subscribe to the Software Architects' Newsletter, a monthly roundup of the patterns and technologies senior practitioners are working through, with the news and lessons from people doing the work: https://www.infoq.com/software-architects-newsletter

QCon Online Certification Programs:
QCon’s online cohorts put you in a small group of senior engineers and architects from other companies who face the same decisions. You bring a real decision from your job and work through it using approaches from QCon talks. You write up what you learned as an article, which makes you put the trade-offs into words before your next proposal at work. You leave with new approaches, or confirmation that the calls you’re already making are the right ones. See dates:

Upcoming Events:
QCon AI New York 2026 - AI Engineering Conference (December 15-16, 2026)

QCon London 2027 (April 13-16, 2027)

QCon AI Boston 2027 - AI Engineering Conference (July 8-9, 2027)

The InfoQ Podcasts:
Weekly conversations with senior software leaders about how they build systems and teams, including what they'd do differently. Listen to all our podcasts and read interview transcripts:
The InfoQ Podcast: https://www.infoq.com/podcasts/
Engineering Culture Podcast by InfoQ: https://www.infoq.com/podcasts/#engineering_culture
Generally AI: https://www.infoq.com/generally-ai-podcast/
Follow InfoQ:
Mastodon: https://techhub.social/@infoq
X: https://x.com/InfoQ
YouTube: https://www.youtube.com/infoq
Bluesky: https://bsky.app/profile/infoq.com

Write for InfoQ:
Share what you've learned building software with a community of senior practitioners, and get your work in front of the people who read InfoQ. https://www.infoq.com/write-for-infoq

## Transcript

*3,006 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=0s)** How much authority should an AI agent have? At Cucon AI New York, learn how senior practitioners set permissions and evaluate agents in production. Use their experience to decide whether your own agents need boundaries and checks before release. Join us December 15th and 16th, 2026 at the Western Jersey City Newport. Explore the program at new york.con.ai. [music] Hello everybody. I'm Olympov, an info curator and today I have with me Ariadne Connell and Kavida to talk about probably the latest thing coming from Edera and that's object bounded

**[0:50](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=50s)** authority. Hopefully I didn't miss one. I know I missed one of the words but can you please introduce yourself and then um talk about the impact that your work has brought? >> I can start. I'm Kabin Da I'm the VP of engineering ata and um the work was mainly done by Ariadne. She will be the one leading this whole podcast to answer most of your questions. It is object capabilities bounded a authority or the capabilities is the word you missed. That's it. I'll give it to Ariadne. >> Uh, hi. I'm Ariadne. I'm a co-founder and distinguished engineer at Adera. and all of this object capability stuff has been kind of this 2-year project that

**[1:39](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=99s)** we've been doing in the background because if you have perfect isolation that's not particularly useful for doing arbitrary forms of computation. So essentially our goal was to allow people to leverage isolation as a primitive more effectively. >> Okay, great. Thank you. What's your target audience? What's the persona that you had in mind when putting this together? >> Platform engineers and security engineers mostly. Um, >> okay. You're thinking about enterprise mainly right? >> Yeah. >> Okay. Go ahead. Uh so the idea with uh using object capabilities to represent authority which is how we landed at object capability based bounded

**[2:28](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=148s)** authority uh or OKAP bounded authority as we like to call it. The way that we arrived at that and the purpose behind that was to give a very simple primitive that the typical software engineer could learn how to leverage in like 5 to 10 minutes of just messing around with it. The reason why that is is because normally when you talk about capability systems, it comes with like hundreds of pages of literature that you have to read before any of it makes sense. I think Fuchsia, for example, tried to implement a capability system in a practical way similar to what we did, but of course, Fuchsia kind of has an

**[3:17](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=197s)** unclear future at this point. >> Ariadne, can you get folks up to date on what object capabilities are so that we could get everybody on to speed? That's one thing which has been a thing for me. >> Yeah, I can do that. So, essentially if you think about an object capability in the classical terms like a car key is a form of object capability because if you possess a car key then you can start the car that is paired to that car key and you can also transfer that car key to somebody else like if you want to let them borrow your car. Not that I would recommend anybody do that in these ages, but um the point is that the authority is bound to the object that you can pass

**[4:09](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=249s)** around. And so what that allows you to do, especially with like Agentic, is that the operator can go and get all of the authority pieces that an agent would need and delegate them to the agent in a transparent way without risking the agent having more access than is intended. Because essentially what you can do is something called authority attenuation where you take the larger ambient authority that you possess and then you can narrow that down and hand that to an agent as an object capability to make use of. >> Okay, thank you for clarifying that. So shortly you'll want to have the ability

**[4:59](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=299s)** of providing the access to to the agent without risking on the agent having the ability of getting more access than actually intended. Right. >> Yes. Because a lot of the security incidents involving agentic have to do with agents possessing uh more authority than they actually need to do their work because operators just give the agents full ambient authority in many cases which leads to agents leaking like Olaf 2 tokens for example through prompt injection. and things like that. So what the object capability

**[5:47](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=347s)** work allows us to do is instead of providing ooth 2 tokens and other valuable targets to these agents instead what they can do is make their necessary API calls etc by using an object capability instead and the object capability holds the authority on the agent's behalf and So the capability contains the OO2 token for example, but the agent can't reach into the capability and pull that OOP token out. The only way that the OP2 token could be used is through uh invoking the capability in the way that it is intended to be invoked. Is

**[6:36](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=396s)** there a possibility for operator related issues which can cause security challenges with this model like the ID10 issues? >> Yeah, I mean misconfiguration is always a risk with any sort of security tooling. However, the nice thing about object capabilities is that the exposure from some sort of misisconfiguration incident is typically narrower than if you accidentally give an agent ambient authority. The reason why is because in the process of configuring these capabilities, you're already narrowing that authority down to scope it to each individual capability that you want to

**[7:27](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=447s)** grant. You could do a capability that just grants everything. And obviously that is going to be no different than just granting ambient authority to an agent. But that is not normally the intended use case for using capabilities. >> So to just see whether I understand it correctly. So you actually have the token as you gave an example the oath token which is wrapped into the capability and depending on the context it can invoke uh the given capability and have ask for access. Did I understand that correctly? By possessing access to the capability, it has the access to whatever that token

**[8:15](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=495s)** represents. However, the capability limits the types of API calls that are allowed through. Uh for example, say we have like uh an agent that wants to open and post to GitHub issues. GitHub you know applications have a wide range of authority that can be associated with token. What we can do with capabilities is say you can use this this and this API but not these other APIs and if you use the authorized APIs then it'll inject the token. if you don't use the authorized APIs then it won't and you'll get an error. Does that make sense?

**[9:05](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=545s)** >> Yeah, thank you. What I wanted to ask is in terms of the dynamic policy and usually when an agent starts doing something and it has like a lot of back and forths and dynamic list would an object capability hinder that that part you need to reconfigure or is it a possibility to give it more access through configuration or how would those kind of things work? So to understand your question, you're asking >> I'm asking whether you can narrow or um or extend the capability dynamically or you have multiple capabilities um around a given token. >> Yeah, you can create as many capabilities around a given token as you want. So, for example, the way I would recommend doing the previous thing that

**[9:54](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=594s)** we were talking about, like an agent wanting to use GitHub, what you do is you create different capabilities for each uh API that you want the agent to be able to use. And so what that allows you to do is you have this pool of capabilities that you can draw from when you're bringing up and spinning down agents that allow you to narrow its access to each specific task. You can also dynamically configure capabilities on the Adera platform. This is done through our APIs and command line tools and so on. They're not like static per se. >> Can you elaborate on that? >> Right. So we have something called agent runtime which is a set of CRDs and a

**[10:49](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=649s)** little library that kind of wraps everything. A CRD is a Kubernetes thing. it's not important but essentially if you use Kubernetes uh it gives you a very simple interface for dynamically provisioning and taking away object capabilities and also connecting those object capabilities to other Kubernetes pods. So in that way that's how you would accomplish dynamic configuration of them on our platform. Okay, thank you for sharing. In the initial post, uh there was a discussion about cap curl and cap pseudo. What's the role of these tools that you I think you authored play in this whole ecosystem?

**[11:38](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=698s)** >> So the entire concept behind uh OKAP founded authority kind of started 2 and 1/2 years ago with capsudo. The reason I made cap pseudo in the first place was I really am opposed to uh suid privileged binaries on a a Linux machine basically like I want to be able to run Linux machines without SUID binaries because uh a vulnerability in an SUID binary is basically a free path to root access. Basically, you can see that with like traditional pseudo for example, like there are tons and tons and tons and tons of exploits against pseudo that have existed over

**[12:25](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=745s)** the years and it's because pseudo is this very complex piece of software that is also suid root. So if you can pop sudo, you can get root. So the motive in implementing cap pseudo was that you would have a very very lightweight Damon instead that ran as root and uh no suid binary. Instead, it just connects to the Damon and then the Damon launches a new process on your behalf and then it wires everything together so that you have an interactive session that is root without having to use SUID to make that transition. Basically, cap curl came quite a bit later, but

**[13:17](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=797s)** essentially we integrated the cap pseudo protocol into the Adera platform to support originally just RPCing across different zones. Um, we refer to like microBVMs and container workloads and so on in the Adera platform as zones. So what the capsudo protocol allowed us to do was do a very lightweight RPC across zones. And from that we started experimenting with things like capcurl which uses the same cap pseudo protocol underneath but instead of being like a command invocation it's you know go fetch this URI and give me the result.

**[14:08](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=848s)** And so what capsudo and cap curl provide are reference implementations of the underlying capsudo protocol in regard to using them in the adera platform. So for example, Adera provides a broker that speaks to Capsudo protocol and speaks the capcurl variant of the same protocol that you can use the reference capsudo and capcurl tools with in order to invoke these object capabilities to do work on your behalf. >> Okay, thank you for clarifying that. And probably it's about cap curl. uh how will it handle the um stateful authentication like spiring oath refreshes and multi-step handshakes

**[14:58](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=898s)** behind the scenes without leaking error details. >> Um so the cap curl the authority lives in the broker so it doesn't live in the workload at all. Um so the broker is basically responsible for handling refresh tokens and that sort of thing. Normally what you would do is you would acquire an ooth token or whatever equivalent authentication token or certificate or whatever through um whatever typical onboarding mechanism a platform uses to onboard like a new client or bot or whatever. And then you would hook that into cap curl and then cap curl would then provide limited

**[15:49](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=949s)** access using uh you know token wrapped in a capability. >> Okay, let's think about the MCP server that fires dozens of API requests rapidly. How is that broker brokered? Is it at the request level or is it per connection or >> it's at the request level? You can do like request pooling. So, >> okay, >> if you have one connection, you can have multiple requests going over that one. >> Okay. Uh, is there any latency tradeoff in this whole setup? >> The broker lives on the same host as the workload. So, the latency effect maybe a few milliseconds at most.

**[16:37](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=997s)** >> Okay, that sounds quite positive. Thank you. So you guys talked about project lunchbox. How is that in the whole ecosystem because I understand it's a bigger story that you have on your agenda. >> So lunchbox is when I mentioned agent runtime earlier we renamed lunchbox to agent. Essentially, what Launchbox or now agent runtime does is it takes these low-level object capability primitives and builds them up into a more useful set of tools for like the typical AI practitioner, for example, because we don't want like somebody working with AI to have to go research a bunch of

**[17:28](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=1048s)** capability papers and all of that uh so essentially what agent runtime does is it gives you some opinionated and practical tools to build on that leverage the underlying object capability technology. [clears throat] >> Okay, thank you. And when we are discussing about multi- aent because nowadays everybody's looking into spawning a lot of sub aents to divide work. uh how does the bounded authority ensure that those sub aents only inherit a strictly attenuated subset of the parents capabilities? >> Well, that's a complicated question because it ultimately depends on how the agent swarming is being done. At most, the agents can only acquire

**[18:21](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=1101s)** whatever capabilities the parent is granted. The parent would have to then go and attenuate capabilities further if they wanted to limit the capabilities further to the sub aents basic. Does that make sense? >> Yes, it does. I'm just trying to wrap up my head to understand. So in this particular case the parent receives a capability giving it some kind of um authority and then it just passes attenuated capabilities to the sub agent depending on uh what's actually needed for the given sub agent. Would that >> exactly >> that makes sense. >> Okay. What's next? Right now we are still working on agent runtime mostly

**[19:12](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=1152s)** around um building something called CAPMCP although the person that is working on CAPMCP obviously isn't on this podcast but essentially what CAPMCP does is it's kind of like cap curl but you can turn MCP servers themselves into the same sort of capability. Well, CAPMCP lets you do two things. Number one, it provides more narrowed access to MCP servers, but also it allows you to invoke capabilities through an MCP server. So, it's kind of a twoin one basically. But essentially what Capcp does is it kind of integrates all of this into a format that's more

**[20:02](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=1202s)** accessible to the pre-existing MCP environment. And that's basically the focus of the work right now is tying all of this into MCP. >> Okay, good. Is there um any any other question that I should have asked but I failed to to ask? that's important for our listeners. >> Can't really think of any. I think we basically covered it. >> And can you talk about like people with existing infra, how can they use our current capabilities a little more so that they understand there's no real rewrite going on from their perspective. >> Sure, I can do that. So the nice benefit of what we've implemented with object capabilities for bounded authority is that this is something that's intended

**[20:53](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=1253s)** to be retrofitted in at an incremental pace. So the idea is today your application probably has no awareness of any of this because you're probably just hearing about this now on this podcast for example. What our system allows you to do is for example you can have your application running as it is today and then incrementally move it over to capabilities and then once you've fully moved the application over to capabilities like say a year down the line or whatever um I guess with like all of this agentic coding you could probably do it like in a week or two now but Um once you've migrated to using capabilities, what you

**[21:44](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=1304s)** can do for example is turn networking off and thus restrict uh information coming in or out of an agentic workload through the capabilities. And what that gets you is a number of security advantages. For example, like data xfiltration becomes a lot more difficult because you don't have arbitrary network access anymore. Data has to flow through one or more authorized capabilities instead. The uh implication of that should be obvious, but basically if you are able to leverage capabilities fully, what that gets you is an incremental path to

**[22:34](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=1354s)** building a very hardened set of applications. That's basically all I have. It's it's just that you can incrementally move in that direction. you know you don't have to have all one or all the other. >> Are there any prerequisites that are needed for the infrastructure to start moving towards bounded capabilities? >> Largely no. You just need to have a platform where the capability stack is available. We have a reference implementation for both cap pseudo and cap curl and soon capmcp. These reference implementations can be leveraged outside of the Adera platform in order to build object capabilities

**[23:24](https://www.youtube.com/watch?v=vJNrnBdIqfg&t=1404s)** into your applications. >> Okay, thank you. That will be all on my side. Thank you, Arne. Thank you, Kavi. Have a great day and have a great weekend. >> Thank you. >> You too. >> Thank you. Bye. >> Bye. [music] >> [music]
