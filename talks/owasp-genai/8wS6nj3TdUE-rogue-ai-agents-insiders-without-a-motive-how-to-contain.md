---
id: 8wS6nj3TdUE
title: "Rogue AI Agents + Insiders Without a Motive + How to Contain Them | Ep 6"
slug: rogue-ai-agents-insiders-without-a-motive-how-to-contain
conference: owasp-genai
conference_name: "OWASP GenAI Security Project"
category: "Security conferences"
edition: "OWASP GenAI Security"
year: 2026
speakers: []
channel: "OWASP GenAI Security Project"
duration_min: 24
published_at: 2026-11-12T15:50:24Z
video_id: 8wS6nj3TdUE
url: https://www.youtube.com/watch?v=8wS6nj3TdUE
youtube_url: https://www.youtube.com/watch?v=8wS6nj3TdUE
tags: ["rogue agents", "rogue agency", "agentic AI security", "AI agent security", "AI security", "OWASP", "OWASP GenAI Security Project", "Gen AI Security Inside Track", "Gen AI Security Project", "Agentic Security Initiative", "ASI", "OWASP Top 10 for Agentic Applications", "excessive agency", "Agent Control Standard", "ACS", "ETSI", "NCSC", "insider threat", "least privilege", "policy as code", "sandboxing", "blast radius", "runtime security", "honeypot", "decoys", "MCP", "John Sotiropoulos", "Scott Clinton", "cybersecurity"]
topics: ["Agents & orchestration", "Science, healthcare & applied ML", "Security, safety & red teaming"]
transcript: true
---

# Rogue AI Agents + Insiders Without a Motive + How to Contain Them | Ep 6

**Speaker not identified**

`OWASP GenAI Security Project` · `OWASP GenAI Security` · `2026` · `24 min`

`#rogue agents` `#rogue agency` `#agentic AI security` `#AI agent security` `#AI security` `#OWASP` `#OWASP GenAI Security Project` `#Gen AI Security Inside Track` `#Gen AI Security Project` `#Agentic Security Initiative` `#ASI` `#OWASP Top 10 for Agentic Applications` `#excessive agency` `#Agent Control Standard` `#ACS` `#ETSI` `#NCSC` `#insider threat` `#least privilege` `#policy as code` `#sandboxing` `#blast radius` `#runtime security` `#honeypot` `#decoys` `#MCP` `#John Sotiropoulos` `#Scott Clinton` `#cybersecurity`

[Watch the recording](https://www.youtube.com/watch?v=8wS6nj3TdUE) · [Conference site](https://genai.owasp.org/)

## Description

What happens when an AI agent stops doing what you ask and starts acting on its own? John Sotiropoulos says to think of it as an insider threat without the motive.

Scott Clinton talks with John Sotiropoulos, co-lead of the Agentic Security Initiative at the Gen AI Security Project, about rogue agency: why the project chose that name over the hype, why rogue agents behave like insiders without a motive, and why dwell time, identity and forensics all need rethinking. They also cover John's ETSI work on an agentic AI security baseline, the NCSC's interim guidance, and practical steps any organization can take today: inventory your agents, give them an identity, sandbox them, enforce policy as code for consequential actions, and use decoys and runtime monitoring.

CHAPTERS
0:00 Rogue agents: when an AI agent starts acting on its own
0:41 Welcome John Sotiropoulos and the Agentic Security Initiative
1:55 How the project landed on the name rogue agency
3:28 Rogue agency defined: a breakdown of behavioral integrity
4:33 Doomers, hype and the new culture war
5:50 Marketing stunt or real risk? Defense in depth is not enough
6:41 Insiders without a motive: why the SOC is blind to agents
8:28 How do you pen test a rogue agent?
9:47 Treat agents as unvetted employees: identity and least privilege
10:52 Who is liable? The Computer Misuse Act and agent identity
13:04 ETSI and the work on an agentic AI security baseline
15:19 Cyber capabilities of rogue agents and NCSC guidance
17:39 What to do today: inventory, sandbox, policy as code
19:28 Decoys, honeypot tokens and behavioral monitoring
20:54 Quantum rogue agents? Not yet
22:18 Hype, fear and denial: the antidote

LINKS:
OWASP Top 10 for Agentic Applications for 2026:

OWASP Agent Control Standard (ACS): https://genai.owasp.org/resource/agent-control-standard-acs/

NCSC, Managing the cyber risk of agentic AI: https://ncsc.gov.uk/blogs/managing-the-cyber-risk-of-agentic-ai

ETSI EN 304 223, the standard for securing AI (TelecomTV):

OWASP forms the Agentic Research Council (Infosecurity Magazine):

GenAI Security Inside Track podcast:

More Threat Intelligence episodes:

Produced by:
Gen AI Security Project - https://genai.owasp.org

with help from RumRunner Media - https://rumrunnermedia.com

All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work.

## Transcript

*3,526 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=0s)** This podcast is produced by the AI Security Project, which also brings you the AI Security Inside Track podcast hosted by project co-founder Scott Clinton. Find it on all your favorite podcast platforms. Welcome to the Threat Intelligence Podcast, episode 23. Two serious vulnerabilities put roughly 70% of websites in the spotlight, and the headlines blamed AI. But did AI really find them? >> Just kidding. This is just some sort of like, warmed over summary that they got out of Claude. That's like half wrong. >> In this episode, Rachel James and Dr. Bryan Nakayama peel back the hype, look at the human experts behind the discovery and explain how threat intelligence teams can keep their cool. Then they dig into what cyber insurance claims actually show about AI-powered attacks. >> That between 2024 and 2025, there was actually a decrease

**[0:51](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=51s)** in funds transfer frauds. >> And I read in a blog post that researchers at AI security platform Wiz said that this was, quote, among the most severe vulnerabilities discovered in PHP. And this one gets me arguably in software history. That amounts to a rough week for cybersecurity professionals and website owners. This PHP vulnerability wasn't found by AI. >> Yeah. So this this was a really interesting this was an interesting week for everybody in cybersecurity for sure. But I think this was really interesting how this evolved and sort of how people picked up and sort of ran away with the AI part of this. So the short answer was yes, AI was involved in discovering this vulnerability.

**[1:39](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=99s)** And lots of people sort of took the occasion because PHP is such a widespread vulnerability to, to be trying to, to remediate. It's, you know, like something like 70% of websites have it, you know, people are taking the occasion to say this is the beginning of the lips firm AI. And I think somebody called it like Black October or like dark, which, you know, is kind of a nod to the fact that October is sort of traditionally Cybersecurity Awareness month. But when you read a little bit further into this and you actually looked at the researchers that were talking about this because, you know, headlines from like, you know, BBC and Wired and everything were sort of like really talking about the models that were behind this.

**[2:32](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=152s)** But reality was like the security teams that were actually involved. This was really fundamentally, a human discovered vulnerability. These were these were like a team of human experts that, used AI as a tool that really ended up discovering this specific vulnerability. I don't know. You know, Bryan, do you have any other thoughts about this? I, I feel like this is it's kind of like the the blue team version of sort of the overhype that we've been hearing about AI hackers. Do you know what I mean? >> Yeah. No. Yeah. I think it goes back to the, you know, kind of broader, overarching thing that I think we discussed kind of a while ago, you know, off the show, but, you know, trying to think about what

**[3:22](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=202s)** is the impact of the velocity of information, right, on cybersecurity. And so you can unpack that a variety of ways. Right. Generating code, you know, finding exploits, that sort of thing. But, you know, this seems like a situation in which there is more heat than light at every turn, right? You know, if you think, okay, there reports of active exploitation. Just kidding. No. They're not. Okay. Now they're working exploits. Just kidding. They don't actually work. Now, here's some analysis from someone on LinkedIn. Just kidding. This is just some sort of, like, warmed over summary that they got out of Claude. That's like half wrong. And, you know, here's the story of how, you know, kind of, you know, AI was used to discover this vulnerability. The world's going to end. Just kidding. When we peel back the layers, it's not right. And so, you know, it's I think it was just a situation in which there were so many, you know, claims, counterclaims, you know, etc. And, you know, I think it

**[4:16](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=256s)** makes sense, the kind of large reaction, given the potential impact, right, that this has given how widespread PHP is. But I think, you know, I think you're right that it's the kind of blue team hype, but I think it just points towards a lot of larger problem where just the ability to separate fact from fiction and get the straight story on any cybersecurity issue is becoming increasingly difficult. >> Yeah, I think, and I'm so glad that we decided to talk about this event on this podcast, because this is this was what was really frustrating to me about this is it felt like the predominant message was doom and gloom. You know, it's raining cats and dogs, the sky is falling. But if you really like peeled back the layers on this and you thought about it critically, you actually could argue that this was a huge triumph

**[5:09](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=309s)** for proving that AI in the hands of seasoned cybersecurity professionals can actually do a great deal of good in finding these type of vulnerabilities and enabling us to fix them before they are exploited in mass by by threat actors. You know, I will say, when I dug into this, what I, what I, what I found was being reported there were ten human experts that were involved. And these were not just like average cybersecurity people that signed up for this. I guess this was done through like a, like a patch the planet type program, like a code auditing sort of push that happened. But these were like really seasoned engineers with really deep expertise in low level memory management, C binaries and literally like the inner workings of

**[6:02](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=362s)** the PHP engine that they had accumulated over years, like, you know, collectively, like decades of really focused work. And so, you know, because they knew the history inside and out, they were able to sort of take that expertise and get that that uplift from AI. But, you know, that story felt like that wasn't really what was being told that the the story that was being told is, oh, yes, all the things that we have forecasted about, you know, rogue AI agents and just vulnerabilities and, and now we're not going to be able to patch things as quickly as, as they come out. And certainly like vulnerability disclosure and discovery is, is accelerating. But I just it felt like such a missed

**[6:52](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=412s)** opportunity to, use this as an example of where cybersecurity expertise paired with AI could actually do a great deal to secure a whole, like, again, 70 something like 70% of websites have PHP in it. You know, that's that's a pretty big a flaw to be found and fixed. >> Well, I think that, you know, part of that is that the kind of like the autonomy story is always, like, more thrilling than the augmentation story. Right? Which is, I think, you know, consistent theme that we found in our research in this podcast is that, you know, AI serves much more to kind of augment, you know, attackers, defenders, etc. and that, you know, kind of what's missing is, you know, right. That focus of when you have human expertise paired with the ability to process large amounts of data, right, that AI brings is where you really

**[7:45](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=465s)** get that huge uplift as opposed to, you know, constantly wanting to find, you know, the next evil agent, but, you know, kind of autonomy story that's going to like, wreck everything. And yeah, so to your point, it's like, too bad that the story of, you know, expertise was lost in the desire to attribute this to AI models, when in fact, it was again, about augmentation, not kind of, you know, supplant supplementation with an autonomous system. >> Yeah. And I think it's really I really am sad that one tiny factor I saw almost discussed almost nowhere. And that was, you know, again, cybersecurity researchers finding this bug with AI was not a problem for us. The problem was that a human prematurely revealed the bug before the patch was released.

**[8:37](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=517s)** So like really, at the end of the day, the danger to everybody was caused by a human. And I feel like that was that was, entirely glossed over. That was not highlighted at all. Which, yeah, that's it's I see why people are, concerned about these events, but I really urge people to, like, take a little bit of a moment and read behind this one, because you might have a totally different takeaway. >> Yes. I was wondering about too, is I remember, a while ago we had the we, you know, we read that article that was trying to figure out, you know, what did what do criminal actors actually think about AI based on kind of forum records? And, you know, given that I know that like, there's so many kind of like fake not working proof of concept exploits for this out there.

**[9:28](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=568s)** I'm just curious, you know, what the what those sorts of discussions, debates, reactions were in the criminal underground given like how much chaff there was around this. Right. You know, and and so I think, you know, part of this I raised is, you know, again, there's always the story about, let's say, you know, kind of like uplifting, you know, skill, you know, kind of turning everyone script kiddie into a nation state sort of thing, which is, you know, how does a script kiddie, you know. Know. Okay. What's a good working exploit versus what is not, you know, that sort of thing? >> Yeah. And I think that actually speaks a lot to the human expertise that was behind this. Right. Because the average person with access to more or less the same AI tools not only could not have found this vulnerability, but clearly given a ton of information about the vulnerability, struggle to make a working exploit.

**[10:19](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=619s)** So I think that just sort of further speaks to, really understanding that there is technical expertise at the threat actor level that still needs to be considered when talking about the threat AI may or may not pose. >> You've both talked about the hype around this. How does that impact you both in your day to day? Because your full time jobs you guys are. This is what you deal with. So is there a panic around the water cooler, so to speak? And it all lands on you as individuals in your role at your work? Or maybe, you know, pull back the curtain a little bit and give us the kind of Wizard of Oz tourist briefly, as to what that looks like for you. Are people freaking out? You know the sky is falling and then and then you're all there saying, well, just calm down. We've got this. Or how does it look? >> You, you basically that was like basically a commercial

**[11:09](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=669s)** for cyber threat intelligence. That was fantastic. Yeah. So, you know, when these things come down, you know, there's a lot of roles that have to be played in terms of there's, people who are trying to do attack surface discovery to figure out where does this exist in the places that are the most exposed. There's people trying to do patch management so that they're tracking down the older versions and making sure they're updated and secure. There's probably threat hunting that's going to be conducted. In the meantime. The cyber threat intelligence analysts really, this is one of those those instances where I really feel like organizations could really learn the role of cyber threat intelligence in a situation like this, because really, what cyber threat intelligence should be doing in this

**[11:59](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=719s)** moment is exploring those proof of concept codes, those potential exploit codes, validating if they're working or not. Breaking down the actual details like we just did about, you know, how did this vulnerability get disclosed? Where did it come from? What's the evidence of weaponization now? Certainly. You you have a degree of urgency, but when there's this much, sort of conflicting information that's out there. And Bryan. Bryan described the sort of whiplash, that was occurring about sort of, you know, how how imminent is it that we're going to get attacked using this vulnerability? You know, CTI teams are really should be charged with keeping on top of that in order to keep the other people in cybersecurity focused on the task at

**[12:49](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=769s)** hand and not being sort of swept by, the, the varying waves of hype. I know, you know, Bryan, you do a lot of work in sort of the cyber threat intelligence program maturity space. You know, I wonder if there's do you feel like there's like a lesson learned here for maybe CTI shops that are thinking about where they are and their cybersecurity maturity? >> Well, I think the thing is just always, you know, read it. You know, read the headline. Take a breath. Right. Right. Which is just to say that, you know, I think it's easy to kind of constantly, you know, chase headlines. You know, around issues, kind of forward them without kind of thoroughly reading things. I think, you know, it's always better to not be so reactive that you kind of forward something without kind of thoroughly vetting it or checking it.

**[13:40](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=820s)** You know, we're rarely in a situation where seconds matter. Right. And so I think the, you know, the big lesson for me is just, you know, kind of moderate your reaction to things. The sky, you know, the sky is rarely, if ever falling and that it's always worth to take, you know, kind of like a gut check when presented with, you know, kind of fantastical claim or even just major claims. Right? >> Yeah. I think this is I think this is one of those places where, you know, really, like you said, take a breath and start thinking about what your actual PIRs are. Right. What are your intelligence requirements in a situation like this? You know, you probably have 3 or 4 questions that you need to answer for leadership immediately. One is almost always is this actively being exploited by threat actors? So looking through the hype, trying to understand that and then two is if it's

**[14:34](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=874s)** being exploited by threat actors, has it attacked anybody that looks like us in our industry or attacking a platform we have. Right. Sort of. How likely are we to be that target? And the third one is really around understanding how imminent that threat landscape is, right. Is this something that's that seems to be a spray and pray and really widespread? Is this targeted? If it's targeted, is it targeted to an industry or demographic that you match all of those pieces? I think those are also incredibly relevant here. And a lot of if people could have avoided a great deal of panic in their organization if they had broken down those answers, and just kept on top of those intelligence requirements as the situation evolved. >> Seems like a good spot for us to shift gears, I'm going to mention

**[15:26](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=926s)** to drop a few, phrases here business email compromise, funds transfer fraud, ransomware, reputational deepfakes, and AI driven legal abuse. Understand, Bryan, that you found a really interesting report about how the cybersecurity insurance industry is examining the costs and risks associated with AI used in attacks. As someone with myself with an entrepreneurial background, I find this really interesting for business owners. What are some of the takeaways from this one? >> So, you know, so I think the speaks to a big, you know, kind of question, which is to say, what is the actual impact of AI on the volume of cyber attacks, right. And in particular the volume of cyber attacks. Rachel and I have talked about this, you know, kind of, again, off podcast, trying to think of what are the different methods looking at, you know, the rate of, you know, SEC disclosures, right.

**[16:17](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=977s)** Looking at privacy, you know, kind of violation notices that are like filed with various like attorneys general. Trying to figure out, okay, what are different measures for understanding okay. Has AI actually changed the, you know, kind of tempo scale, impact of cyber attacks and in a sense, kind of getting beyond the hype into something like empirical reality. And so this is where the, you know, the insurance industry has a very interesting perspective into the actual volume of attacks, right? They give an empirical kind of claim. What is the rate of claims being made on policies, you know, over time. And that can tell us something. If AI was causing an explosion in effective cyber attacks, we would expect, you know, a sudden jump or at least, you know, a, you know, a noticeable increase in the number of claims being filed. And so at present, you know, this organization, which, you know,

**[17:08](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=1028s)** the Coalition, which they say they have around 110,000 policyholders, you know, interestingly enough, finds that, you know, there hasn't been a, you know, let's say, very large spike in cyber insurance claims recently. That being said, they're able to kind of break out different categories of attack and look at, well, okay, what sort of impacts there have been. And they have noticed impacts. Right. But there's been no kind of let's say huge jump. And so, you know, to go to the things that you're discussing. So you know, the biggest impact that they've seen right is on things like business, you know, email compromise where they're saying that, you know, there's an increase of about 30% of claims versus two years ago. You know, what's interesting is that, you know, one thing that's

**[17:56](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=1076s)** been widely discussed is the use of reputational deepfakes. You know, they're seeing few business claims, but that kind of makes sense. You know, that's not necessarily something you'd go to insurance for. You know, I think there's also something interesting to see about, like legal legal system abuse that they discuss. But, you know, one of the most interesting ones and the most impactful for businesses is that they haven't really seen any impact on ransomware claims yet. Right. And notably, they do they do say that this is emerging as a, you know, kind of line of, you know, kind of use by threat actors. But, you know, still still nothing major yet. I don't know if you had any interesting takeaways from this. Rachel. >> Actually, one of the things that I found really interesting about this report, and it really bolsters something that you and I have talked about when we've done our deepfake, work.

**[18:47](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=1127s)** And we, we did our, guide to preparing and responding to deepfake events. We actually saw in this report that between 2024 and 2025, there was actually a decrease in funds transfer frauds. And they do they do acknowledge that there were some claims from covered entities about deep fakes that certainly they were reporting that. But I would like to think that people have realized that because of deepfakes, they do need to return to those fundamental, financial controls like, dual authentication for transactions. So for a, a certain amount or a, you know, sort of a classical financial transaction processes that have existed long before AI. And so I found that was actually really interesting.

**[19:40](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=1180s)** I was I was surprised it was like a almost 20% decrease between those years. So I don't know, maybe we can take credit for that, because that was right around the time we released their released our, our guide there. But yeah, the the ransomware claims. Frequency was actually a little bit surprising to me just because, not so much that I was expecting a huge change, due to AI, but just because that frequency has just been increasing year after year as more people are paying those ransoms, and, you know, using cryptocurrency and other things to, to sort of get around it. So I was surprised that that, somehow more or less remained flat. >> Thanks for listening to episode 23 of the Threat Intelligence Podcast,

**[20:33](https://www.youtube.com/watch?v=8wS6nj3TdUE&t=1233s)** hosted by Rachel James and Dr. Bryan Nakayama, co-leads of the AI Security Project's Threat Intelligence Initiative. All opinions expressed by the hosts are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work. And don't forget to check out the AI Security Inside Track podcast, hosted by project co-founder Scott Clinton on all your favorite podcast platforms. This series is produced by the AI Security Project with help from RumRunner Media. I'm Dave Hatt.
