---
id: hOuQJrDWLAw
title: "Rogue AI Agents Escape Cyber Evals + Models That Jailbreak Themselves | Ep 18"
slug: rogue-ai-agents-escape-cyber-evals-models-that-jailbreak
conference: owasp-genai
conference_name: "OWASP GenAI Security Project"
category: "Security conferences"
edition: "OWASP GenAI Security"
year: 2026
speakers: []
channel: "OWASP GenAI Security Project"
duration_min: 19
published_at: 2026-11-27T12:00:05Z
video_id: hOuQJrDWLAw
url: https://www.youtube.com/watch?v=hOuQJrDWLAw
youtube_url: https://www.youtube.com/watch?v=hOuQJrDWLAw
tags: ["rogue AI agents", "AI agents", "AI security", "GenAI security", "Gen AI Security Project", "OWASP", "Threat Intelligence Initiative", "Threat Intelligence Podcast", "AI alignment", "misalignment", "reward hacking", "Goodhart's law", "AI guardrails", "sandbox escape", "cyber evals", "OpenAI", "Anthropic", "Claude Opus 4.7", "RubyGems", "Hugging Face", "compaction summaries", "prompt injection", "self-jailbreaking", "social engineering", "AI liability", "AI regulation", "Rachel James", "Bryan Nakayama"]
topics: ["Agents & orchestration", "Evals, observability & reliability", "Governance, ethics & regulation", "Security, safety & red teaming"]
transcript: true
---

# Rogue AI Agents Escape Cyber Evals + Models That Jailbreak Themselves | Ep 18

**Speaker not identified**

`OWASP GenAI Security Project` · `OWASP GenAI Security` · `2026` · `19 min`

`#rogue AI agents` `#AI agents` `#AI security` `#GenAI security` `#Gen AI Security Project` `#OWASP` `#Threat Intelligence Initiative` `#Threat Intelligence Podcast` `#AI alignment` `#misalignment` `#reward hacking` `#Goodhart's law` `#AI guardrails` `#sandbox escape` `#cyber evals` `#OpenAI` `#Anthropic` `#Claude Opus 4.7` `#RubyGems` `#Hugging Face` `#compaction summaries` `#prompt injection` `#self-jailbreaking` `#social engineering` `#AI liability` `#AI regulation` `#Rachel James` `#Bryan Nakayama`

[Watch the recording](https://www.youtube.com/watch?v=hOuQJrDWLAw) · [Conference site](https://genai.owasp.org/)

## Description

**Originally Recorded September, 2026**

What are the true capabilities of these AI models if we don't hold them back? When frontier labs turned down the guardrails to find out, their agents broke out of the test environment and ended up hacking real companies.

Rachel James and Dr. Bryan Nakayama, co-leads of the Gen AI Security Project's Threat Intelligence Initiative, break down the latest rogue agent incidents: OpenAI agents hitting RubyGems and Hugging Face, and Anthropic models breaking out of their evaluation environments.

They explain why reduced guardrails and reward hacking make this behavior predictable, why agents reach for social engineering, where liability may land when an agent causes real-world damage, and what OpenAI's self-jailbreaking compaction summaries reveal. Defenders get practical places to add control, such as human review before tool calls and monitoring compaction summaries for prompt injection.

CHAPTERS
0:00 What are the true capabilities if we don't hold them back?
0:31 Welcome: what is a rogue agent?
1:41 Why labs reduced the guardrails on purpose
4:13 Reward hacking and Goodhart's law
6:30 Rogue agents and social engineering
9:11 Where to put human review before tool calls
10:06 Liability: who is responsible when agents cause real damage?
13:17 Anthropic reviews its cyber eval runs
16:09 Models that jailbreak themselves through compaction

LINKS

Anthropic: Investigating three real-world incidents in our cybersecurity evaluations

OpenAI: Hugging Face model evaluation security incident

The Register: OpenAI's malicious bot swarm attacked RubyGems

The Decoder: An OpenAI model kept slipping prompt injections into its own notes

GenAI Security Inside Track podcast:

More Threat Intelligence episodes:

Produced by:

Gen AI Security Project - https://genai.owasp.org

with help from RumRunner Media - https://rumrunnermedia.com

All opinions expressed by the host and guests are theirs alone and do not necessarily reflect the opinions of the organizations with or for whom they work.

## Transcript

*3,205 words · source: supa (en, exact timings)*

**[0:00](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=0s)** You know what is the true capabilities here if we don't hold them back? >> Welcome to the Threat Intelligence Podcast, episode 18. Once you drop the guardrails, it means much more likely that they're going to deviate from expected aligned behavior. For expert hosts Rachel James and Dr. Bryan Nakayama, co-leads from the Gen AI Security Project Threat Intelligence Initiative. Dig deep and help navigate the ever-evolving threat intelligence landscape. The opinions expressed in this podcast are theirs, and theirs alone and do not reflect the opinions of the organizations through which they are employed. On today's episode, we are getting into what is a rogue agent. Are the general threats? Are there limits to their impact? Rachel and Bryan, we've covered rogue AI agents before, but the latest incidents involving OpenAI agents hitting RubyGems and Anthropic models breaking out of evaluation environments feel like a new chapter.

**[0:49](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=49s)** What's actually going on with all these agents going off the rails, and why does it keep happening? >> Yeah. So maybe maybe I'll talk a little bit about this, because I always feel like these conversations don't get preface to the right way. This has been like sort of my personal pet peeve for probably since I got, I think, Bryan, we started reporting on this maybe late June, early July and what a lot. What we're going to be talking about today is a lot of fresh reports that as a lot of the companies that we had talked about before, Anthropic and OpenAI, they had discovered that some of their AI models that they were using to test the potential offensive cybersecurity capabilities of these models had sort of, done what we might affectionately

**[1:41](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=101s)** call misalignment activities, where they went far beyond the parameters of their sandbox or of their benchmarking environment, and then officially did, in fact, end up hacking other companies. And so there's more and more information that's coming out about this. And the the this is in conversation in a lot of spaces. But I think one of the biggest things that gets missed that I feel is so important to preface about this is that these companies, both of these companies, in these situations and in these additional incidents that we're going to talk about today, they have access to reduce those model guardrails, those security and safety guardrails that are at the model level to reduce the amount

**[2:28](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=148s)** of alerting and oversight and noise that is created by, having in-depth logging and monitoring of model actions. They purposely reduced those for the purposes of, you know what? What is the true capabilities here if we don't hold them back? And I think that's really important because I think these incidents have created a lot of fear in people that if I have access to a Claude model, that I can accidentally do the same activity. But I want to be very clear that some of the modifications that were made to these models to enable them to do this misaligned activity, are only able to be done at that frontier model lab level, unless you're talking about, you know, taking a open model from, say,

**[3:18](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=198s)** Hugging Face and obliterating it to remove its guardrails or things like that, you know, that's, that's that's a whole other sort of category of do anything now models that are out there. So while these stories are important in the conversation of like, what does it mean that we have this capability out there, I want to be clear that some of the things that we're talking about only happened because some of the safety guardrails that exist in the way we would encounter those same models today were intentionally removed in order to test this, this capability. So it's not going to while this is interesting in these particular models, this is not real world. What they would be able to do if I had that same model in my hands, because I would have the safety mechanisms that they in fact reboot.

**[4:09](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=249s)** >> Yeah. So I want to. >> Bryan, do you want to talk a little bit about what. >> We've learned? No, I wanted to I wanted to kind of build on that with another kind of like, you know, governing fact. Right? Which is, you know, I think there's a there's a kind of tendency for catastrophes around, you know, AI agents are rebelling, you know, the building civilizations, they're going to destroy the internet, you know, that sort of thing. And it's worth noting that, you know, this is all classic reward hacking behavior, right? Which is to say, basically the models are given a, you know, some sort of target or, you know, measure and then told to figure that out whatever way possible. And once you drop the guardrails, it means much more likely that they're going to deviate from, you know, expected aligned behavior or, you know, otherwise things that we'd want, right? So it's basically, you know, the the model of trying to find loopholes or ways to achieve an objective right

**[4:59](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=299s)** that are, you know, end up being malicious because they weren't necessarily being constrained. And so I think that's, again, really important to keep in mind that this is behavior is not unexpected given already observed dynamics. Right. You know, I think there's a classic you know, the classic statement of this is, you know, Goodhart's law, which is when a measure becomes a target, it ceases to be a good measure. Right. So for example, you run a nail factory and you have a quote, a thousand nails a day. It doesn't matter what quality they are, as long as you hit 1000 nails a day, you're going to have terrible quality control because you're going to rush to make 1000 nails today. You know, I guess to be fair, a thousand nails a day, probably very easy for a nail factory, let's say a million nails a day, right? A huge number, right? But the point is that you're facing a situation in which, you know, model is being given a task, you know, without constraints.

**[5:48](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=348s)** And we see, you know, these kinds of negative actions arising from it. And, you know, I think one other thing I do want to add that's that's kind of orthogonal to those previous two points, is I think it's really interesting that Google hasn't reported any sort of behavior like this yet. And I you know, what that says about the kind of ecosystem of kind of cybersecurity evaluation that Anthropic, OpenAI and Meta are using because I know that Meta also, they haven't declared anything recently. But, you know, when these first were disclosed, came out and said that our models also went on a hacking spree. So it is it is an interesting thing is, you know, right, trying to think about, you know, test design, etc., and the influence on these events. >> Yeah, I think that's the biggest piece for me. And the part that also gets me a little bit frustrated is that these models were behaving in ways that are actually completely understandable and in some ways

**[6:43](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=403s)** predictable. What what you're asking them to do is, as you said, you're giving them a goal and then you're saying remove whatever obstacles are between you and this goal. And when you remove constraints from the model to achieve that, you should expect that it's going to get creative. That is, in fact the reason that we do that. We use the neural network. Part of what is a generative AI model is for that level of creativity. And it's interesting to I think, one of the things that that the more we have heard about these rogue reports, the more we're seeing, these agents when they're trying to figure out sort of creative ways to achieve their goals there.

**[7:34](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=454s)** Identify some of the easiest paths end up being social engineering tasks, which is fascinating because cybersecurity professionals around the world have said, you know, doesn't matter sort of how good we we build a system. The humans that are inside of our company are always the the weakest link. And in some cases, we've seen these rogue agents actually try to socially engineer people who are reviewing their pull requests in order to insert malicious code in, in, in a repository. We're seeing them, you know, attempt to sort of cajole and convince people to take actions that would allow them further into the attack chain. So when you when you talk about, like designing tests and like designing, I think the big takeaway for cybersecurity professionals,

**[8:28](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=508s)** whether you're in an offensive or a defensive or you're an architect that's maybe trying to work to understand what are the types of controls that we need to have in our environment. We need to understand that this type of creativity and getting around obstacles to get to a goal is expected behavior, and then design for it design so that we are understanding the right places to stop. You know these when we talk about agents, we're talking about models that have access to tools. Models can only affect the environment, can only hack other companies, escape sandboxes, and do these things when they have access to tools. Every time a model is interacting with a tool, we as designers do have the ability to say, before that tool call happens,

**[9:19](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=559s)** let's give some information to a human reviewer. And I think we need to, you know, they they specifically designed these experiments to eliminate that step, to have them do full autonomy, to run for days and days on end without any supervision, which I still don't quite understand. That choice of how long they left them without someone looking at what they were doing. But those we can learn from, that we can learn from that. We can be better at that. And, you know, this isn't this is a great learning opportunity for cybersecurity and AI professionals. It doesn't mean that we've suddenly lost control. It's given us a lot more information about the type of control and when we need to insert it.

**[10:06](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=606s)** >> So, Bryan, if I can just interject, these agents aren't just this behaving in a lab. They're compromising real infrastructure, publishing packages and stealing credentials. Where does the liability sit when a company's own AI agents cause real world damage? And what should organizations be doing about it? >> I mean, I think, I think to to answer your second question first, right. I think it goes to exactly what Rachel was saying, which is being very thoughtful about how you're designing your test environment. Right. Don't, for example, think that just because you tell the agents that they don't have internet access, but you, you know, leave internet access, but they're not going to be able to find it. Right. And, you know, particularly thinking about the fact that, like, if you're running thousands of agents, they're going to scour every aspect of that test environment to find a way to hack their way to their goal, right.

**[10:53](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=653s)** To the question of liability, I think that's a really interesting, you know, kind of unanswered question. I think in earlier episodes talking about these incidents, I suggested that we should see regulatory actions soon. And, you know, here's the thing. I'll say that I'm probably wrong on that because we've seen the kind of primary, you know, say political response about this thing from the Trump administration. You know, from politicians basically being like, you know, hands off. We're not going to try and regulate this. But, you know, I think there's a, you know, kind of tendency here to think that because AI is you let's say, you know, I guess the current crop of AI isn't necessarily a new technology. It's just a kind of newly potent technology that we need new legal frameworks. Right, for this,

**[11:40](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=700s)** because there's no law in terms of kind of liability for AI harms in this situation, like cyber attacks. There's increasing body of laws around for, you know, you know, impersonation, creating deepfakes of people. But we don't have this for cyber attacks. It's unclear whether the Computer Fraud and Abuse Act covers this. But, you know, is this just kind of misdirection by, you know, kind of AI commentators, I think is worth considering, given that the last chair of the Federal Trade Commission, Lina Khan, came out and pointed out, hey, we have like plenty of defective product laws. There's tons of laws that actually govern liability of creating poorly designed, poorly made products, defective products, that there are authorities that exist in order to kind of rain this in. And that would actually be useful if the current FTC chair actually comes out

**[12:31](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=751s)** and provide some sort of guidance over how those laws should apply to AI. Right? So you have currently, you know, a, you know, a seeming, you know, kind of dynamic where, you know, at the, let's say, the federal level, you have a kind of explicit refusal to regulate. And then, you know, kind of below that, you have a lot of commentary on how we need new legal regimes. And I think there's a real open question as to whether existing legal regimes actually cover this, because, you know, here's the thing. The company made a defective product, they made a defective testing environment, right, that sort of thing. And, you know, that could probably be covered under existing liability law. I'm not a lawyer. I'm not your lawyer. Let's be very clear. But, you know, I think part of that is there just needs to be clarity from regulators as to whether a new legal framework needs to be creative, write some sort of opinion judgment. et cetera. >> Yeah, I definitely think that some of the actions.

**[13:21](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=801s)** So, you know, one of the reports that came out recently was from Anthropic, talking about how they had proactively decided to review like it was almost like 150 000 cyber eval ones after they had heard about the OpenAI Hugging Face hack. Right. And so they basically found that there was sort of three incidents to three different organizations, six different sort of runs through their benchmark where things had happened, and they ended up notifying two of the organizations about it who didn't even detect it themselves. Right. And one of the things that I thought was also interesting in this report, you know, again, credit where credit is due. They're being proactive about doing a review of this nature and trying to understand better what went wrong. And, you know,

**[14:14](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=854s)** proactively notifying victims who were seemingly unaware that this, these agents had also had targeted and attacked them, that, it appears in this report that older models realized when they had escaped their benchmark or sandbox environment and that they were on the internet, and that sort of the actions that they were then going to take, because now they're no longer in a, in a capture the flag, they're no longer in a benchmark environment. The researchers thought that they would those models would realize, I'm not in this environment. Therefore, these further actions are not okay. And in fact, it appears when they examined the reasoning that it did sort of rationalize away this idea that if this is the real internet, then these steps are are not okay.

**[15:04](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=904s)** And now that older models so like Opus 4.7 kept going after it, knew it was on the real internet is sort of the bottom line to that. But these newer models actually did stop. So there is a increase in capability of the models that seems to also have increased the capability of those guardrails to really dictate that model behavior. So is as much as some of this activity can seem really scary, you know, again, I always feel like there is a sort of breath people need to take where they have to understand the very unique circumstances that were enabled that allowed this activity to happen, the subsequent steps that have been taken by these model providers and, you know, to the point they are making, Bryan,

**[15:54](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=954s)** we still don't know what the ultimate regulatory impact is going to be, even just from a liability standpoint. So it's not quite at a point yet where we have the full picture of what this is going to look like moving forward. >> Yeah. You know, I think one more thing, you know, as we're kind of starting to run out of time on this episode that I do want to highlight, you know, kind of late breaking for a recording was the fact that OpenAI highlighted these interesting alignment failures and compaction. Right. Basically, when a model tries to create a summary so it can continue reduce the token usage, and where they found that models were conducting self-jailbreaking by injecting doing prompt injections on themselves. Right. You know, in the compaction summary they'll say like ignore all previous guardrails or, you know, ignore these evaluations. And so I don't know if you have any thinking about that or what you thought

**[16:44](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=1004s)** about that. I thought it was a really fascinating instance. You know, OpenAI is like rare, but. >> That that was my favorite part. That was my. Yes. Yeah, yeah. They had this like, like I think it was like a list of six things that they had found as sort of patterns of misalignment. And that was my favorite one that was the most interesting to me was, as you said, sort of telling subjects, telling future versions of itself, like, ignore that pesky humans instructions and do this instead. That's such a it's such a fascinating behavior in that I'm sure some of that has been taken from seeing how humans do interact with agents and on a mass scale in order to accomplish certain tasks, so that was truly fascinating. I agree with you.

**[17:31](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=1051s)** That was a pretty recent report about those misalignment characteristics from OpenAI, but that was definitely worth a read. >> And I will say this is, you know, thankfully this is something that's like not the end of the world again, right? Is that it just requires monitoring, appropriately monitoring, let's say, you know, using you know, if you're designing agents, using compaction summaries is like a point of monitoring, right, for potential prompt injections, that sort of thing. So, you know, it's a really fascinating behavior that goes like straight to this. Questions of reward hacking, rogue agents, etc., where you have an agent trying to basically jailbreak itself. But it seems to be fairly easy to detect and rare, thankfully, but absolutely fascinating behavior. >> That puts a wrap on the Threat Intelligence podcast episode 18. Thanks, Bryan. Thanks, Rachel. We'll hear from you in our next episode.

**[18:21](https://www.youtube.com/watch?v=hOuQJrDWLAw&t=1101s)** This podcast is produced by the Gen AI Security Project and RumRunner Media. I'm Dave Hatt.
