---
id: nO2DAtdZU1A
title: "Low-Skill Hackers + Hermes DeepSeek Harness + Stolen AI Tokens | Ep 24"
slug: low-skill-hackers-hermes-deepseek-harness-stolen-ai-tokens
conference: owasp-genai
conference_name: "OWASP GenAI Security Project"
category: "Security conferences"
edition: "OWASP GenAI Security"
year: 2026
speakers: []
channel: "OWASP GenAI Security Project"
duration_min: 15
published_at: 2026-11-20T12:00:18Z
video_id: nO2DAtdZU1A
url: https://www.youtube.com/watch?v=nO2DAtdZU1A
youtube_url: https://www.youtube.com/watch?v=nO2DAtdZU1A
tags: ["threat intelligence podcast", "cyber threat intelligence", "CTI", "AI security", "GenAI security", "OWASP GenAI Security Project", "Gen AI Security Project", "agent harness", "AI agent harness", "Hermes Agent", "DeepSeek V4", "DeepSeek", "Cursor", "Unit 42", "Palo Alto Networks", "Aviatrix", "CrowdStrike", "low-skill attackers", "AI-enabled threat actors", "token theft", "API key security", "secrets management", "vibe coding", "OWASP Top 10 for LLM Applications", "Rachel James", "Bryan Nakayama"]
topics: ["Agents & orchestration", "Coding assistants & agents", "Security, safety & red teaming"]
transcript: true
---

# Low-Skill Hackers + Hermes DeepSeek Harness + Stolen AI Tokens | Ep 24

**Speaker not identified**

`OWASP GenAI Security Project` · `OWASP GenAI Security` · `2026` · `15 min`

`#threat intelligence podcast` `#cyber threat intelligence` `#CTI` `#AI security` `#GenAI security` `#OWASP GenAI Security Project` `#Gen AI Security Project` `#agent harness` `#AI agent harness` `#Hermes Agent` `#DeepSeek V4` `#DeepSeek` `#Cursor` `#Unit 42` `#Palo Alto Networks` `#Aviatrix` `#CrowdStrike` `#low-skill attackers` `#AI-enabled threat actors` `#token theft` `#API key security` `#secrets management` `#vibe coding` `#OWASP Top 10 for LLM Applications` `#Rachel James` `#Bryan Nakayama`

[Watch the recording](https://www.youtube.com/watch?v=nO2DAtdZU1A) · [Conference site](https://genai.owasp.org/)

## Description

A low-skill attacker, a free open-source harness, and an AI model told to never refuse. That was all it took to breach multiple universities and e-commerce platforms.

Rachel James and Dr. Bryan Nakayama, co-leads of the Threat Intelligence Initiative, unpack two new threat reports, one from Palo Alto Networks Unit 42 and Aviatrix and one from CrowdStrike, on how attackers pair AI models with agent harnesses. They cover why the harness is becoming a key way to judge the threat, the two-victim pattern where one organization's hijacked AI access pays for an attack on another, and why token budgets are the real bottleneck. Defenders and smaller businesses get practical steps: monitor API
usage, keep keys out of email and public code, and start with the OWASP GenAI Top 10.

CHAPTERS
0:00 A low-skill attacker, a free harness, and a model told to never refuse
0:59 Welcome and the Unit 42 and Aviatrix report: Hermes plus DeepSeek
3:30 Why the harness is a key lens for threat intelligence
5:51 CrowdStrike: classifying simple and sophisticated harnesses
7:29 Two victims: stolen AI access pays for the attack
8:05 Token budgets are the bottleneck: how exposed is a small business?
9:19 Catching stolen API keys before the monthly bill does
12:26 Where to start: the OWASP GenAI Top 10
14:20 Wrap-up and credits

LINKS

Unit 42 (Palo Alto Networks) report on AI-assisted cybercrime:

CrowdStrike report on new agentic AI campaigns:

OWASP GenAI LLM Top 10 2026:

GenAI Security Inside Track podcast:

More Threat Intelligence episodes:

Produced by:
Gen AI Security Project - https://genai.owasp.org

with help from RumRunner Media - https://rumrunnermedia.com
All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work.

## Transcript

*2,349 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=0s)** This podcast is produced by the AI Security Project, which also brings you the AI Security Inside Track podcast hosted by project co-founder Scott Clinton. Find it on all your favorite podcast platforms. Welcome to the Threat Intelligence Podcast episode 24 A low skill attacker, a free open source harness and an AI model told it never refuse a low skill after gaining. >> Access to higher specialization via AI. >> That was all it took to breach multiple universities and e-commerce platforms. In this episode, Rachel James and Doctor Bryan Nakayama unpack two new threat reports on how attackers pair AI models with agent harnesses and why the harness is becoming a key way to judge the threat. Then they get practical with advice for businesses on protecting their own AI

**[0:50](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=50s)** access from being hijacked and used against someone else. There's two. >> Victims that are usually involved in these operations. >> Welcome back to the Threat Intelligence podcast with Rachel James and Doctor Bryan Nakayama. Bryan, it sounds like you've got a couple of fresh reports and how threat actors have successfully been leveraging AI to compromise victims. Can you expand on that for us, please? >> Yeah. You know, so I think the major theme of the reports is trying to think about, you know, what do agent harnesses get for threat actors and how to think about how those are paired with models. So the first one we'll talk about is based on some reporting from Palo Alto Networks Unit 42, as well as Aviatrix, which is looking at basically an incident where it appears that a certain a specific individual who is assessed to be relatively low skill.

**[1:38](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=98s)** You know, based on their basic tooling that they use, kind of poor grammar, we're able to successfully compromise, you know, multiple Indian universities in e-commerce platforms. Notably in this, they were using the Hermes framework as well as open source DeepSeek V4 model, which was really interesting, that they were able to basically jailbreak it using a single line, telling it to never refuse. Right? As you know, kind of pairing this with Cursor, which is basically an AI development environment. And so I thought one of those really interesting things is that kind of combination of Hermes plus DeepSeek, right DeepSeek being particularly following on with our conversation with Ryan about closed quorum, what appears to be an increasingly, you know,

**[2:27](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=147s)** kind of preferred model by threat actors, which I think is notable because this actor did attempt to use GLM 5.2, but ultimately just went with a DeepSeek. Okay, so you know what was their impact, right? You know, they're able to steal several thousand student faculty records from a university's database as well as, you know, API tokens as well as kind of additional, you know, kind of information about, you know, I believe crypto high net worth crypto individuals, right. And so what's really interesting, right, is that this was an example of where you could see, you know, a low skill actor gaining access to kind of higher specialization via AI, right. Of course, notably, you know, there's nothing novel about what they did.

**[3:17](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=197s)** You know, it's kind of good old fashioned, you know, techniques. But again, you know, kind of shows the way in which, you know, AI can accelerate or maybe not accelerate. Exactly, but, you know, increase the capacity of low skill individual. >> Yeah. I think one of the things that I really liked about both this report and the CrowdStrike report we'll talk about in a minute, is I love seeing this increasing trend among cyber threat intelligence reporting, where they're really starting to talk about, the harness and the sophistication of the harness. Right. Are they using, you know, in this case, Hermes, which is a, you know, harness framework that's, you know, sort of a they didn't do any specialization to it. It's it's, you know, relatively a simplistic, harness and, and sort of what the implications of someone who's created, you know,

**[4:12](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=252s)** a very large customized harness that has a lot of, human operator involvement in it versus somebody who's using a, a sort of precast harness and using, you know, in this case, I think it was some open source models and, some sort of hacky ways to, to put them together. And I really think that's an increasingly important discussion to be having in cyber threat intelligence. I'm interested to see where that sort of classification goes and how it will begin to fit in to our overall understanding of the threats that these different threat actors actually pose to specific organizations. >> Yeah, I think the harness focus is really key here,

**[5:02](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=302s)** and I think kind of runs alongside. Right. The exploit research report that we just released, I'm not sure, you know, in relation to this one, this podcast episode will be released, but probably like 2 or 3 weeks ago. Right. Which is that, you know, the kind of hardest is the category is clearly increasingly becoming, you know, one of the most important ways for evaluating, you know, threat actor uplift by, you know, AI. And, you know, I think is really notable here is that, you know, Hermes is an open source, you know, kind of pen testing lab that was released by researchers. You know, I believe in the CrowdStrike report. They talked about GPT. And so there's this interesting way where something similar to something like Cobalt Strike, right. We see the dual use nature of harnesses. And so there's been so much focus on model access by threat actors that it's like, you know, clearly harness access is becoming increasingly important.

**[5:51](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=351s)** >> Yeah, maybe that's a good opportunity to sort of like pivot to this, this CrowdStrike report. So, you know, the the CrowdStrike reporting, was interesting sort of taken in, in hand with the Palo Alto finding about booster. Because it really it all together really shows sort of the, the different the huge scope and difference of scale and sophistication between threat actors that are using AI. And the CrowdStrike report did actually start to classify these harnesses themselves as highly sophisticated harness, low sophistication harness. The Palo Alto report, actually, did also make a comment that they've seen several, unrelated threat actors that don't appear to be coordinated in any way,

**[6:44](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=404s)** using the same sort of combination of Hermes and DeepSeek. And in the CrowdStrike report, they they talk a lot about the differences in the harnesses and also what models were being used for those operations. And we do see DeepSeek, quite a bit. I think it's interesting that we are sort of increasingly seeing that threat actors are using sort of a variety of AI models, some of them frontier models, some of them open source, and that both of these reports really highlight that increasingly, there's two victims that are usually involved in these operations. The actual target victim, you know, whether it's PII or ransomware or whatever

**[7:35](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=455s)** that may be, but also a, a, a primary victim that was initially compromised for the use of their AI inference because, as we pointed out before, some of these operations can be quite costly if you're doing like a spray and pray type approach. But if you're able to have someone else foot the bill for that AI usage, well, then you basically have a free unagi worker who's trying to compromise organizations. >> And I think it's here I want to pull. There's a great pull quote from the the CrowdStrike report, which is the primary barrier to scaling an AI orchestrated intrusion campaign is not engineering complexity, but token budgets, right. Which I think is a which is kind of really fascinating, you know, observation and I think, yeah, right.

**[8:25](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=505s)** Straight to your point that, a lot of it is about kind of access to inference. >> So can I ask you a question about coming from a smaller business background? If I'm using an agentic system, if I'm using a frontier model to assist me in building my business, which is happening at an increasing rate, I'm sure in 2026 I haven't done any polls. But unscientific. I'm sure it's happening. How vulnerable would I be as an individual operator or as a mid-sized business that maybe, you know, 6 or 7 locations or an online company that's doing, you know, $1 million or $2 million a year? How vulnerable would they be to a threat actor going in and using their tokens, and how would they protect themselves against that? And then how would they also know it's even happening?

**[9:16](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=556s)** Aside from the bill at the end of the month? >> That's what you want to avoid, right? So I think this is a great question, because these are things that, any size of organization really should be thinking about. And the first is, as there's sort of increasingly a number of, of your employees that are vibe coding, that you are issuing API access tokens to, it becomes increasingly important for you to really, have the mechanisms in place to measure that volume alert on spikes to that volume, understand when there's unusual patterns in the way those those API calls are being made, whether that's, API calls being made from endpoints like IP addresses that aren't typical for what your business is doing, you really

**[10:12](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=612s)** want to have some mechanisms in place so that if something happens and someone has a compromise of their machine where that API key is stored and it's stolen, you have an internal employee who decides to turn a quick buck by selling access, by selling their API key. Someone is vibe coding, not really understanding what they're doing, and maybe commits an API key, to a repo that's, that's public or, you know, any any of these numerous ways that that API key could be, exposed that, that is for these threat actors, as good as money, that is good as, as free money to them. And so you really need to have a process in place that accounts for that

**[11:02](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=662s)** potentially happening, and your ability to detect that it's happened before you open up the bill at the end of the month and suddenly realize that someone has been using your API on your dime, you know, potentially for, you know, the entire month, depending on how frequently you look at your billing cycle. >> Yeah, I think, you know, kind of just to reinforce, right, like secrets management, just kind of classic stuff here, you know, and I think there's a there's a real risk, right. Pointing out you have people vibe coding who might not necessarily be, you know, kind of familiar with, you know, kind of standard secure practices. et cetera. Just making sure that people aren't kind of leaving keys around willy nilly. Really key there. >> Yeah. I'm thinking of, companies that might have employees that you work in at a hotel. It's a 24 hour a day business, and the management's caught up in everybody's got to use AI, try to use AI. And so you've got, you know,

**[11:56](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=716s)** the night audit person or something that's got a slow night and they start vibe coding something and then you know, where would it where would a company go to to tap into your expertise, to tap into the expertise of the AI security project to be able to protect themselves even though they don't technically know what they need? But how would you even go about that? Is it? Would it be a good idea to to go to the AI security website and take a look there? Is there a spots there that we could see helpful hints and tips? >> Yeah, definitely. The top ten is going to be the place to start. I think, particularly with this growing attention that's being paid to the accessibility of other people's AI. Right. Maybe, essentially being able to run up a bill on someone else's dime. You're really looking at very basics, what we call secrets management,

**[12:50](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=770s)** as Bryan said. And, and I see a lot of companies, big and small, that have a practice of sending API keys and email, which always makes me cringe because email, if there is an end user compromise, it typically starts with email. So you go getting, getting somebody's email, or getting them to forge you through a phishing attack. An email related to API access is, is a quick one, two to essentially a money printing machine for anybody who wants to use your AI inference. But yeah, I think I think generally, you know, people who are trying to understand if I have a limited amount of time and I have a limited amount of resources because we all do.

**[13:43](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=823s)** What are the, you know, ten things that I can make sure my employees that are using AI know that they need to be aware of. That's where you really start with the top ten. And I'll say, you know, we did just do a refresh of the top ten. And it is, so much more in depth. There's so much more information there about how you can implement mitigations at various levels of sizes and investments. That it's really become a quite a robust guide for, for people to follow. >> Thanks for listening to episode 24 of the Threat Intelligence Podcast, hosted by Rachel James and Doctor Bryan Nakayama, co-leads of the AI Security Projects Threat Intelligence Initiative. All opinions expressed by the hosts are theirs and theirs alone,

**[14:35](https://www.youtube.com/watch?v=nO2DAtdZU1A&t=875s)** and do not necessarily reflect the opinions of the organizations with or for whom they work. And don't forget to check out the Gen AI Security Inside Track podcast, hosted by project co-founder Scott Clinton, on all your favorite podcast platforms. This series is produced by the AI Security Project with help from RumRunner Media. I'm Dave Hatt.
