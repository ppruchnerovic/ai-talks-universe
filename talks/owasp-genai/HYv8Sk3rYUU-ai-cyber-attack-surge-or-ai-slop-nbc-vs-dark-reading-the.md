---
id: HYv8Sk3rYUU
title: "AI Cyber Attack Surge or AI Slop? NBC vs Dark Reading + The Observability Problem | Ep 26"
slug: ai-cyber-attack-surge-or-ai-slop-nbc-vs-dark-reading-the
conference: owasp-genai
conference_name: "OWASP GenAI Security Project"
category: "Security conferences"
edition: "OWASP GenAI Security"
year: 2026
speakers: []
channel: "OWASP GenAI Security Project"
duration_min: 14
published_at: 2026-11-30T12:00:34Z
video_id: HYv8Sk3rYUU
url: https://www.youtube.com/watch?v=HYv8Sk3rYUU
youtube_url: https://www.youtube.com/watch?v=HYv8Sk3rYUU
tags: ["Threat Intelligence Podcast", "AI cyber attacks", "AI slop", "AI hacking", "cyber threat intelligence", "CTI", "Gen AI Security Project", "OWASP", "Threat Intelligence Initiative", "Rachel James", "Dr. Bryan Nakayama", "Bryan Nakayama", "NBC News", "Dark Reading", "Mandiant", "CrowdStrike", "Kroll", "Proofpoint", "Bitdefender", "incident response", "SOC", "security operations", "phishing", "spear phishing", "large language models", "AI harness", "observability", "business email compromise", "ransomware", "cybersecurity podcast"]
topics: ["Evals, observability & reliability", "Security, safety & red teaming"]
transcript: true
---

# AI Cyber Attack Surge or AI Slop? NBC vs Dark Reading + The Observability Problem | Ep 26

**Speaker not identified**

`OWASP GenAI Security Project` · `OWASP GenAI Security` · `2026` · `14 min`

`#Threat Intelligence Podcast` `#AI cyber attacks` `#AI slop` `#AI hacking` `#cyber threat intelligence` `#CTI` `#Gen AI Security Project` `#OWASP` `#Threat Intelligence Initiative` `#Rachel James` `#Dr. Bryan Nakayama` `#Bryan Nakayama` `#NBC News` `#Dark Reading` `#Mandiant` `#CrowdStrike` `#Kroll` `#Proofpoint` `#Bitdefender` `#incident response` `#SOC` `#security operations` `#phishing` `#spear phishing` `#large language models` `#AI harness` `#observability` `#business email compromise` `#ransomware` `#cybersecurity podcast`

[Watch the recording](https://www.youtube.com/watch?v=HYv8Sk3rYUU) · [Conference site](https://genai.owasp.org/)

## Description

Are AI-powered attacks overwhelming cybersecurity firms, or is AI just making attackers sloppier? Two headlines now say opposite things.

Rachel James and Dr. Bryan Nakayama, co-leads of the Gen AI Security Project's Threat Intelligence Initiative, weigh an NBC News report that Mandiant, CrowdStrike and Kroll are turning away clients as hackers use AI to automate attacks against a Dark Reading piece arguing that AI slop is dumbing down cyber attacks. They explain why every security vendor sees only its own slice of the attack chain, what a botched multilingual phishing campaign reveals, and why noisy, low-quality attacks are still an operational risk for SOC teams. Defenders get a way to read competing vendor claims with each source's built-in bias in mind.

CHAPTERS
0:00 Is AI driving the surge in cyberattacks, or just slop?
0:55 NBC News vs Dark Reading: two conflicting headlines
1:51 Observability: why no one can see what attackers do with AI
2:37 Why Rachel is skeptical of the AI-hacking headline
4:40 Proofpoint and Bitdefender see AI slop in attacks
6:08 Harnesses commoditize attacker expertise
7:15 Every vendor sees a different slice of the attack chain
8:42 When AI phishing goes wrong: mixed-up lures
9:42 Why every vendor's view is biased by what it sees
10:27 Why AI slop is still an operational risk for SOCs
12:07 Insurer data: big impact on BEC, little on ransomware
12:45 Wrap-up: conflicting, ever-changing sources

LINKS
NBC News - Cybersecurity firms, overwhelmed by AI attacks, are turning away new clients:

Dark Reading - AI Slop Isn't Just for Social Media; It's Ruining Cyberattacks, Too:

GenAI Security Inside Track podcast:

More Threat Intelligence episodes:

Produced by:
Gen AI Security Project - https://genai.owasp.org

with help from RumRunner Media - https://rumrunnermedia.com

All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work.

## Transcript

*2,146 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=0s)** This podcast is produced by the Gen AI Security Project, which also brings you the Gen AI Security Inside Track Podcast hosted by project co-founder Scott Clinton. Find it on all your favorite podcast platforms. >> All of those things are a risk, operational risk in and of themselves. >> And so I think, I think it's a thorny issue that we'll have to continue thinking through. >> Welcome to the Threat Intelligence Podcast. Episode 26. Is artificial intelligence driving a surge in cyberattacks or just producing slop? NBC News reports that Mandiant, CrowdStrike and Kroll are turning away clients while Dark Reading says serious threat actors are barely touching AI. Rachel James and Dr. Bryan Nakayama break down why each security firm sees only its own slice of the attack chain.

**[0:48](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=48s)** Defenders will learn why even sloppy, noisy attacks can pull your security team's attention away from the threats that succeed. Welcome back to the Threat Intelligence Podcast. Rachel, Bryan, we've made the big leagues. And by that I mean that on November 9th, mainstream media stalwart NBC News reported that AI, cyber cyber attacks are so common and increasing at such an alarming rate that three of the big players in the cybersecurity world have had to turn away potential clients. And what have you heard, and what is your take on this headline that, quote, executives in Mandiant, CrowdStrike and Kroll told NBC News that demand for emergency cybersecurity services is surging as hackers use AI to automate attacks. However, before either of you answer that, and I do want you to answer that, I'm going to throw in a report from DarkReading.com that appears to counter the NBC article with a headline that states,

**[1:37](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=97s)** AI slop isn't just for social media, it's ruining cyber attacks, too. Don't buy the hype. AI has been dumbing down cyber attacks, and serious threat actors are barely touching it. Bryan, any thoughts on these clearly conflicting perspectives? >> Yeah. You know, I think the the first instance, it's always, you know, hard to, you know, I think it just kind of goes to our general observation of observability. It's always hard to really know what threat actors are doing with AI. Right. And so one of the ways you can kind of assess it is on the effects, right? The effects on the industry in terms of the capability for kind of IR consultants to be able to take on cases. And then, you know, a lot of it's just kind of guessing. And so, yeah, you know, I think I think there's a real question. Last week we talked about ARTEX in which

**[2:25](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=145s)** we discussed the increasing scale and scope of attacks. You know, and I think there's a real question, is this the product of something like ARTEX? I don't know, but I don't know. I know Rachel, you have a lot of thoughts on this topic. >> Yeah. You know, and and I loved how you said our observation on observability. It's like that sentence in a nutshell is tell me, work in CTI without telling me you work in CTI right there. But that's the heart of it, right? Is is this NBC article the very sensational sort of headline that it's like the specifically coming to the conclusion that what's happening here with the increasing number of cyber attacks or the increasing demand on cybersecurity company services, is the root cause is AI hacking. And I just don't think anybody has that

**[3:18](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=198s)** observability to really come to the conclusion. So an enormous amount of skepticism about, the way that message was packaged, even though I do believe that there is absolutely an acceleration that we can see, in a lot of the metrics that we use around the momentum of threat activity in general that we can, you know, through timelines, really, with, with strong, confidence attribute to AI hacking. I just there's so many other factors that are at play here with, you know, significant delays that we have seen in organizations that are responsible for vulnerability disclosures and CVE assignments,

**[4:10](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=250s)** issues that we've seen in reporting over the years around cybersecurity, staffing, around technical debt. You know, a lot of things that are out there that really could be a rational, strong explanation for why we're seeing in this difference in activity that doesn't necessarily like 1 to 1 equal. This is happening because of just because of the AI hacking. And I do think it was interesting. I love that you brought up the AI slop article from a month prior, because I love when these when these things happen, right? Is like NBC or, you know, these other major, news organizations will pick out, pick up something, that at the same time, you know, the popular news organizations

**[5:06](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=306s)** for sort of us nerds or maybe saying the exact opposite. But I found that I found that one really interesting. I think, I think some of the observations from folks in their, where essentially the there was somebody from Proofpoint, and I think a couple of other cybersecurity, like somebody from Bitdefender, a couple of other cybersecurity experts that were saying we're seeing a lot of AI slop in attacks, and we're seeing a lot of sort of low level attackers using AI and a really bad way. And it's like really significantly noisier. And, and, and I actually found that was interesting that one of those comments did come from Proofpoint, because Proofpoint is primarily their line of business is phishing.

**[5:59](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=359s)** And that's sort of where we've traditionally seen large language models, be used the most by threat actors in their attacks. So, you know, I think it goes to a thread that we were talking about in the last podcast about the way really sophisticated threat actors are like that sophistication, and that knowledge is still needed to use these tools. And the way that's sort of being commoditized is through the development of these frameworks and these harnesses, which sort of are harnessing those individuals or those groups of threat actors expertise and the way they conduct operations, and then just using AI as an automation for them. Bryan, do you have a do you have a sense from sort of these, these two reports here about how this might be affecting,

**[6:52](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=412s)** like the type of threat actors that are using AI vis a vis the the actual success and sophistication of, of what we're seeing here, like our is maybe the, the cybersecurity firm seeing the, the most sophisticated ones in an incident response and sort of the firms that deal with a lot of like the alerting or just seeing all the noise that gets made. >> Just thinking about what I raised, observability earlier, is that different firms will have visibility into different types of attackers, different parts of the attack. Right. And so therefore, you know, from like Proofpoint, which focuses on email, right, which is going to have insane amounts of slop, is going to have a very different perspective into the AI use of attackers. Right? Perspective, both in the sense of the assessment of quality and quantity of, you know, attacks, but also into kind of sophistication.

**[7:45](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=465s)** They mainly see one part of the attack chain versus, you know, kind of let's say, you know, the big IR firms, consulting firms, which are, you know, have, let's say, a deeper look into the attack chains. And I think, more importantly, you know, sees attacks that succeed, right? And therefore are necessarily more sophisticated and are biased in their analysis towards that. Right. So, so I yeah, I do think you have a point there. >> Yeah. Yeah, I think that I think that's definitely it. I will definitely say that Dark Reading article. Hopefully we can link to it is worth reading just for there's a little bit of like people if you work with AI and you have have ever gotten frustrated by AI, there's like maybe a little like AI schadenfreude that you can get out of some of the stories that are in this article about the way threat actors,

**[8:37](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=517s)** sort of the way they, they articulate it, is embarrassed themselves. Right. So there was a case where they were using AI to, like target multiple regions. And so they were using like this automated spear phishing, large language model to generate, the phishing and the lures and apparently the lures mixed up like Ukrainian, South Korean and Japanese. And they the, the language generation was really terrible and they like oscillated between formal and informal and male and female, you know, contacts like the, the actual like content trying to, deliver the payload didn't like, match what the lure was. And it was just, like all sorts of sloppy and terrible,

**[9:30](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=570s)** which, you know, is really fun. It's really funny. Again, if you have ever been frustrated with trying to get AI to to do something that it just seems to want to mess up. But I do think this goes to the point of if you're in cybersecurity, if you're in cyber threat intelligence, and you really are trying to get the full picture of what the threat threat landscape really looks like and where you need to be best focusing your attention, I think it's really important to listen to the differing opinions that are along that spectrum of cyber security professionals, but realize that they are biased with their own specific observation. I think. I think these two articles are a classic example of that,

**[10:22](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=622s)** especially given the time frame and how close they came out to each other. I do also think that, one thing that I thought was not well highlighted in the Dark Reading article, as enjoyable as it really is to read, was that this type of AI slop and sort of being extra noisy without being very effective is actually its own kind of risk? Anybody who's worked in the SOC, which most of us have in cybersecurity, have done our time in a SOC at least once. You know, a year or two in our career, that sort of alert noise, that sort of, just, overwhelming your logs, your alerting systems, it makes it harder to tune your alerts to be higher fidelity.

**[11:16](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=676s)** You know, all of those things are are a risk, operational risk in and of themselves. So I think it is still useful. It's sort of funny as it is to read about how a lot of these attacks are extremely noisy and extremely unsophisticated. That's still something that we have to deal with. Is that the volume, the parallelism in these attacks is still creates risk because if something is really ineffective, but it's super noisy and it's happening in parallel with like a very advanced threat actor, it knows what he's doing with an AI harness. Is your is your staff looking at the wrong thing? Are they spending so much time? Are they spending the the right time where they should be investigating what's actually being successful? Any other sort of like takeaways you think we could give folks from,

**[12:05](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=725s)** from these articles? >> It's such a complex and evolving question, right. What is the actual impact that AI has had on the volume of cybersecurity attacks? You know, here's another data point. I remember, you know, I think probably like a month ago, we're talking about the insurers report, which saw, you know, a huge impact on things like business email compromise, but relatively little impact on higher impact. How many times did I say impact? And, you know, one sentence, relatively little effect on higher impact threat actor activity like ransomware operators. Right. And so I think I think it's a thorny issue that we'll have to continue thinking through. >> Cybersecurity in the AI age. The one thing that we have found through this podcast is it is conflicting and it is ever changing, and there's always different sources.

**[12:55](https://www.youtube.com/watch?v=HYv8Sk3rYUU&t=775s)** Thank you so much. That's a wrap on this episode. Thank you Bryan. Thank you Rachel for your valuable insight and we will chat with you next time. Thanks for listening to Episode 26 of the Threat Intelligence Podcast, hosted by Rachel James and Dr. Bryan Nakayama, co-leads of the Gen AI Security Project's Threat Intelligence Initiative. All opinions expressed by the hosts are theirs and theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work. And don't forget to check out the Gen AI Security Inside Track Podcast, hosted by project co-founder Scott Clinton on all your favorite podcast platforms. This series is produced by the Gen AI Security Project with help from RumRunner Media. I'm Dave Hatt.
