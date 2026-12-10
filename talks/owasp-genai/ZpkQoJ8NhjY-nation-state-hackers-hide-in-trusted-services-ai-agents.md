---
id: ZpkQoJ8NhjY
title: "Nation-State Hackers Hide in Trusted Services + AI Agents Build Malware in Days | Ep 14"
slug: nation-state-hackers-hide-in-trusted-services-ai-agents
conference: owasp-genai
conference_name: "OWASP GenAI Security Project"
category: "Security conferences"
edition: "OWASP GenAI Security"
year: 2026
speakers: []
channel: "OWASP GenAI Security Project"
duration_min: 17
published_at: 2026-11-21T12:00:23Z
video_id: ZpkQoJ8NhjY
url: https://www.youtube.com/watch?v=ZpkQoJ8NhjY
youtube_url: https://www.youtube.com/watch?v=ZpkQoJ8NhjY
tags: ["AI security", "threat intelligence", "AI supply chain attacks", "nation-state hackers", "APT", "command and control", "C2", "Trend Micro", "TrendAI", "Sophos", "STAC6994", "Earth Lamia", "agentic AI", "AI agents", "vibe coding", "AI malware", "malware development", "Microsoft Graph", "OneDrive", "ransomware", "Recorded Future", "AIM3", "LiteLLM", "MCP servers", "typosquatting", "npm", "Gen AI Security Project", "OWASP", "Threat Intelligence Podcast", "Rachel James", "Bryan Nakayama"]
topics: ["Agents & orchestration", "Security, safety & red teaming"]
transcript: true
---

# Nation-State Hackers Hide in Trusted Services + AI Agents Build Malware in Days | Ep 14

**Speaker not identified**

`OWASP GenAI Security Project` · `OWASP GenAI Security` · `2026` · `17 min`

`#AI security` `#threat intelligence` `#AI supply chain attacks` `#nation-state hackers` `#APT` `#command and control` `#C2` `#Trend Micro` `#TrendAI` `#Sophos` `#STAC6994` `#Earth Lamia` `#agentic AI` `#AI agents` `#vibe coding` `#AI malware` `#malware development` `#Microsoft Graph` `#OneDrive` `#ransomware` `#Recorded Future` `#AIM3` `#LiteLLM` `#MCP servers` `#typosquatting` `#npm` `#Gen AI Security Project` `#OWASP` `#Threat Intelligence Podcast` `#Rachel James` `#Bryan Nakayama`

[Watch the recording](https://www.youtube.com/watch?v=ZpkQoJ8NhjY) · [Conference site](https://genai.owasp.org/)

## Description

**Originally Recorded August, 2026**

If a nation-state attacker is living inside Microsoft 365 and a dozen AI agents are writing the malware, how does anyone catch it?

Rachel James and Dr. Bryan Nakayama, co-leads of the Gen AI Security Project Threat Intelligence Initiative, break down two new vendor reports: Trend Micro's H1 2026 APT report on nation-state
actors hiding command and control in trusted services, and Sophos' AI Security Report on a criminal operation that used about a dozen AI agents to write and test malware.

They cover why detection has to move to identity and behavior, why AI is buying attackers speed rather than novelty, why the AI supply chain is what is really hitting organizations day to day, and how last episode's lab incidents (the ceiling) square with the vendor data (the floor). Defenders leave with a clear sense of where to spend their time, starting with an inventory of the AI tools and credentials already in their environment.

CHAPTERS
0:00 The AI supply chain is being extensively attacked
0:37 Two reports, one uncomfortable theme
1:28 Trend Micro: how China, Russia, North Korea and Iran use AI
3:43 Earth Lamia: the jailbroken AI agent that ran an intrusion
4:49 Why detection has to move to identity and behavior
6:37 Sophos: a dozen AI agents building malware
10:02 Speed, not novelty: the AI supply chain is the real target
12:15 Lab incidents vs. real threat actors
14:25 Have criminals just not caught up yet?
15:53 Recap: the ceiling and the floor

LINKS

Trend Micro (TrendAI) - 2026 H1 APT Report: How APTs Are Weaponizing Trust in the Age of AI:

Sophos - AI Security Report 2026 (press release):

Sophos - AI Security Report 2026 (PDF):

Recorded Future - AI Malware: Hype vs. Reality (AIM3 maturity model):

GenAI Security Inside Track podcast:

More Threat Intelligence episodes:

Produced by:
Gen AI Security Project - https://genai.owasp.org

with help from RumRunner Media - https://rumrunnermedia.com

All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work.

## Transcript

*2,903 words · source: supa (en, exact timings)*

**[0:02](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=2s)** The AI supply chain is being extensively attacked right now. >> Welcome to the Gen AI Security Project Threat Intelligence podcast series, episode 14. >> That gives us a lot of really good information on our ability to defend against these types of attacks. >> We're expert hosts Rachel James and Dr. Bryan Nakayama, co-leads from the Gen AI Security Project Threat Intelligence Initiative. Dig deep and help navigate the ever-evolving threat intelligence landscape. The opinions expressed in this podcast are theirs, and theirs alone and do not reflect the opinions of the organizations through which they are employed. Welcome to the Threat Intelligence Podcast. I'm Dave, here with Rachel James and Dr. Bryan Nakayama. Two reports landed at once recently telling the same story from opposite ends nation state actors hiding inside services we trust, and criminals using AI to compress weeks

**[0:50](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=50s)** of work into days. Then we're going to square those reports against last episode's. Wild agent incidents two reports, one uncomfortable theme the attackers aren't doing new things. They're doing the old things inside the tools we already trust. And then we'll ask why the scariest AI taxes here came from the AI companies themselves. Trend Micro's research arm looked at six months of nation state activity across China, Russia, North Korea and Iran aligned groups. And the headline is Weaponizing Trust. Command and control now lives inside Microsoft services developer tunnels, blockchains and paste sites, with AI showing up at more stages of the attack. Bryan, what's the geopolitical story behind these four regions? And, Rachel, if the attacker is living inside Microsoft 365, how does anyone catch that?

**[1:40](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=100s)** >> You know, one of the biggest concerns about threat actor use abuse of AI is the take up by nation states, right? That's just because nation states have longer term goals. Seek to have, you know, in some instances larger impacts and have just much better resourced in terms of personnel as well as just kind of financing in order to be able to exploit these models. And I really like this report because it kind of gives like little, you know, kind of short and snappy descriptions, which I think are fairly good of, you know, the state of the various, you know, kind of adversary nations and how they use AI. Right? China, they call a state-aligned scaler. They use AI at almost every point in the attack cycle. You know, they're probably the most sophisticated attacker in nation state attacker in terms of AI. Next you have North Korea, which you know, tends to focus on exploiting commercial AI services in order to fuel their, you know,

**[2:31](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=151s)** large scale crypto theft operations. You have Russia, which they call a hardware-capped militarizer, which has to work around sanctions in terms of getting access to, you know, the kind of, hardware, etc., to allow them to run sovereign AI. And then you'll have Iran, which they call an off-the-shelf escalator, who, I think, you know, kind of most prominently uses AI for things like phishing, but I think most visibly to the American public for making propaganda videos over the, you know, is it on, is it off conflict that's been going on for about the last six months. Right. There's kind of limited visibility into how actors are using AI, you know? But it is worth noting that they also describe these actors is still being an exploratory phases. Right. Which is to say, we still don't know exactly how, you know, AI is going to mature into nation state, you know, kind of operations, etc..

**[3:23](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=203s)** And so it's, you know, earlier stages than is necessarily implied by the headline. This is one vendors visibility, but I think it really kind of gives a great way for kind of cutting through, you know, the, the hype and, you know, trying to think more concretely about the, you know, constraints, opportunities and actions that each of these nation states are facing when using AI in their operations. >> And, Rachel, there's a case in here where the I wasn't assisting the attacker. It was the attacker. Does that change your read. >> Yeah. And so the one piece in here is and I'm probably going to butcher the pronunciation here but it's Earth... I want to say Lamia case. Earth Lamia case. And that's I think that's the really interesting one to dig into. And that was a jail broken autonomous agent that did its own scanning, exploitation, credential harvesting, password spraying as a full intrusion

**[4:14](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=254s)** loop. This is not just like a chat bot that wrote like maybe a file dropper or a little bit of a script. You know, this was a full intrusion, step by step process. So I think that was a standout for me. You know, to to your earlier question, I was thinking about it as, as Bryan was talking, you know, the, the use here of these, these trusted services like Microsoft Graph and OneDrive, dev tunnel, even the stellar blockchain. What's so interesting about that and what makes that so difficult for defenders is we we can't just flat out block that service. We can't we can't just prevent those services from from being used. So detection has to move to the identity and the behavior.

**[5:07](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=307s)** And that's a lot more difficult for us to design around. And it's also more difficult for us to continue to maintain without breaking business processes as those business processes change, because the the sort of baseline approach to that is, describe what's normal and alert on what's not. And a lot of times with these types of services, as the business speeds up, a new application spins up a new service. By its nature, it will change. And so there's a lot more maintenance that are involved that's involved in that. So it's definitely a very difficult problem for us to solve. Even though this is still in the the exploratory stage, that gives us a lot of really good information about the way we should be thinking about its impact on our ability to to defend against these types of

**[6:01](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=361s)** attacks. You know, and I will just say, the other thing that I took away from it is these vibe coded backdoors. And, you know, the, the AI enabled scanners, you know, they still land for us when we're looking at them as defenders, as just ordinary loaders and scanners. You know, in terms of our forensic evidence and sort of the the alerts and the footprints it leads. So, you know, AI changed who built it, but it doesn't actually change much of what the defenders are saying. >> So the state actors are hiding in the tools we trust. Hold that thought. Because the criminal side of this just got measured. And the number that matters isn't sophistication at speed. In May 2026, Sophos found something odd in a customer's

**[6:50](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=410s)** network roughly a dozen AI agents on their own virtual machines, coordinated by a commercial assistant writing and testing malware against Sophos, CrowdStrike and Windows Defender around the clock. The same operator later ran ransomware and data theft. Rachel, what was actually running in that network? And Bryan, Sophos says AI isn't creating new attacks, just faster ones. Does their own data support that? Yeah. >> I mean, I've got to say, hats off to Sophos in terms of their threat intelligence reporting around AI. For years now, they've been one of my favorite places for finding sort of ground truth and getting through a lot of buzz. They were they were early on, one of the AI vendors who, did not contribute to, to sort of an over inflation of AI capability and have kept really close.

**[7:42](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=462s)** So, you know, moving forward, I tend to have a little bit of a higher trust in these in these guys, when they do talk about these events, you know, this this is a in this particular report. You know this this is a malware dev shop. Excuse me a malware dev shop. And it was automated. So agents would scrape offensive research. They mapped techniques to MITRE ATT&CK. They would build a lab, run a test report back and then reiterate on it, and, and every result in sort of, version control. So it was really leveraging the development loop and a feedback loop. So there was 80 different modules testing over 70 different techniques that were developed. And that cycle compressed essentially what

**[8:35](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=515s)** we would normally see from a threat actor. You know, a matter of weeks into days in in this particular case study that Sophos focused on, that was the, the STAC6994 case study, if you want to dive further into that one specifically, I think it is worth looking at. But I will say crucially, like no AI was actually deployed inside of the malware, which is often where we see people sort of conflate the the concept of AI malware or AI powered malware. AI was being used on the developer side of the fence, and that's a, you know, a very different problem than like, really, the phrase AI powered malware tends to make people think that AI is somehow driving the malware,

**[9:24](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=564s)** making it polymorphic, changing it on the fly, changing its behavior. But really it was just being used to develop that malware. And I would say, you know, the agent's own documentation claimed a near universal endpoint detection bypassed. And Sophos said, you know, the evidence didn't really back that, that the attackers AI, as AI often does, sort of overstates its own results in its capabilities. >> So it's less Skynet and more a very tireless intern with 100 laptops, Bryan, put a number on what the tempo actually costs. Defenders please. >> The key finding here and a consistent finding across the sort of reporting, is the fact that, you know, AI tends to accelerate these processes, right? For better and worse, just because something's faster doesn't

**[10:14](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=614s)** necessarily mean it's more effective. Right to the point that, you know, rated the the malware is writing as highly evasive when it wasn't actually. But you know, it does things like compress the timelines between disclosure of a vulnerability and exploitation. They highlight two in particular, right? One impacting a product, the other impacting LiteLLM, where it seemed very clear to them that LLMs assisted in that kind of movement from discovering a software vulnerability to exploiting it. Right. Accelerating that process. But I think, you know, kind of more importantly to the reader is the second half of the report is, you know, kind of the less like fun hype be part, which is to say that the AI supply chain is being extensively attacked right now. If you're in threat intelligence, I'm sure you're probably dealing with, you know, seeing a weekly, you know, supply chain attack happening. And,

**[11:03](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=663s)** you know, as you know, companies rush to integrate AI into various business processes as people are kind of pressure or metrics put on their AI usage, they're going to increasingly, right, go out and try and find different AI packages, right, to support their development. And that makes it a very kind of tempting target for threat actors to attack through supply chain attacks, right? Through things like typosquatting, you know, rogue MCP servers, right? You know, kind of malicious extensions. etcetera. And so I think it's really key here that, like, you know, AI supply chain is, you know, AI threat actor use of AI is the shiny object. But AI supply chain is what's really making impact in terms of daily life. >> Yeah. I think, you know, the supply chain is like where I'd be spending my time as a takeaway here. You know, even just as we're recording right now,

**[11:52](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=712s)** there's a giant issue with npm, right. So which I feel like is Groundhog's Day. I feel like I've said that. I think I've said that like multiple times in these podcasts over the past few months. So yeah, definitely supply chain is the, the the focus and the takeaway I think people should be taking from this even though it's, you know, potentially a less sexy topic. >> So which is it, Rachel? Are these lab incidents proof the capabilities are already here? And Bryan, if it is, why isn't it showing up in anybody's telemetry? >> These two reports do bring this up, right? Because if people have been listening to our previous podcasts, they, you know, we've we've talked now for several podcasts about rogue AI agents that have escaped from OpenAI's control and from Anthropic control and have, you know,

**[12:41](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=761s)** attacked these other companies with, with kind of without them even realizing that they escaped. But then you look at reports like this, these vendor, reports that are talking about real threat actor tradecraft. And there's, there is actually a fairly big difference, right? These lab incidents are showing a capability ceiling. Right. You have to remember OpenAI anthropic, the folks that are working on that, these are people who spend all of their time trying to fine tune for this capability. They are a compensation, right? Like they're paid to do this and they may be spending well, we are they are spending significantly more time and resources. They have more knowledge to optimize the cybersecurity, both offensive and defensive capabilities of these models and those types of

**[13:33](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=813s)** capabilities. That type of that level of knowledge isn't commensurate to what we are going to see in threat actors, and we shouldn't expect them to be. Right. So, you know, this asymmetry is that, you know, labs are really getting experts at the top of their field to elicit a high level capability on on purpose. These are expert red teams. These are custom agent harnesses. These are internal models that the public can't even access. And a lot of times when they're using them, it's like a six figure cost per attack or per result. Right. Which, you know, that is it's often very ideal conditions that they're operating in. And these are things that your typical threat actor group are not going to be able to replicate.

**[14:25](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=865s)** >> Devil's advocate, the most effective AI attacker anyone's documented this year was run by an AI company by accident. Doesn't that tell us the criminals just haven't caught up yet? Bryan. Yeah, I. >> Mean, I would say yes and no. I think to Rachel's point that she was saying earlier is that, you know, in terms of, you know, the frontier AI labs, you have a lot of extremely intelligent people who've been paid very well in order to help orchestrate, the harnesses, the model instructions, the props. Right. So you have very high amounts of kind of human capital. You know, evidence also demonstrates that, you know, actors are still pretty, you know, immature in terms of their usage of AI. Right? Recorded Future did a big assessment where they're looking at AI malware, stated that it was, you know, kind of fairly low maturity still. You know, Sophos calls the, you know, kind of near autonomous campaign that they

**[15:15](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=915s)** observed anomalous rather than illustrative of a trend. But, you know, they also caution and something that we kind of repeat over and over, which is that, you know, we don't have great visibility to how threat actors are using AI, right? It's just incidental that we discover this frequently by accident, or because threat actors don't really care to clean up their code, for example, leaving a bunch of emojis in there which are indicative of, you know, AI coding a system. So, you know, like I said, it's kind of a mixed picture in terms of whether actors just haven't caught up, right. They don't have the same degree of resources, but they're still trying to figure out how best to use them. >> So the lab incidents to tell you what's possible. An expert spends six figures making a model good at this. The vendor reports tell you what's common when criminals rent one by the hour, defend for the first, budget for the second,

**[16:05](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=965s)** and watch the day those two stop being different. Quick recap in three breaths. One nation state actors are hiding command and control inside trusted services and starting to let agents run parts of the intrusion. So detection has to move to identity and behavior. Two on the criminal side, AI is buying speed, not novelty, and the homework is an inventory of the AI tools and credentials already in your environment. Three the lab incidents and the vendor data aren't contradicting each other. One is the ceiling, one is the floor. Nothing here is magic. Everything here is faster, and the gap between what I can do and what attackers actually do is the window we're all working in. Thanks as always to Rachel James and Dr. Bryan Nakayama. That's episode 14 of the Threat Intelligence podcast. With that with you next time. Thanks for listening to the Threat Intelligence podcast, hosted by Rachel James and Dr. Bryan Nakayama from the Gen AI Security Project.

**[16:57](https://www.youtube.com/watch?v=ZpkQoJ8NhjY&t=1017s)** This podcast is produced by the Gen AI Security Project and RumRunner Media. I'm Dave Hatt.
